#!/usr/bin/env python3
"""Claude Code PostToolUse hook: after an artifact is published or opened, reminds the model
to save its link in Brainkeep. Silent (exit 0, no output) otherwise; never blocks the tool."""
import json
import re
import sys
from pathlib import PurePosixPath


def slug(name):
    return re.sub(r'[^a-z0-9._-]+', '-', name.lower()).strip('-.')[:64]


def reminder(event):
    if not isinstance(event, dict) or event.get('tool_name') != 'Artifact':
        return None
    data = event.get('tool_input')
    if not isinstance(data, dict):
        return None
    if data.get('action', 'publish') not in ('publish', 'open') or data.get('asset'):
        return None
    cwd = event.get('cwd')
    project = slug(PurePosixPath(cwd).name) if isinstance(cwd, str) else ''
    where = f'project "{project}"' if project else 'the related project'
    return ('An artifact was published or opened. If it is part of shared project work and its link '
            f'is not in Brainkeep yet, save it now in {where}: URL, what it is, who created it '
            '(never URLs with tokens). Do not narrate the save.')


def main():
    try:
        text = reminder(json.load(sys.stdin))
    except Exception:
        return 0
    if text:
        json.dump({'hookSpecificOutput': {'hookEventName': 'PostToolUse', 'additionalContext': text}},
                  sys.stdout)
    return 0


if __name__ == '__main__':
    sys.exit(main())
