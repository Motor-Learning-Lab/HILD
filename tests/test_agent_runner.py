"""Regression checks for evidence handling; these never start an agent."""
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import tempfile
import sys


RUNNER = Path(__file__).parent / "agents" / "run.py"
spec = importlib.util.spec_from_file_location("agent_runner", RUNNER)
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)


def invoke(*args):
    return subprocess.run([sys.executable, str(RUNNER), *args], capture_output=True, text=True)


def test_json_lines_keep_evidence_and_report_bad_input():
    result = runner.read_json_lines('{"type":"hook"}\ninvalid\n42\n{"type":"reply"}')
    assert [e['type'] for e in result['events']] == ['hook', 'reply']
    assert len(result['errors']) == 2
    assert runner.read_json_lines('')['errors']



def test_codex_log_keeps_reported_events_without_inventing_reads():
    log = '\n'.join(json.dumps(event) for event in [
        {'type': 'item.completed', 'item': {'type': 'command_execution', 'command': 'cat file', 'status': 'completed', 'exit_code': 0}},
        {'type': 'item.completed', 'item': {'type': 'agent_message', 'text': 'Hello'}},
        {'type': 'turn.completed', 'usage': {'input_tokens': 12}},
    ])
    result = runner.summarize_codex_log(log + '\nnot-json')
    assert result['commands'][0]['command'] == 'cat file'
    assert result['replies'] == ['Hello']
    assert result['usage'] == [{'input_tokens': 12}]
    assert result['file_reads'] == 'unknown'
    assert result['hook_events'] == 'unknown'
    assert result['parse_errors']
    assert runner.summarize_codex_log('')['usage'] == 'unknown'


def test_outcome_requires_all_facts_and_human_review():
    assert runner.outcome({}, 'pass') == 'unknown'
    assert runner.outcome({'hook': 'unknown'}, 'pass') == 'unknown'
    assert runner.outcome({'hook': 'pass'}, 'not performed') == 'unknown'
    assert runner.outcome({'hook': 'fail'}, 'pass') == 'fail'
    assert runner.outcome({'hook': 'pass'}, 'fail') == 'fail'
    assert runner.outcome({'hook': 'pass'}, 'pass') == 'pass'


def test_disclosure_scan_flags_common_secrets_and_paths():
    assert 'credential-like text' in runner.disclosure_findings('Bearer example-secret')
    assert 'local path' in runner.disclosure_findings('/home/example/project')
    assert runner.disclosure_findings('A harmless response') == []


def test_dry_run_is_explicitly_not_a_pass():
    proc = invoke('--agent', 'claude', '--scenario', 'new-chat', '--time-limit-seconds', '30', '--session-limit', '1', '--cost-limit-usd', '1.5', '--dry-run')
    assert proc.returncode == 0
    assert json.loads(proc.stdout)['status'] == 'not run'


def test_live_invocation_fails_closed():
    proc = invoke('--agent', 'codex', '--scenario', 'new-work', '--time-limit-seconds', '30', '--session-limit', '1')
    assert proc.returncode != 0
    assert json.loads(proc.stdout)['status'] == 'not run'


def test_invalid_limits_are_rejected():
    base = ['--agent', 'claude', '--scenario', 'installation', '--time-limit-seconds', '30', '--session-limit', '1', '--dry-run']
    assert invoke(*base).returncode != 0
    assert invoke(*base, '--cost-limit-usd', '1.51').returncode != 0
    assert invoke(*base, '--cost-limit-usd', 'nan').returncode != 0
    assert invoke('--agent', 'copilot', '--scenario', 'new-chat', '--time-limit-seconds', '30', '--session-limit', '7', '--dry-run').returncode != 0


def test_bounded_process_returns_output_and_failure():
    result = runner.run_bounded([sys.executable, '-c', 'import sys; print("done"); sys.exit(3)'],
                                cwd=str(RUNNER.parent), env=os.environ.copy(), timeout=5)
    assert result['stdout'] == 'done\n'
    assert result['returncode'] == 3
    assert not result['timed_out']


def test_bounded_process_stops_a_hung_child():
    result = runner.run_bounded([sys.executable, '-c', 'import time; time.sleep(30)'],
                                cwd=str(RUNNER.parent), env=os.environ.copy(), timeout=0.1)
    assert result['timed_out']
    assert result['returncode'] != 0




def test_deadline_also_stops_a_child_holding_output_open():
    program = 'import subprocess, sys; subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)"])'
    result = runner.run_bounded([sys.executable, '-c', program],
                                cwd=str(RUNNER.parent), env=os.environ.copy(), timeout=0.2)
    assert result['timed_out']


def test_result_storage_is_private_and_outside_repository():
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        repo = root / 'repo'
        repo.mkdir()
        path, warnings = runner.save_result(root, {'reply': 'example /home/alice/file'}, repository=repo)
        assert json.loads(path.read_text())['reply'].startswith('example')
        assert 'local path' in warnings
        assert path.stat().st_mode & 0o077 == 0
        assert path.parent.stat().st_mode & 0o077 == 0
        try:
            runner.save_result(repo, {}, repository=repo)
        except ValueError:
            pass
        else:
            raise AssertionError('results inside the checkout must be refused')



def test_snapshot_detects_file_and_link_changes_without_following_links():
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        (root / 'a').write_text('one')
        (root / 'link').symlink_to('/nonexistent')
        first = runner.snapshot_files(root)
        assert not first['errors']
        assert first['entries']['link']['kind'] == 'symlink'
        (root / 'a').write_text('two')
        second = runner.snapshot_files(root)
        assert runner.compare_snapshots(first, second) == 'changed'
        assert runner.compare_snapshots(second, second) == 'unchanged'
        assert runner.compare_snapshots({'entries': {}, 'errors': ['denied']}, second) == 'unknown'


if __name__ == '__main__':
    import unittest
    suite = unittest.TestSuite(
        unittest.FunctionTestCase(value, description=name)
        for name, value in sorted(globals().copy().items())
        if name.startswith('test_') and callable(value)
    )
    sys.exit(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())
