#!/usr/bin/env python3
"""Static check of an n8n workflow JSON export. NOT a run on n8n.
Usage: python3 -I check_n8n.py [--error-workflow-at-setup] file.json
--error-workflow-at-setup: a missing error workflow is listed as a setup step, not counted as an issue
(an error workflow is an id inside the buyer's own n8n, so a shared export cannot carry a real one)."""
import json, re, sys
args = [a for a in sys.argv[1:] if not a.startswith('--')]; at_setup = '--error-workflow-at-setup' in sys.argv[1:]
unknown = [a for a in sys.argv[1:] if a.startswith('--') and a != '--error-workflow-at-setup']
if len(args) != 1 or unknown: sys.exit(print(__doc__.strip()) or 2)
w = json.load(open(args[0])); issues = []; setup = []
nodes = w.get('nodes', []); names = [n['name'] for n in nodes]
for n in set(names):
    if names.count(n) > 1: issues.append(f'duplicate node name: {n}')
for src, c in w.get('connections', {}).items():
    if src not in names: issues.append(f'connection from unknown node: {src}')
    for outs in c.get('main', []):
        for t in outs or []:
            if t['node'] not in names: issues.append(f'{src} connects to missing node: {t["node"]}')
linked = set(w.get('connections', {}).keys()) | {t['node'] for c in w.get('connections', {}).values() for o in c.get('main', []) for t in (o or [])}
triggers = [n['name'] for n in nodes if re.search(r'trigger|webhook|schedule', n['type'], re.I)]
if not triggers: issues.append('no trigger node')
for n in nodes:
    if n['name'] not in linked and len(nodes) > 1: issues.append(f'orphan node (not connected): {n["name"]}')
    s = json.dumps(n.get('parameters', {}))
    if re.search(r'(sk-[A-Za-z0-9]{8,}|Bearer [A-Za-z0-9]{12,}|api[_-]?key"\s*:\s*"[A-Za-z0-9]{8,})', s): issues.append(f'hard-coded secret in node: {n["name"]}')
    if 'httpRequest' in n['type'] and not n.get('continueOnFail') and n.get('onError') is None: issues.append(f'HTTP node without error handling: {n["name"]}')
ew = str(w.get('settings', {}).get('errorWorkflow') or '')
if not ew or ew.startswith('<'):
    (setup if at_setup else issues).append('no error workflow set (failures are silent)' + (': set yours at setup' if at_setup else ''))
print(f'{args[0]}: nodes={len(nodes)} issues={len(issues)}' + (f' setup_steps={len(setup)}' if at_setup else ''))
for i in issues: print(' -', i)
for i in setup: print(' - setup step:', i)
sys.exit(1 if issues else 0)
