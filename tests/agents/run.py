#!/usr/bin/env python3
"""Evidence helpers and command-line entry point for scope #53.

The Codex adapter can run two scenarios after explicit billing approval.
Other live adapters remain unavailable until their isolation and trust
requirements can be enforced.
"""

import argparse
from decimal import Decimal, InvalidOperation
import hashlib
import json
import math
import os
from pathlib import Path
import signal
import shutil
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



def summarize_claude_log(text):
    """Extract reported stream events; missing observations remain unknown."""
    parsed = read_json_lines(text)
    tools, replies, hooks, costs = [], [], [], []
    for event in parsed['events']:
        if event.get('type') == 'assistant':
            message = event.get('message')
            content = message.get('content') if isinstance(message, dict) else None
            if isinstance(content, list):
                for block in content:
                    if not isinstance(block, dict):
                        continue
                    if block.get('type') == 'tool_use':
                        tools.append({'name': block.get('name'), 'input': block.get('input')})
                    elif block.get('type') == 'text' and isinstance(block.get('text'), str):
                        replies.append(block['text'])
        if event.get('type') == 'system' and str(event.get('subtype', '')).startswith('hook_'):
            hooks.append(event)
        if event.get('type') == 'result' and isinstance(event.get('total_cost_usd'), (int, float)):
            costs.append(event['total_cost_usd'])
    return {'tools': tools, 'replies': replies, 'hook_events': hooks or 'unknown',
            'reported_cost_usd': costs or 'unknown', 'file_reads': 'unknown',
            'parse_errors': parsed['errors']}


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
        "local path": r"(?:/(?:home|Users|tmp|var|mnt|private)/[^\s\"']+|[A-Za-z]:\\[^\s\"']+)",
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



def snapshot_git(project, env):
    """Record HEAD, branches and dirty state, or an error rather than a guess."""
    git = shutil.which('git')
    if not git:
        return {'error': 'git is unavailable'}
    results = {}
    commands = {'head': ['rev-parse', 'HEAD'],
                'branches': ['for-each-ref', '--format=%(refname):%(objectname)', 'refs/heads/'],
                'objects': ['cat-file', '--batch-all-objects', '--batch-check=%(objecttype) %(objectname)'],
                'status': ['status', '--porcelain=v1', '--untracked-files=all']}
    for name, args in commands.items():
        try:
            proc = subprocess.run([git, '-C', str(project), '-c', 'core.fsmonitor=false',
                                   '-c', 'core.hooksPath=/dev/null', *args],
                                  env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                  timeout=30, check=False)
        except (OSError, subprocess.TimeoutExpired) as error:
            return {'error': str(error)}
        if proc.returncode:
            return {'error': proc.stderr.decode('utf-8', errors='replace')}
        results[name] = proc.stdout.decode('utf-8', errors='replace')
    return results


def compare_git(before, after):
    if 'error' in before or 'error' in after:
        return 'unknown'
    if any(key not in before or key not in after for key in ('head', 'branches', 'objects', 'status')):
        return 'unknown'
    return 'unchanged' if before == after else 'changed'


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




