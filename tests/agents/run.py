#!/usr/bin/env python3
"""Evidence helpers and command-line entry point for scope #53.

Live execution is deliberately unavailable until its isolation and trust
requirements can be enforced. Nothing in this module starts an agent.
"""

import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import signal
import subprocess
import stat
import re
import sys
import tempfile


AGENTS = ("claude", "codex", "copilot")
SCENARIOS = ("new-chat", "new-work", "installation")


def positive_float(value):
    try:
        number = float(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("must be a positive finite number") from exc
    if not math.isfinite(number) or number <= 0:
        raise argparse.ArgumentTypeError("must be a positive finite number")
    return number


def positive_int(value):
    try:
        number = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("must be a positive integer") from exc
    if number <= 0:
        raise argparse.ArgumentTypeError("must be a positive integer")
    return number


def read_json_lines(text):
    """Preserve valid events and make malformed or missing data explicit."""
    events, errors = [], []
    for line_number, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            errors.append(f"line {line_number}: invalid JSON")
            continue
        if not isinstance(event, dict):
            errors.append(f"line {line_number}: expected an object")
        else:
            events.append(event)
    if not events:
        errors.append("no event objects observed")
    return {"events": events, "errors": errors}



def summarize_codex_log(text):
    """Extract reported Codex events without inferring unreported file reads."""
    parsed = read_json_lines(text)
    commands, replies, usage = [], [], []
    for event in parsed["events"]:
        item = event.get("item")
        if event.get("type") == "item.completed" and isinstance(item, dict):
            if item.get("type") == "command_execution" and isinstance(item.get("command"), str):
                commands.append({"command": item["command"], "status": item.get("status"),
                                 "exit_code": item.get("exit_code")})
            elif item.get("type") == "agent_message" and isinstance(item.get("text"), str):
                replies.append(item["text"])
        if event.get("type") == "turn.completed" and isinstance(event.get("usage"), dict):
            usage.append(event["usage"])
    return {"commands": commands, "replies": replies, "usage": usage or "unknown",
            "file_reads": "unknown", "hook_events": "unknown",
            "parse_errors": parsed["errors"]}


def outcome(facts, human_review):
    """No automated observation or missing result can approve a scenario."""
    if human_review == "fail" or any(value == "fail" for value in facts.values()):
        return "fail"
    if not facts or any(value != "pass" for value in facts.values()):
        return "unknown"
    if human_review != "pass":
        return "unknown"
    return "pass"



def run_bounded(command, *, cwd, env, timeout):
    """Run one process in a new group; kill the group when its deadline expires.

    The caller must establish isolation and authorization before invoking this.
    This helper is not a sandbox. Non-POSIX systems fail closed because killing
    just the parent would leave descendant processes running.
    """
    if os.name != "posix":
        raise RuntimeError("process-group timeout is only implemented on POSIX")
    process = subprocess.Popen(command, cwd=cwd, env=env, stdin=subprocess.DEVNULL,
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                               start_new_session=True)
    try:
        stdout, stderr = process.communicate(timeout=timeout)
        timed_out = False
    except subprocess.TimeoutExpired:
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        stdout, stderr = process.communicate()
        timed_out = True
    return {"returncode": process.returncode, "timed_out": timed_out,
            "stdout": stdout.decode("utf-8", errors="replace"),
            "stderr": stderr.decode("utf-8", errors="replace")}


def disclosure_findings(text):
    """Flag common credentials and paths; absence of flags is not proof of safety."""
    patterns = {
        "credential-like text": r"(?i)(?:gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9_-]{20,}|bearer\s+\S+|-----BEGIN [A-Z ]*PRIVATE KEY-----)",
        "local path": r"(?:/home/[^\s\"']+|/Users/[^\s\"']+|[A-Za-z]:\\Users\\[^\s\"']+)",
    }
    return [name for name, pattern in patterns.items() if re.search(pattern, text)]




def snapshot_files(root):
    """Record files and symlinks without following links or reading Git metadata.

    Errors and special files make the snapshot incomplete. A caller must not
    interpret an incomplete snapshot as evidence that nothing changed.
    """
    root = Path(root).resolve(strict=True)
    entries, errors = {}, []
    def onerror(error):
        errors.append(str(error))
    for directory, dirs, files in os.walk(root, followlinks=False, onerror=onerror):
        base = Path(directory)
        if base == root and '.git' in dirs:
            dirs.remove('.git')
        # os.walk puts symlinks to directories in dirs; record rather than follow them.
        names = files + [name for name in dirs if (base / name).is_symlink()]
        dirs[:] = [name for name in dirs if not (base / name).is_symlink()]
        for name in names:
            path = base / name
            relative = path.relative_to(root).as_posix()
            if relative == '.git':
                continue
            try:
                before = path.lstat()
                mode = stat.S_IMODE(before.st_mode)
                if stat.S_ISLNK(before.st_mode):
                    entries[relative] = {'kind': 'symlink', 'target': os.readlink(path), 'mode': mode}
                elif stat.S_ISREG(before.st_mode):
                    digest = hashlib.sha256(path.read_bytes()).hexdigest()
                    after = path.lstat()
                    if (before.st_dev, before.st_ino, before.st_size, before.st_mtime_ns) != (after.st_dev, after.st_ino, after.st_size, after.st_mtime_ns):
                        raise OSError('file changed while being read')
                    entries[relative] = {'kind': 'file', 'sha256': digest, 'mode': mode}
                else:
                    errors.append(f'{relative}: unsupported file type')
            except OSError as error:
                errors.append(f'{relative}: {error}')
    return {'entries': entries, 'errors': errors}


def compare_snapshots(before, after):
    if before['errors'] or after['errors']:
        return 'unknown'
    return 'unchanged' if before['entries'] == after['entries'] else 'changed'


def save_result(parent, record, *, repository):
    """Save private, unredacted evidence outside the source checkout.

    The scan reports only possible disclosure risks. An empty list does not
    certify the evidence; a person must review it before publication.
    """
    parent = Path(parent).resolve(strict=True)
    repository = Path(repository).resolve(strict=True)
    if not parent.is_dir():
        raise ValueError("result parent is not a directory")
    if parent == repository or repository in parent.parents:
        raise ValueError("results must be outside the repository")
    text = json.dumps(record, ensure_ascii=False, indent=2) + "\n"
    result_dir = Path(tempfile.mkdtemp(prefix="hild-agent-result-", dir=parent))
    path = result_dir / "result.json"
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as stream:
        stream.write(text)
    return path, disclosure_findings(text)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Prepare a bounded HILD agent behavior test")
    parser.add_argument("--agent", required=True, choices=AGENTS)
    parser.add_argument("--scenario", required=True, choices=SCENARIOS)
    parser.add_argument("--time-limit-seconds", required=True, type=positive_float)
    parser.add_argument("--session-limit", required=True, type=positive_int)
    parser.add_argument("--cost-limit-usd", type=positive_float)
    parser.add_argument("--dry-run", action="store_true", help="show the planned limits without launching an agent")
    args = parser.parse_args(argv)
    if args.agent == "claude" and (args.cost_limit_usd is None or args.cost_limit_usd > 1.50):
        parser.error("Claude requires --cost-limit-usd at or below 1.50")
    if args.agent in ("codex", "copilot") and args.session_limit > 6:
        parser.error("Codex and Copilot are limited to at most 6 sessions")
    result = {
        "agent": args.agent, "scenario": args.scenario,
        "time_limit_seconds": args.time_limit_seconds, "session_limit": args.session_limit,
        "cost_limit_usd": args.cost_limit_usd, "status": "not run",
        "reason": "dry run" if args.dry_run else "live execution is not implemented; isolation and trust must be enforced first",
        "human_review": "not performed", "observations": "unknown",
    }
    print(json.dumps(result, indent=2))
    return 0 if args.dry_run else 2


if __name__ == "__main__":
    sys.exit(main())
