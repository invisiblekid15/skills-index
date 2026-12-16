#!/usr/bin/env python3
"""Fetches GitHub star counts for every tool whose first project link is a GitHub repo -> data/stars.json (cache).
Usage: python3 scripts/refresh_stars.py   (needs the gh CLI logged in; read-only API calls)"""
import json, re, subprocess, time
from pathlib import Path
R = Path(__file__).resolve().parent.parent
entries = json.load(open(R / 'data' / 'index.json'))
out = {}
for e in entries:
    if e['kind'] != 'tool': continue
    for u in e.get('urls', []):
        m = re.match(r'https://github\.com/([^/\s]+)/([^/#?\s]+)', u)
        if m:
            repo = f'{m.group(1)}/{m.group(2).removesuffix(".git")}'
            if repo in out: break
            r = subprocess.run(['gh', 'api', f'repos/{repo}', '--jq', '[.stargazers_count,.full_name]|@tsv'], capture_output=True, text=True)
            if r.returncode == 0 and r.stdout.strip():
                n, full = r.stdout.strip().split('\t'); out[repo] = {'stars': int(n), 'repo': full, 'fetched': time.strftime('%Y-%m-%d')}
            else: out[repo] = {'stars': None, 'error': (r.stderr or 'n/a').strip()[:80], 'fetched': time.strftime('%Y-%m-%d')}
            break
json.dump(out, open(R / 'data' / 'stars.json', 'w'), indent=1, sort_keys=True)
print(len(out), 'repos,', sum(1 for v in out.values() if v['stars'] is None), 'failed')
