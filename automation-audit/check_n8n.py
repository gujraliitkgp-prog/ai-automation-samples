#!/usr/bin/env python3
"""Static check of an n8n workflow JSON export. NOT a run on n8n. Usage: python3 -I check_n8n.py file.json"""
import json, re, sys
w = json.load(open(sys.argv[1])); issues = []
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
if not w.get('settings', {}).get('errorWorkflow'): issues.append('no error workflow set (failures are silent)')
print(f'{sys.argv[1]}: nodes={len(nodes)} issues={len(issues)}')
for i in issues: print(' -', i)
sys.exit(1 if issues else 0)
