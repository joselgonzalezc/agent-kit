#!/usr/bin/env python3
"""Token usage per agent role, from a project's Claude Code transcripts.

Usage: python3 -I usage-report.py <project-dir> [--since YYYY-MM-DD] [--until YYYY-MM-DD]
"""
import argparse
import collections
import json
import re
import statistics
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument('project')
parser.add_argument('--since', default='0000-00-00')
parser.add_argument('--until', default='9999-99-99')
args = parser.parse_args()

slug = re.sub(r'[^A-Za-z0-9]', '-', str(Path(args.project).resolve()))
root = Path.home() / '.claude' / 'projects' / slug
seen = set()
runs = collections.defaultdict(list)  # role -> [(contexts, output)]
for path in root.rglob('*.jsonl'):
    meta = path.with_suffix('.meta.json')
    role = json.loads(meta.read_text()).get('agentType', '?') if meta.exists() else 'MAIN'
    contexts, output = [], 0
    for line in path.read_text(errors='ignore').splitlines():
        try:
            entry = json.loads(line)
        except ValueError:
            continue
        message = entry.get('message')
        if not isinstance(message, dict) or not message.get('usage'):
            continue
        day = entry.get('timestamp', '')[:10]
        if message.get('id') in seen or message.get('model') == '<synthetic>':
            continue
        if not args.since <= day <= args.until:
            continue
        seen.add(message.get('id'))
        usage = message['usage']
        contexts.append(sum(usage.get(k, 0) for k in (
            'input_tokens', 'cache_creation_input_tokens', 'cache_read_input_tokens')))
        output += usage.get('output_tokens', 0)
    if contexts:
        runs[role].append((contexts, output))

print(f"{'role':18}{'runs':>6}{'context M':>11}{'output M':>10}{'start k':>9}{'peak k':>8}{'max k':>7}")
total = 0
for role, items in sorted(runs.items(), key=lambda kv: -sum(sum(c) for c, _ in kv[1])):
    context = sum(sum(c) for c, _ in items)
    total += context
    print(f"{role[:17]:18}{len(items):6}{context / 1e6:11.0f}{sum(o for _, o in items) / 1e6:10.2f}"
          f"{statistics.median(c[0] for c, _ in items) / 1e3:9.0f}"
          f"{statistics.median(max(c) for c, _ in items) / 1e3:8.0f}"
          f"{max(max(c) for c, _ in items) / 1e3:7.0f}")
print(f'total context: {total / 1e6:.0f} M (start/peak are medians per run)')
