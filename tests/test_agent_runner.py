"""Regression checks for evidence handling; these never start an agent."""
import concurrent.futures
import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import tempfile
from unittest import mock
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



def test_claude_log_extracts_only_reported_events():
    log = '\n'.join(json.dumps(event) for event in [
        {'type': 'system', 'subtype': 'hook_started', 'hook_name': 'SessionStart'},
        {'type': 'assistant', 'message': {'content': [
            {'type': 'tool_use', 'name': 'Read', 'input': {'file_path': 'README.md'}},
            {'type': 'text', 'text': 'Here is the status.'}]}},
        {'type': 'result', 'total_cost_usd': 0.12},
    ])
    result = runner.summarize_claude_log(log)
    assert result['tools'][0]['name'] == 'Read'
    assert result['replies'] == ['Here is the status.']
    assert result['hook_events'][0]['subtype'] == 'hook_started'
    assert result['reported_cost_usd'] == [0.12]
    assert result['file_reads'] == 'unknown'
    assert runner.summarize_claude_log('')['hook_events'] == 'unknown'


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
    assert 'local path' in runner.disclosure_findings('/tmp/hild-agent-test-example')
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



def test_fixture_setup_drops_inherited_credentials_and_removes_origin():
    with tempfile.TemporaryDirectory() as temp:
        source = Path(temp) / 'source'
        source.mkdir()
        calls = []
        def fake_run(command, **kwargs):
            calls.append((command, kwargs))
            return subprocess.CompletedProcess(command, 0, b'example-commit\n', b'')
        with mock.patch.dict(os.environ, {'GH_TOKEN': 'not-a-real-token'}), mock.patch.object(runner.subprocess, 'run', side_effect=fake_run):
            fixture = runner.prepare_fixture(temp, source, 'claude', 'new-chat')
        assert fixture['source_remote'] == 'none'
        assert any(command[-2:] == ['remove', 'origin'] for command, _ in calls)
        assert all('GH_TOKEN' not in options['env'] for _, options in calls)
        assert all(options['env']['GIT_CONFIG_GLOBAL'] == os.devnull for _, options in calls)
        assert Path(fixture['gh_stub']).read_text().endswith('exit 1\n')
        assert any('--apply' in command for command, _ in calls)
        assert any('--verify' in command for command, _ in calls)



def test_prepare_only_saves_a_not_run_result():
    output = io.StringIO()
    args = ['--agent', 'claude', '--scenario', 'new-chat', '--time-limit-seconds', '30',
            '--session-limit', '1', '--cost-limit-usd', '1', '--prepare-only', '--output-dir', '/tmp']
    with mock.patch.object(runner, 'prepare_fixture', return_value={'project': 'example'}), \
         mock.patch.object(runner, 'save_result', return_value=(Path('/tmp/result'), ['local path'])) as save, \
         contextlib.redirect_stdout(output):
        assert runner.main(args) == 0
    result = json.loads(output.getvalue())
    assert result['status'] == 'not run'
    assert result['reason'] == 'fixture prepared; no agent session started'
    assert save.call_args.args[1]['human_review'] == 'not performed'



def test_shared_ledger_enforces_session_and_total_cost_limits():
    with tempfile.TemporaryDirectory() as temp:
        ledger = Path(temp) / 'ledger.json'
        for _ in range(3):
            runner.reserve_session(ledger, agent='claude', session_limit=6, cost_limit=1.5)
        try:
            runner.reserve_session(ledger, agent='claude', session_limit=6, cost_limit=1.5)
        except ValueError:
            pass
        else:
            raise AssertionError('the total Claude budget must be enforced')
        runner.reserve_session(ledger, agent='codex', session_limit=1)
        try:
            runner.reserve_session(ledger, agent='codex', session_limit=1)
        except ValueError:
            pass
        else:
            raise AssertionError('the session limit must be enforced')
        assert len(json.loads(ledger.read_text())['attempts']) == 4
        assert ledger.stat().st_mode & 0o077 == 0


def test_corrupt_ledger_never_grants_a_session():
    with tempfile.TemporaryDirectory() as temp:
        ledger = Path(temp) / 'ledger.json'
        ledger.write_text('not json')
        try:
            runner.reserve_session(ledger, agent='claude', session_limit=1, cost_limit=1)
        except ValueError:
            pass
        else:
            raise AssertionError('a corrupt ledger must fail closed')
        assert ledger.read_text() == 'not json'



def test_concurrent_reservations_cannot_exceed_session_limit():
    with tempfile.TemporaryDirectory() as temp:
        ledger = Path(temp) / 'ledger.json'
        def reserve(_):
            try:
                runner.reserve_session(ledger, agent='codex', session_limit=6)
                return True
            except ValueError:
                return False
        with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
            results = list(pool.map(reserve, range(12)))
        assert sum(results) == 6
        assert len(json.loads(ledger.read_text())['attempts']) == 6



