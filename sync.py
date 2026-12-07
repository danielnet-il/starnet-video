"""Word-level sync: when should each ON-SCREEN hook word appear, so it shows as the narrator says it.
No speech recognition needed: expected spoken words come from the narration text, time comes from the voice
audio itself (voiced intervals), then screen words are aligned to spoken words (numbers, 'X' -> times, '=' -> equals)."""
import re, subprocess, difflib

ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()

def num_words(n):
    if n < 20: return [ONES[n]]
    if n < 100: return [TENS[n // 10]] + ([ONES[n % 10]] if n % 10 else [])
    if n < 1000: return [ONES[n // 100], 'hundred'] + (num_words(n % 100) if n % 100 else [])
    if n < 1000000: return num_words(n // 1000) + ['thousand'] + (num_words(n % 1000) if n % 1000 else [])
    return num_words(n // 1000000) + ['million'] + (num_words(n % 1000000) if n % 1000000 else [])

SYM = {'x': ['times'], '=': ['equals'], '+': ['plus'], '-': ['minus'], '&': ['and']}

def expand(tok):
    """screen token -> list of words as they would be spoken"""
    t = tok.strip().lower()
    if t in SYM: return SYM[t]
    out = []
    dollar = t.startswith('$'); pct = t.endswith('%')
    core = re.sub(r'[^0-9a-z.]', '', t)
    m = re.fullmatch(r'(\d+)(?:\.(\d+))?', core)
    if m:
        out = num_words(int(m.group(1)))
        if m.group(2): out += ['point'] + [ONES[int(c)] for c in m.group(2)]
        if dollar: out.append('dollars' if int(m.group(1)) != 1 else 'dollar')
        if pct: out.append('percent')
        return out
    w = re.sub(r"[^a-z']", '', t)
    return [w] if w else []

def voiced_intervals(wav, noise='-35dB', d=0.08):
    r = subprocess.run(['ffmpeg', '-v', 'info', '-i', wav, '-af', f'silencedetect=noise={noise}:d={d}', '-f', 'null', '-'], capture_output=True, text=True)
    total = None
    mt = re.search(r'Duration: (\d+):(\d+):([\d.]+)', r.stderr)
    if mt: total = int(mt.group(1)) * 3600 + int(mt.group(2)) * 60 + float(mt.group(3))
    sil = []; cur = None
    for line in r.stderr.splitlines():
        a = re.search(r'silence_start: ([\d.\-]+)', line)
        b = re.search(r'silence_end: ([\d.]+)', line)
        if a: cur = max(0.0, float(a.group(1)))
        if b and cur is not None: sil.append((cur, float(b.group(1)))); cur = None
    if cur is not None and total: sil.append((cur, total))
    voiced, t = [], 0.0
    for s, e in sil:
        if s - t > 0.05: voiced.append((t, s))
        t = e
    if total and total - t > 0.05: voiced.append((t, total))
    return voiced or [(0.0, total or 1.0)]

def spoken_times(narration, wav):
    """list of (word, start_time_in_wav) for the narration, using the audio's own pauses"""
    words, ends_phrase = [], []
    for raw in narration.split():
        w = re.sub(r"[^a-z0-9']", '', raw.lower())
        if not w: continue
        words.append(w); ends_phrase.append(bool(re.search(r'[,.;:?!]$', raw)))
    if not words: return []
    voiced = voiced_intervals(wav)
    # phrases = runs of words ended by punctuation
    phrases, cur = [], []
    for w, e in zip(words, ends_phrase):
        cur.append(w)
        if e: phrases.append(cur); cur = []
    if cur: phrases.append(cur)
    sentences, cur = [], []
    for raw in narration.split():
        w = re.sub(r"[^a-z0-9']", '', raw.lower())
        if not w: continue
        cur.append(w)
        if re.search(r'[.?!]$', raw): sentences.append(cur); cur = []
    if cur: sentences.append(cur)
    if len(phrases) == len(voiced):
        segs = list(zip(phrases, voiced))
    elif len(sentences) == len(voiced):
        segs = list(zip(sentences, voiced))
    else:   # pauses do not match punctuation: spread all words over the whole voiced span with small pause weights
        a, z = voiced[0][0], voiced[-1][1]
        segs = [(words, (a, z))]
    out = []
    for ws, (a, z) in segs:
        weights = [max(1, len(w)) + 1.5 for w in ws]   # +1.5 ~ vowel/beat cost so short words are not instant
        tot = sum(weights); t = a
        for w, wt in zip(ws, weights):
            out.append((w, t)); t += (z - a) * wt / tot
    return out

def hook_cues(hook, narration, wav):
    """start time (seconds after the narration starts) for every word of the on-screen hook text"""
    screen = hook.upper().split(' ')
    spoken = spoken_times(narration, wav)
    if not spoken: return None
    sw = [w for w, _ in spoken]
    exp, owner = [], []
    for i, tok in enumerate(screen):
        for w in expand(tok): exp.append(w); owner.append(i)
    first = {}
    sm = difflib.SequenceMatcher(None, exp, sw, autojunk=False)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            first.setdefault(owner[a + k], spoken[b + k][1])
    cues = [first.get(i) for i in range(len(screen))]
    # fill gaps by interpolation (monotonic)
    known = [(i, t) for i, t in enumerate(cues) if t is not None]
    if not known:
        a, z = spoken[0][1], spoken[-1][1]
        return [a + (z - a) * i / max(1, len(screen) - 1) for i in range(len(screen))]
    out = []
    for i in range(len(screen)):
        if cues[i] is not None: out.append(cues[i]); continue
        prev = [(j, t) for j, t in known if j < i]; nxt = [(j, t) for j, t in known if j > i]
        if prev and nxt:
            (j0, t0), (j1, t1) = prev[-1], nxt[0]; out.append(t0 + (t1 - t0) * (i - j0) / (j1 - j0))
        elif nxt: out.append(max(0.0, nxt[0][1] - 0.25 * (nxt[0][0] - i)))
        else: out.append(prev[-1][1] + 0.25 * (i - prev[-1][0]))
    for i in range(1, len(out)): out[i] = max(out[i], out[i - 1])   # never go backwards
    return [round(t, 3) for t in out]
