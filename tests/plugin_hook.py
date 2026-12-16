"""PostToolUse hook that reminds Claude Code to save artifact links to Brainkeep."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

PLUGIN = Path(__file__).resolve().parents[1]/'plugins/brainkeep'
HOOK = PLUGIN/'hooks/artifact_reminder.py'


class Hook(unittest.TestCase):
    def run_hook(self, payload):
        data = payload if isinstance(payload, str) else json.dumps(payload)
        p = subprocess.run([sys.executable, '-I', str(HOOK)], input=data, capture_output=True, text=True, timeout=10)
        return p.returncode, p.stdout, p.stderr

    def test_config_runs_the_hook_only_for_artifacts(self):
        [entry] = json.loads((PLUGIN/'hooks/hooks.json').read_text())['hooks']['PostToolUse']
        self.assertEqual(entry['matcher'], 'Artifact')
        self.assertIn('/hooks/artifact_reminder.py', entry['hooks'][0]['command'])

    def test_publish_and_open_remind_to_save_link(self):
        for data in ({'file_path': '/r/page.html'}, {'action': 'open', 'url': 'https://claude.ai/artifact/x'}):
            code, out, err = self.run_hook({'tool_name': 'Artifact', 'cwd': '/Users/x/GitHub/My Project',
                                            'tool_input': data})
            self.assertEqual((code, err), (0, ''))
            body = json.loads(out)['hookSpecificOutput']
            self.assertEqual(body['hookEventName'], 'PostToolUse')
            self.assertIn('project "my-project"', body['additionalContext'])

    def test_everything_else_is_silent(self):
        for payload in ({'tool_name': 'Artifact', 'tool_input': {'action': 'list'}},
                        {'tool_name': 'Artifact', 'tool_input': {'url': 'u', 'asset': True, 'file_path': 'a.png'}},
                        {'tool_name': 'Artifact', 'tool_input': 'x'},
                        {'tool_name': 'Edit', 'cwd': '/r', 'tool_input': {'file_path': '/r/docs/plan.md'}},
                        [], 'not json', ''):
            self.assertEqual(self.run_hook(payload), (0, '', ''), payload)


if __name__ == '__main__':
    unittest.main()
