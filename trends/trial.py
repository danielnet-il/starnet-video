#!/usr/bin/env python3
"""Openings trial (EXPERIMENT.md): compare `new` and `current` openings per channel. Free, no network.
Usage: python3 -I trends/trial.py DIR [START END]   (dates YYYY-MM-DD, Asia/Jerusalem; default = the trial)
DIR holds tt_raw.txt (Real Cost) and/or tt_raw_natsu.txt (NaTsU): values of those Make datastore records."""
import json, os, statistics as st, sys
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

TRIAL = (date(2026, 12, 27), date(2027, 1, 9))
MIN_AGE = timedelta(hours=48)
MIN_VIEWS = 50  # below this the curve is a handful of people

def posts(text):
    dec = json.JSONDecoder(); i = 0; out = {}
    while (j := text.find('{"_id"', i)) >= 0:
        try: o, i = dec.raw_decode(text, j)
        except ValueError: i = j + 6; continue
        out[o['_id']] = o
    return list(out.values())

def ts(s): return datetime.fromisoformat(s.replace('Z', '+00:00'))

def rows(text, start, end):
    for p in posts(text):
        a = p.get('analytics') or {}; curve = a.get('retentionCurve') or {}
        pub = ts(p['publishedAt']); day = pub.astimezone(ZoneInfo('Asia/Jerusalem')).date()
        if not start <= day <= end or curve.get('3') is None or not a.get('lastUpdated'): continue
        if ts(a['lastUpdated']) - pub < MIN_AGE: continue
        if a.get('views', 0) < MIN_VIEWS: print(f"  left out (only {a.get('views', 0)} views): {day} {(p.get('content') or '')[:50]}"); continue
        in_trial = TRIAL[0] <= day <= TRIAL[1]
        yield {'day': day, 'variant': ('current' if (day - TRIAL[0]).days % 2 else 'new') if in_trial else 'outside trial',
               's1': curve.get('1', 0), 's3': curve['3'], 'views': a.get('views', 0), 'il': (a.get('audienceCountries') or {}).get('IL'),
               'title': (p.get('content') or '')[:60]}

def main():
    start, end = (date.fromisoformat(x) for x in sys.argv[2:4]) if len(sys.argv) > 3 else TRIAL
    for name, f in (('Real Cost', 'tt_raw.txt'), ('NaTsU', 'tt_raw_natsu.txt')):
        path = os.path.join(sys.argv[1], f)
        if not os.path.exists(path): print(f'{name}: no data file'); continue
        rs = sorted(rows(open(path, encoding='utf-8').read(), start, end), key=lambda r: r['day'])
        print(f'\n{name}: {len(rs)} measured videos, {start} to {end}')
        for r in rs: print(f"  {r['day']} {r['variant']:13} s1 {r['s1']:.0%} s3 {r['s3']:.0%} views {r['views']} IL {r['il']} | {r['title']}")
        mean = {}
        for v in sorted({r['variant'] for r in rs}):
            g = [r for r in rs if r['variant'] == v]; mean[v] = st.mean(r['s3'] for r in g)
            print(f"  {v}: n={len(g)} s1 {st.mean(r['s1'] for r in g):.1%} s3 {mean[v]:.1%} median views {st.median(r['views'] for r in g):g}")
        if 'new' in mean and 'current' in mean: print(f"  new minus current at second 3: {100 * (mean['new'] - mean['current']):+.1f} points")
        if len(rs) < 10: print('  Fewer than 10 measured videos: too early to judge the direction.')
        else:
            med = st.median(r['views'] for r in rs); best = max(mean.values())
            print(f"  Direction: {'NOT WORKING' if best < .30 and med < 500 else 'keep going'} (best s3 {best:.1%}, median views {med:g})")

if __name__ == '__main__': main()
