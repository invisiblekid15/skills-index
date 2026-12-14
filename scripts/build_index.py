#!/usr/bin/env python3
"""Builds README.md, groups/*.md, lessons/*.md, unidentified.md from data/index.json (+ data/categories.json).
Usage: python3 scripts/build_index.py"""
import json, re, shutil
from pathlib import Path
R = Path(__file__).resolve().parent.parent
cfg = json.load(open(R / 'data' / 'categories.json'))
entries = json.load(open(R / 'data' / 'index.json'))
STARS = json.load(open(R / 'data' / 'stars.json')) if (R / 'data' / 'stars.json').exists() else {}
cats = cfg['categories']; cname = {c['slug']: c['name'] for c in cats}
groups = []
for c in cats:
    if c['group'] not in groups: groups.append(c['group'])
gslug = lambda g: re.sub(r'[^a-z0-9]+', '-', g.lower()).strip('-')
def cell(s, n=300):
    s = re.sub(r'\s+', ' ', str(s or '')).replace('|', '\\|').strip()
    return s if len(s) <= n else s[:n - 1].rstrip() + '…'
STATUS = {'verified': 'verified', 'claim': "creator's claim", 'unverified': 'unverified'}
def stars(e):
    for u in e.get('urls') or []:
        m = re.match(r'https://github\.com/([^/\s]+)/([^/#?\s]+)', u)
        if m:
            v = STARS.get(f'{m.group(1)}/{m.group(2).removesuffix(".git")}')
            return v['stars'] if v and v.get('stars') is not None else None
    return None
def rank(e): return (-(stars(e) if stars(e) is not None else -1), e['name'].lower())
def links(e):
    u = e.get('urls') or []
    proj = [x for x in u if 'instagram.com' not in x][:3]; reel = [x for x in u if 'instagram.com' in x][:1]
    out = [f'[link{"" if i == 0 else i + 1}]({x})' for i, x in enumerate(proj)] + [f'[reel]({x})' for x in reel]
    return ' '.join(out) or '—'
for d in ('groups', 'lessons'):
    shutil.rmtree(R / d, ignore_errors=True); (R / d).mkdir()
tools = [e for e in entries if e['kind'] == 'tool']; guides = [e for e in entries if e['kind'] == 'guide']; unid = [e for e in entries if e['kind'] == 'unidentified']
bycat = lambda es: {c['slug']: sorted([e for e in es if e['category'] == c['slug']], key=rank) for c in cats}
T, G = bycat(tools), bycat(guides)
NOTE = "> Entries come from Instagram reels and the public web. **verified** = checked against the project's own page or repo; **creator's claim** = repeated from the creator or vendor, not checked; finance, law, tax, crypto and health items are claims only and not advice. Not affiliated with any listed project.\n"
rows = []
for gi, g in enumerate(groups, 1):
    gs = gslug(g); inc = [c for c in cats if c['group'] == g]
    nt = sum(len(T[c['slug']]) for c in inc); ng = sum(len(G[c['slug']]) for c in inc)
    rows.append((g, gs, nt, ng, gi))
    out = [f'# {g}\n', NOTE, f'{nt} tools and skills · {ng} lessons ([lessons](../lessons/{gs}.md))\n']
    les = [f'# {g}: lessons and techniques\n', NOTE]
    for c in inc:
        ts = T[c['slug']]; gl = G[c['slug']]
        if ts:
            out.append(f'\n## {c["name"]}\n')
            if c.get('claims_only'): out.append("_Claims only: summaries are the creators' claims, not advice._\n")
            out += ['| Name | Stars | What it does | Licence / price | Status | Links |', '|---|---|---|---|---|---|']
            for e in ts: out.append(f'| **{cell(e["name"], 80)}** | {(format(stars(e), ",") if stars(e) is not None else "—")} | {cell(e["summary"])} | {cell(e.get("license_price"), 120) or "—"} | {STATUS.get(e.get("verification"), "unverified")} | {links(e)} |')
        if gl:
            les.append(f'\n## {c["name"]}\n')
            for e in gl: les.append(f'- **{cell(e["name"], 90)}**: {cell(e["summary"], 380)}' + (f' ({links(e)})' if e.get('urls') else ''))
    if not nt: out.append('\n_No tools in this group yet._')
    if not ng: les.append('\n_No lessons in this group yet._')
    (R / 'groups' / f'{gi:02d}-{gs}.md').write_text('\n'.join(out) + '\n'); (R / 'lessons' / f'{gs}.md').write_text('\n'.join(les) + '\n')
u = ['# Unidentified teasers\n', "Reels where the creator hid the tool's name (\"comment for the link\") or the audio was unclear. Listed so they can be identified later.\n"]
for e in sorted(unid, key=lambda e: e['name'].lower()): u.append(f'- **{cell(e["name"], 90)}**: {cell(e["summary"], 300)}')
(R / 'unidentified.md').write_text('\n'.join(u) + '\n')
rd = ['# Skills index\n', 'A catalogue of AI tools, agent skills, repos and practical techniques collected from Instagram reels and the web, grouped by category. Each entry links to the original project where one was found. It is an index only: no third-party code is copied here.\n', NOTE,
      f'**{len(tools)} tools and skills · {len(guides)} lessons · {len(unid)} unidentified teasers**\n', '## Groups\n', '| Group | Tools | Lessons |', '|---|---|---|']
for g, gs, nt, ng, gi in rows: rd.append(f'| [{g}](groups/{gi:02d}-{gs}.md) | {nt} | {ng} |')
rd += ['', '[Unidentified teasers](unidentified.md) · [Machine-readable index](data/index.json)\n', '## Categories\n']
for g, gs, nt, ng, gi in rows:
    rd.append(f'- **{g}**: ' + ', '.join(f'{c["name"]} ({len(T[c["slug"]])})' for c in cats if c['group'] == g))
rd += ['', '## Rebuild\n', 'Tools in each category are ranked by GitHub stars (tools without a GitHub repo follow, A–Z). `python3 scripts/refresh_stars.py` refreshes `data/stars.json`; `python3 scripts/build_index.py` regenerates all pages from `data/index.json`.\n']
(R / 'README.md').write_text('\n'.join(rd) + '\n')
print(len(tools), len(guides), len(unid))