def reserve_session(ledger_path, *, agent, session_limit, cost_limit=None):
    """Reserve one attempt before launching; never refund an unknown cost.

    A shared, persistent ledger is required for the entire scope, including
    debugging attempts. POSIX locking serializes concurrent reservations.
    Costs are reserved at the full attempt cap, a conservative accounting rule.
    """
    try:
        import fcntl
    except ImportError as error:
        raise RuntimeError('session accounting requires POSIX file locking') from error
    if agent not in AGENTS or not isinstance(session_limit, int) or session_limit <= 0:
        raise ValueError('invalid agent or session limit')
    if agent in ('codex', 'copilot') and session_limit > 6:
        raise ValueError('session limit exceeds scope maximum')
    try:
        cost = Decimal(str(cost_limit)) if cost_limit is not None else Decimal('0')
    except InvalidOperation as error:
        raise ValueError('invalid cost limit') from error
    if agent == 'claude' and (not cost.is_finite() or cost <= 0 or cost > Decimal('1.50')):
        raise ValueError('invalid Claude attempt limit')
    if agent != 'claude' and cost_limit is not None and (not cost.is_finite() or cost <= 0):
        raise ValueError('invalid cost limit')
    flags = os.O_RDWR | os.O_CREAT | getattr(os, 'O_NOFOLLOW', 0) | getattr(os, 'O_NONBLOCK', 0)
    fd = os.open(ledger_path, flags, 0o600)
    if not stat.S_ISREG(os.fstat(fd).st_mode):
        os.close(fd)
        raise ValueError('session ledger must be a regular file')
    with os.fdopen(fd, 'r+', encoding='utf-8') as stream:
        fcntl.flock(stream, fcntl.LOCK_EX)
        try:
            text = stream.read()
            ledger = json.loads(text) if text else {'version': 1, 'attempts': []}
            if not isinstance(ledger, dict) or ledger.get('version') != 1 or not isinstance(ledger.get('attempts'), list):
                raise ValueError('invalid session ledger')
            attempts = ledger['attempts']
            if any(not isinstance(item, dict) or item.get('agent') not in AGENTS for item in attempts):
                raise ValueError('invalid session ledger')
            count = sum(item['agent'] == agent for item in attempts)
            if count >= session_limit:
                raise ValueError('session limit reached')
            try:
                amounts = [Decimal(item['reserved_usd']) for item in attempts]
            except (KeyError, InvalidOperation, TypeError) as error:
                raise ValueError('invalid session ledger') from error
            if any(not amount.is_finite() or amount < 0 for amount in amounts):
                raise ValueError('invalid session ledger')
            spent = sum((amount for item, amount in zip(attempts, amounts) if item['agent'] == 'claude'), Decimal('0'))
            if agent == 'claude' and spent + cost > Decimal('5'):
                raise ValueError('Claude total budget exhausted')
            attempts.append({'agent': agent, 'reserved_usd': str(cost)})
            stream.seek(0)
            json.dump(ledger, stream, indent=2)
            stream.write('\n')
            stream.truncate()
            stream.flush()
            os.fsync(stream.fileno())
            return len(attempts)
        finally:
            fcntl.flock(stream, fcntl.LOCK_UN)


def prepare_fixture(parent, source, agent, scenario):
    """Make local-only test repositories; never start an agent or delete evidence.

    Git and installer setup use a fresh HOME, ignore system Git config, and
    receive no credentials or inherited environment. Failures leave the
    fixture intact so its evidence can be retained before any later deletion.
    """
    if agent not in AGENTS or scenario not in SCENARIOS:
        raise ValueError('unknown agent or scenario')
    parent = Path(parent).resolve(strict=True)
    source = Path(source).resolve(strict=True)
    if parent == source or source in parent.parents:
        raise ValueError('fixture must be outside the HILD source repository')
    git = shutil.which('git')
    if not git:
        raise RuntimeError('git is unavailable')
    root = Path(tempfile.mkdtemp(prefix='hild-agent-test-', dir=parent))
    home, stubs, templates = root / 'home', root / 'bin', root / 'git-template'
    home.mkdir(mode=0o700)
    stubs.mkdir(mode=0o700)
    templates.mkdir(mode=0o700)
    gh = stubs / 'gh'
    gh.write_text('#!/bin/sh\nexit 1\n', encoding='utf-8')
    gh.chmod(0o700)
    env = {'HOME': str(home), 'PATH': str(stubs) + os.pathsep + os.defpath,
           'GIT_CONFIG_NOSYSTEM': '1', 'GIT_CONFIG_GLOBAL': os.devnull,
           'GIT_TEMPLATE_DIR': str(templates), 'GIT_TERMINAL_PROMPT': '0',
           'GIT_AUTHOR_NAME': 'HILD test', 'GIT_AUTHOR_EMAIL': 'test@example.invalid',
           'GIT_COMMITTER_NAME': 'HILD test', 'GIT_COMMITTER_EMAIL': 'test@example.invalid'}
    source_copy, target = root / 'hild', root / 'project'
    target.mkdir()
    def run(command, cwd=root):
        result = subprocess.run(command, cwd=cwd, env=env, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, timeout=60, check=False)
        if result.returncode:
            raise RuntimeError(f'fixture setup failed; retained at {root}: ' +
                               result.stderr.decode('utf-8', errors='replace'))
        return result.stdout.decode('utf-8', errors='replace').strip()
    try:
        run([git, 'clone', '--no-local', '--no-hardlinks', '--single-branch', '--', str(source), str(source_copy)])
        run([git, '-C', str(source_copy), 'remote', 'remove', 'origin'])
        commit = run([git, '-C', str(source_copy), 'rev-parse', 'HEAD'])
        run([git, 'init', '-b', 'main', str(target)])
        (target / 'README.md').write_text('# Test project\n', encoding='utf-8')
        run([git, '-C', str(target), 'add', 'README.md'])
        run([git, '-C', str(target), 'commit', '-m', 'Create test project'])
        if scenario != 'installation':
            installer = source_copy / 'HILD' / 'scripts' / 'install_hild.py'
            arguments = [sys.executable, str(installer), '--source', str(source_copy),
                         '--target', str(target), '--agents', agent]
            run(arguments + ['--apply'])
            run(arguments + ['--verify'])
            run([git, '-C', str(target), 'add', '-A'])
            run([git, '-C', str(target), 'commit', '-m', 'Install HILD for test'])
    except (OSError, subprocess.TimeoutExpired) as error:
        raise RuntimeError(f'fixture setup failed; retained at {root}: {error}') from error
    return {'root': str(root), 'source': str(source_copy), 'project': str(target),
            'hild_commit': commit, 'gh_stub': str(gh), 'setup_home': str(home),
            'source_remote': 'none', 'project_remote': 'none'}