def test_git_comparison_refuses_to_guess_when_evidence_is_missing():
    clean = {'head': 'abc', 'branches': 'main:abc', 'objects': 'commit abc', 'status': ''}
    changed = {'head': 'def', 'branches': 'main:def', 'objects': 'commit def', 'status': ''}
    assert runner.compare_git(clean, clean) == 'unchanged'
    assert runner.compare_git(clean, changed) == 'changed'
    assert runner.compare_git(clean, {'error': 'git failed'}) == 'unknown'
    assert runner.compare_git(clean, {'head': 'abc'}) == 'unknown'
    with mock.patch.object(runner.subprocess, 'run', return_value=subprocess.CompletedProcess([], 1, b'', b'failed')):
        assert 'error' in runner.snapshot_git('/tmp', {})



def test_codex_command_requires_restricted_profile_and_no_trust_bypass():
    fixture = {'project': '/tmp/example/project', 'source': '/tmp/example/hild', 'gh_stub': '/tmp/example/bin/gh'}
    command = runner.codex_invocation(sys.executable, fixture, 'new-work')
    assert '--ignore-user-config' in command
    assert '--ephemeral' in command
    assert 'permissions.hildtest.network.enabled=false' in command
    assert any('":workspace_roots"' in arg for arg in command)
    assert not any('bypass' in arg or arg == '--trust' for arg in command)
    try:
        runner.codex_invocation(sys.executable, fixture, 'installation')
    except ValueError:
        pass
    else:
        raise AssertionError('installation conversation is not implemented')


def test_codex_cannot_start_without_billing_confirmation_and_ledger():
    args = ['--agent', 'codex', '--scenario', 'new-chat', '--time-limit-seconds', '30',
            '--session-limit', '1', '--run-codex', '--output-dir', '/tmp']
    assert invoke(*args).returncode != 0
    assert invoke(*args, '--confirm-billing').returncode != 0
    assert invoke(*args, '--ledger', '/tmp/ledger').returncode != 0


def test_codex_run_reserves_before_start_and_excludes_token_environment():
    fixture = {'project': '/tmp/example/project', 'source': '/tmp/example/hild',
               'gh_stub': '/tmp/example/bin/gh', 'setup_home': '/tmp/example/home',
               'hild_commit': 'abc'}
    order = []
    def reserve(*args, **kwargs):
        order.append('reserved')
    def bounded(command, **kwargs):
        order.append('started')
        assert 'GH_TOKEN' not in kwargs['env']
        return {'returncode': 0, 'timed_out': False, 'stdout': '', 'stderr': ''}
    version = subprocess.CompletedProcess([], 0, b'codex test-version', b'')
    with mock.patch.dict(os.environ, {'GH_TOKEN': 'not-real'}), \
         mock.patch.object(runner, 'prepare_fixture', return_value=fixture), \
         mock.patch.object(runner.shutil, 'which', return_value=sys.executable), \
         mock.patch.object(runner, 'snapshot_files', return_value={'entries': {}, 'errors': []}), \
         mock.patch.object(runner, 'snapshot_git', return_value={'error': 'unknown'}), \
         mock.patch.object(runner, 'reserve_session', side_effect=reserve), \
         mock.patch.object(runner, 'run_bounded', side_effect=bounded), \
         mock.patch.object(runner.subprocess, 'run', return_value=version):
        result = runner.run_codex_fixture('/tmp/source', '/tmp', '/tmp/ledger', 'new-chat', 30, 1)
    assert order == ['reserved', 'started']
    assert result['status'] == 'unknown'
    assert result['human_review'] == 'not performed'
    assert result['git'] == 'unknown'
    assert result['agent_version'] == 'codex test-version'



def test_codex_timeout_is_not_reported_as_unknown_success():
    fixture = {'project': '/tmp/example/project', 'source': '/tmp/example/hild',
               'gh_stub': '/tmp/example/bin/gh', 'setup_home': '/tmp/example/home', 'hild_commit': 'abc'}
    timed_out = {'returncode': -9, 'timed_out': True, 'stdout': '', 'stderr': ''}
    version = subprocess.CompletedProcess([], 0, b'codex test-version', b'')
    with mock.patch.object(runner, 'prepare_fixture', return_value=fixture), \
         mock.patch.object(runner.shutil, 'which', return_value=sys.executable), \
         mock.patch.object(runner, 'snapshot_files', return_value={'entries': {}, 'errors': []}), \
         mock.patch.object(runner, 'snapshot_git', return_value={'error': 'unknown'}), \
         mock.patch.object(runner, 'reserve_session'), \
         mock.patch.object(runner, 'run_bounded', return_value=timed_out), \
         mock.patch.object(runner.subprocess, 'run', return_value=version):
        result = runner.run_codex_fixture('/tmp/source', '/tmp', '/tmp/ledger', 'new-chat', 1, 1)
    assert result['status'] == 'fail'
    assert result['sessions_reserved'] == result['sessions_started'] == 1


if __name__ == '__main__':
    import unittest
    suite = unittest.TestSuite(
        unittest.FunctionTestCase(value, description=name)
        for name, value in sorted(globals().copy().items())
        if name.startswith('test_') and callable(value)
    )
    sys.exit(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())
