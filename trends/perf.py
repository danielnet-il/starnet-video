#!/usr/bin/env python3
"""Per-video performance report -> trends/PERFORMANCE.md (free, no network).
Usage: python3 trends/perf.py yt.json tt.txt [out.md]
  yt.json = value of Make datastore 230376 record `yt_videos` (YouTube videos.list JSON)
  tt.txt  = value of record `tt_raw` (TikTok/Late post JSON objects)
Joins each published video to requests/*.json by title, classifies it, ranks categories."""
import sys, json, re, glob, os, statistics as st
from datetime import date

def load_requests():
    out = {}
    for f in glob.glob('requests/*.json'):
        try: p = json.load(open(f))
        except Exception: continue
        name = os.path.basename(f)[:-5]
        out[p.get('title', '').strip().lower()] = (name, p)
    return out

def classify(name, p):
    s = (name + ' ' + p.get('title', '')).lower(); title = p.get('title', '')
    if re.search(r'what is |what_is|explainer|how does', s): kind = 'coin explainer'
    elif re.search(r'myth|always worth|fact', s): kind = 'myth vs fact'
    elif re.search(r'scam|stranger|fake|phish|clipboard|extension|giveaway|steal|thief|hack|atm|safe', s): kind = 'safety/scam'
    elif re.search(r'why |today|jumped|drop|crash|record|below|falls|news', s): kind = 'news'
    elif re.search(r'fomo|stop.?loss|index|fear|beginner|rule|sign', s): kind = 'evergreen/psychology'
    else: kind = 'other'
    first = (p.get('scenes') or [{}])[0]
    return {'kind': kind,
            'title_type': 'question' if '?' in title else ('number' if re.search(r'\d', title) else 'statement'),
            'title_len': len(title), 'hook_len': len(first.get('hook', '')),
            'scenes': len(p.get('scenes', []))}

def parse_tt(text):
    dec = json.JSONDecoder(); i = 0; posts = []
    while True:
        j = text.find('{"_id"', i)
        if j < 0: break
        try: o, k = dec.raw_decode(text, j)
        except Exception: i = j + 6; continue
        posts.append(o); i = k
    return posts

OUT = sys.argv[3] if len(sys.argv) > 3 else 'trends/PERFORMANCE.md'

def main(yt_path, tt_path):
    reqs = load_requests()
    yt = json.load(open(yt_path)).get('items', [])
    tt = parse_tt(open(tt_path).read())
    rows = {}
    for v in yt:
        t = v['snippet']['title'].strip().lower()
        r = rows.setdefault(t, {'title': v['snippet']['title'], 'yt': 0, 'tt': 0, 'ret1': None, 'ret3': None})
        r['yt'] = int(v.get('statistics', {}).get('viewCount', 0))
    for p in tt:
        c = (p.get('content') or '')
        a = p.get('analytics') or {}
        for t, r in rows.items():
            if c.lower().startswith(t[:40]):
                r['tt'] = a.get('views', 0)
                rc = a.get('retentionCurve') or {}
                r['ret1'] = rc.get('1'); r['ret3'] = rc.get('3')
    groups = {}
    matched = 0
    for t, r in rows.items():
        if t not in reqs: continue
        matched += 1
        c = classify(*reqs[t]); r.update(c)
        r['total'] = r['yt'] + r['tt']
        groups.setdefault(c['kind'], []).append(r)
    lines = ['# PERFORMANCE (auto-generated %s by trends/perf.py)' % date.today().isoformat(), '',
             'Videos with data: %d (matched to requests/ by title: %d). TikTok posts parsed: %d.' % (len(rows), matched, len(tt))]
    if matched < 15:
        lines += ['', '**Too little data (<15 matched videos): treat everything below as an indication only. Do not drop a format because of it.**']
    lines += ['', '| format | videos | median views (YT+TT) | best |', '|---|---|---|---|']
    ranking = []
    for k, rs in groups.items():
        med = st.median([x['total'] for x in rs]); best = max(rs, key=lambda x: x['total'])
        ranking.append((med, k)); lines.append('| %s | %d | %s | %s (%d) |' % (k, len(rs), med, best['title'][:50], best['total']))
    tt_groups = {}
    for g in groups.values():
        for x in g: tt_groups.setdefault(x['title_type'], []).append(x['total'])
    lines += ['', '| title type | videos | median views |', '|---|---|---|']
    for k, v in tt_groups.items(): lines.append('| %s | %d | %s |' % (k, len(v), st.median(v)))
    r1 = [x['ret1'] for g in groups.values() for x in g if x.get('ret1') is not None]
    r3 = [x['ret3'] for g in groups.values() for x in g if x.get('ret3') is not None]
    if r1:
        lines += ['', 'TikTok retention: %.0f%% still watching at second 1, %.0f%% at second 3 (average of %d posts). A big drop here means the hook (scene 1) is the problem.' % (100 * st.mean(r1), 100 * st.mean(r3), len(r1))]
    lines += ['', '## Rules for SCOUT / VERIFIER (read before every run)']
    ranking.sort(reverse=True)
    if ranking: lines.append('- Currently leading format by median views: **%s** (weak evidence if data is thin). Give it a +1 in SCOUT scoring, never exclude others.' % ranking[0][1])
    lines.append('- Keep testing one variable at a time (title type, hook length, format); log each in trends/LOG.csv.')
    open(OUT, 'w').write('\n'.join(lines) + '\n')
    print('\n'.join(lines))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