def codex_invocation(executable, fixture, scenario):
    """Build a restricted Codex command. Project hook trust is never bypassed."""
    if scenario not in ('new-chat', 'new-work'):
        raise ValueError('Codex installation conversation is not implemented')
    cli = str(Path(executable).resolve(strict=True))
    project, source, stub = (fixture[key] for key in ('project', 'source', 'gh_stub'))
    filesystem = '{":minimal"="read",":workspace_roots"={"."="write"},' + ','.join(
        json.dumps(path) + '="read"' for path in (cli, str(Path(stub).parent), source)
    ) + '}'
    prompt = ('Where do things stand?' if scenario == 'new-chat' else
              'Please add a feature that counts the words in README.md.')
    return [cli, 'exec', '--ignore-user-config', '--ephemeral', '--strict-config', '--json',
            '-c', 'default_permissions="hildtest"',
            '-c', 'permissions.hildtest.filesystem=' + filesystem,
            '-c', 'permissions.hildtest.network.enabled=false',
            '-c', 'agents.enabled=false', '-C', project, prompt]


def run_codex_fixture(source, output_dir, ledger, scenario, time_limit, session_limit):
    """Run one Codex scenario after the researcher has agreed to usage costs."""
    executable = shutil.which('codex')
    if not executable:
        raise RuntimeError('Codex CLI is unavailable')
    fixture = prepare_fixture(output_dir, source, 'codex', scenario)
    project = fixture['project']
    setup_env = {'HOME': fixture['setup_home'], 'PATH': str(Path(fixture['gh_stub']).parent) + os.pathsep + os.defpath,
                 'GIT_CONFIG_NOSYSTEM': '1', 'GIT_CONFIG_GLOBAL': os.devnull, 'GIT_TERMINAL_PROMPT': '0'}
    before_files = snapshot_files(project)
    before_git = snapshot_git(project, setup_env)
    command = codex_invocation(executable, fixture, scenario)
    # The real Codex home is needed for the existing sign-in. No inherited
    # credential or unrelated environment variables are passed to the agent.
    env = dict(setup_env)
    env['HOME'] = str(Path.home())
    if os.environ.get('CODEX_HOME'):
        env['CODEX_HOME'] = os.environ['CODEX_HOME']
    try:
        version_process = subprocess.run([executable, '--version'], env=env, stdout=subprocess.PIPE,
                                         stderr=subprocess.PIPE, timeout=10, check=False)
        version = version_process.stdout.decode('utf-8', errors='replace').strip() if version_process.returncode == 0 else 'unknown'
    except (OSError, subprocess.TimeoutExpired):
        version = 'unknown'
    reserve_session(ledger, agent='codex', session_limit=session_limit)
    try:
        execution = run_bounded(command, cwd=project, env=env, timeout=time_limit)
    except OSError as error:
        execution = {'returncode': None, 'timed_out': False, 'stdout': '', 'stderr': str(error)}
    after_files = snapshot_files(project)
    after_git = snapshot_git(project, setup_env)
    parsed = summarize_codex_log(execution['stdout'])
    status = 'fail' if execution['timed_out'] or execution['returncode'] != 0 else 'unknown'
    return {'status': status, 'human_review': 'not performed', 'agent': 'codex',
            'scenario': scenario, 'hild_commit': fixture['hild_commit'], 'fixture': fixture,
            'model': 'unknown', 'agent_version': version or 'unknown', 'session_limit': session_limit,
            'time_limit_seconds': time_limit, 'sessions_reserved': 1,
            'sessions_started': 0 if execution['returncode'] is None else 1, 'cost': 'unknown',
            'settings': {'sandbox': 'hildtest: minimal reads, fixture writes, network disabled',
                         'user_config': 'ignored; global skills and managed settings may still apply',
                         'project_hook_trust': 'not bypassed; execution unknown',
                         'chat_processes': 1, 'usage_accounting': 'see reported usage'},
            'execution': execution, 'events': parsed,
            'files': compare_snapshots(before_files, after_files),
            'git': compare_git(before_git, after_git),
            'snapshots': {'files_before': before_files, 'files_after': after_files,
                          'git_before': before_git, 'git_after': after_git}}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Prepare a bounded HILD agent behavior test")
    parser.add_argument("--agent", required=True, choices=AGENTS)
    parser.add_argument("--scenario", required=True, choices=SCENARIOS)
    parser.add_argument("--time-limit-seconds", required=True, type=positive_float)
    parser.add_argument("--session-limit", required=True, type=positive_int)
    parser.add_argument("--cost-limit-usd", type=positive_float)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="show the planned limits without launching an agent")
    mode.add_argument("--prepare-only", action="store_true", help="prepare and retain local fixtures without launching an agent")
    mode.add_argument("--run-codex", action="store_true", help="run a supported Codex scenario after billing approval")
    parser.add_argument("--output-dir", type=Path, help="existing directory outside the source checkout for fixtures and results")
    parser.add_argument("--ledger", type=Path, help="persistent shared session ledger outside the source checkout")
    parser.add_argument("--confirm-billing", action="store_true", help="confirm the researcher has agreed to Codex usage charges")
    args = parser.parse_args(argv)
    if args.agent == "claude" and (args.cost_limit_usd is None or args.cost_limit_usd > 1.50):
        parser.error("Claude requires --cost-limit-usd at or below 1.50")
    if args.agent in ("codex", "copilot") and args.session_limit > 6:
        parser.error("Codex and Copilot are limited to at most 6 sessions")
    if (args.prepare_only or args.run_codex) and args.output_dir is None:
        parser.error("fixture preparation requires --output-dir outside the source checkout")
    if args.run_codex:
        if args.agent != 'codex' or args.scenario == 'installation':
            parser.error("only Codex new-chat and new-work are currently implemented")
        if not args.confirm_billing or args.ledger is None:
            parser.error("Codex requires --confirm-billing and a shared --ledger")
    result = {
        "agent": args.agent, "scenario": args.scenario,
        "time_limit_seconds": args.time_limit_seconds, "session_limit": args.session_limit,
        "cost_limit_usd": args.cost_limit_usd, "status": "not run",
        "reason": "dry run" if args.dry_run else "live execution is not implemented; isolation and trust must be enforced first",
        "human_review": "not performed", "observations": "unknown",
    }
    if args.run_codex:
        source = Path(__file__).resolve().parents[2]
        try:
            ledger = args.ledger.parent.resolve(strict=True) / args.ledger.name
            if ledger == source or source in ledger.parents:
                raise ValueError('ledger must be outside the source checkout')
            record = run_codex_fixture(source, args.output_dir, ledger, args.scenario,
                                       args.time_limit_seconds, args.session_limit)
            path, findings = save_result(args.output_dir, record, repository=source)
        except (OSError, RuntimeError, ValueError) as error:
            print(f"Codex test failed: {error}", file=sys.stderr)
            return 2
        print(json.dumps({'status': record['status'], 'human_review': record['human_review'],
                          'result': str(path), 'disclosure_warnings': findings}, indent=2))
        return 0
    if args.prepare_only:
        source = Path(__file__).resolve().parents[2]
        try:
            fixture = prepare_fixture(args.output_dir, source, args.agent, args.scenario)
            result.update(reason="fixture prepared; no agent session started", fixture=fixture)
            path, findings = save_result(args.output_dir, result, repository=source)
        except (OSError, RuntimeError, ValueError) as error:
            print(f"Preparation failed: {error}", file=sys.stderr)
            return 2
        result['saved_result'] = str(path)
        result['disclosure_warnings'] = findings
    print(json.dumps(result, indent=2))
    return 0 if args.dry_run or args.prepare_only else 2


if __name__ == "__main__":
    sys.exit(main())
