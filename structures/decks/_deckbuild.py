"""Build a generic BuildBelong slide deck for a structure from the #96 deck template.
usage: python3 deckbuild.py N [N ...]
"""
import json, re, sys, os, shutil, html
R = '/home/claude/buildbelong.org/structures'
T = open(f'{R}/decks/096/index.html').read()
D = {c['n']: c for c in json.load(open(f'{R}/data.json'))}
E = lambda s: html.escape(s, quote=True)
EMO = ['✏️', '🤝', '🗣️', '🔁', '⭐', '🧠', '🎯', '📣']
COL = ['var(--sky)', 'var(--pink)', 'var(--sun)', 'var(--mint)', 'var(--purple)', 'var(--sky)', 'var(--pink)', 'var(--sun)']

def clean(s):
    s = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', s)
    return re.sub(r'\s+', ' ', s.replace('**', '').replace('*', '').replace('⚠️', '')).strip()

def parse_step(s):
    m = re.match(r'\*\*(.+?)\*\*\s*(.*)', s.strip())
    head, rest = (m.group(1), m.group(2)) if m else (s, '')
    head = head.strip().rstrip('.')
    tm = re.search(r'\(([^)]*)\)\s*$', head)
    t = ''
    if tm:
        t = tm.group(1); head = head[:tm.start()].strip().rstrip('.')
    q = re.search(r'\*"([^"]+)"\*', rest)
    quote = q.group(1) if q else ''
    detail = clean(re.sub(r'\*"[^"]+"\*', '', rest))
    detail = re.sub(r'(\s*[—–]\s*){2,}', ' — ', detail).strip(' —–:;,')
    return head, t, detail, quote

def secs(t):
    m = re.search(r'(\d+(?:\.\d+)?)\s*(?:[–-]\s*(\d+(?:\.\d+)?))?\s*(sec|min)', t or '')
    if not m: return 120
    v = float(m.group(2) or m.group(1))
    v = v * 60 if m.group(3) == 'min' else v
    return int(max(15, min(900, v)))

def presets(d):
    base = sorted({max(15, d // 2), d, d + (30 if d < 120 else 60), d * 2})
    return ','.join(str(x) for x in base[:4])

def short(s, n):
    s = clean(s)
    if len(s) <= n: return s
    cut = s[:n].rsplit(' ', 1)[0].rstrip(',;:')
    return cut + '…'

def first_sentence(s):
    s = clean(s)
    m = re.match(r'(.+?[.!?])(\s|$)', s)
    return (m.group(1) if m else s)

def block(start, end_marker):
    i = T.find(start); j = T.find(end_marker, i)
    return T[i:j]

def build(n):
    c = D[n]
    steps = [parse_step(s) for s in c['steps']]
    ns = len(steps)
    explain = [clean(x) for x in (c.get('explain') or [])]
    name = c['short'] if len(c['short']) <= 40 else c['short'].split('·')[0].strip()
    parts = [p.strip() for p in re.split(r'\s*[·&]\s*', name)]
    h1 = E(name)
    goal = short(first_sentence(c.get('why', '')), 150)
    chips = [f"⏱ {c.get('time','')}", f"👥 {c.get('group','')}", f"🚶 {c.get('mb', c.get('move',''))} · 🔊 {c.get('noise','')}"]
    key = f'bb{n}'

    head = T[:T.find('<body')]
    head = re.sub(r'<title>.*?</title>', f'<title>{E(name)}</title>', head)
    head = re.sub(r'<meta name="claude:search" content="[^"]*">',
                  f'<meta name="claude:search" content="{E("A classroom slide deck for the " + name + " cooperative learning structure: the goal, click-to-reveal directions, one slide per step with a photo and a countdown timer, and a debrief. Black, pink, purple and sky-blue sticker style with photos of teens in a neon-lit classroom.")}">', head)

    body0 = T[T.find('<body'):T.find('<!-- 1 · TITLE -->')]
    s1css = block('<!-- 1 · TITLE -->', '<section class="slide" id="s1"')
    s2css = block('<!-- 2 · DIRECTIONS -->', '<section class="slide" id="s2"')
    cols = 3 if ns >= 7 else 2
    s2css = s2css.replace('</style>', f'#s2 .grid{{grid-template-columns:repeat({cols},minmax(0,1fr))!important}}#s2 .card:nth-child(5){{grid-column:auto}}#s2 .card:last-child:nth-child({"3n+1" if cols==3 else "odd"}){{grid-column:1/-1}}#s2 .t{{font-size:calc(var(--u)*{1.6 if ns>=7 else 1.85 if ns>=6 else 2.05})!important}}#s2 .card{{min-height:calc(var(--u)*{7 if ns>=6 else 9.4});gap:calc(var(--u)*{1.2 if ns>=7 else 2});padding-left:calc(var(--u)*{1.6 if ns>=7 else 2.4})}}#s2 .em{{font-size:calc(var(--u)*{3.6 if ns>=7 else 4.8})}}#s2 .grid{{row-gap:calc(var(--u)*{1.5 if ns>=6 else 1.9})!important}}#s2 .card:nth-child(6){{box-shadow:calc(var(--u)*.7) calc(var(--u)*.7) 0 var(--sky)}}#s2 .card:nth-child(7){{box-shadow:calc(var(--u)*.7) calc(var(--u)*.7) 0 var(--pink)}}\n.step h2.xs{{font-size:calc(var(--u)*5.2);white-space:normal;line-height:.95}}.thk .hd h2.xs{{font-size:calc(var(--u)*5.6)}}\n</style>', 1)

    out = [head, body0, s1css]
    out.append(f'''<section class="slide" id="s1" aria-label="Slide 1: Title and goal">
<div class="wrap">
<div>
<img class="logo" src="img/logo.webp" alt="BuildBelong">
<h1 class="d" style="font-size:calc(var(--u)*{6.6 if len(name)<=22 else 5.2 if len(name)<=34 else 4.4})">{h1}</h1>
<div class="card goal">🎯 <b>The Goal:</b> {E(goal)}</div>
<div class="chips">{''.join(f'<span class="chip">{E(x)}</span>' for x in chips)}</div>
</div>
<div class="right">
<img class="photo" src="../../img/s/{n:03d}.webp" alt="Students doing {E(name)} together in a neon-lit classroom">
<div class="stk k">Let’s go!</div>
</div>
</div>
</section>''')
    out.append(s2css)
    cards = []
    for i, (t, tm, det, q) in enumerate(steps):
        txt = explain[i] if len(explain) == ns else det
        inner = f'<p class="n">{E(t.upper())}</p><p class="t">{E(short(txt, 120 if ns<=4 else 90 if ns<=6 else 64))}</p>' if txt else f'<p class="n">STEP {i+1}</p><p class="t">{E(t)}</p>'
        cards.append(f'<div class="card"><span class="em">{EMO[i % len(EMO)]}</span><div>{inner}</div></div>')
    out.append(f'''<section class="slide" id="s2" aria-label="Slide 2: Directions">
<div class="head"><h2 class="d">How It Works</h2><span class="hint2">Click or press → to reveal the next step</span></div>
<div class="grid" data-build>
{chr(10).join(cards)}
</div>
</section>''')
    for i, (t, tm, det, q) in enumerate(steps):
        j = i + 1; sn = j + 2
        sec = secs(tm)
        sub = short(det or (explain[i] if len(explain) == ns else ''), 110)
        lis = []
        if tm: lis.append(f'⏱ {tm}')
        if q and i > 0: lis.append(f'💬 “{short(q, 60)}”')
        if len(lis) < 2: lis.append(f"👥 {c.get('group','')}")
        hcls = 'xs' if len(t) > 11 else ''
        img = f'../../img/st/{n:03d}-{j}.webp'
        alt = E(f'Students at step {j}: {t}')
        if i == 0:
            out.append(f'''<section class="slide step thk" id="s{sn}" style="--c:{COL[i]}" aria-label="Slide {sn}: {E(t)}">
<div class="hd">
<span class="badge k">Step {j}</span>
<h2 class="d {hcls}">{E(t)}</h2>
{f'<p class="sub">{E(short(sub, 70))}</p>' if sub and len(t) <= 12 else '<p class="sub"></p>'}
<div class="card timer mini" data-presets="{presets(sec)}" data-def="{sec}"></div>
</div>
<div class="tb">
<div class="lc">
<img class="photo" src="{img}" alt="{alt}">
<ul>{''.join(f'<li>{E(x)}</li>' for x in lis)}</ul>
</div>
<label class="card prompt"><span class="lbl">📚 TODAY’S TOPIC</span><textarea class="pIn" placeholder="Click here and type today’s topic, prompt or task…"></textarea></label>
</div>
</section>''')
        else:
            out.append(f'''<section class="slide step" id="s{sn}" style="--c:{COL[i]}" aria-label="Slide {sn}: {E(t)}">
<div class="top"><span class="badge k">Step {j}</span><p class="q"><span>📚</span><span class="qt"></span></p></div>
<div class="body">
<div class="left">
<img class="photo" src="{img}" alt="{alt}">
<ul>{''.join(f'<li>{E(x)}</li>' for x in lis)}</ul>
</div>
<div>
<h2 class="d {hcls}">{E(t)}</h2>
{f'<p class="sub">{E(sub)}</p>' if sub else ''}
<div class="card timer " data-presets="{presets(sec)}" data-def="{sec}"></div>
</div>
</div>
</section>''')
    deb = T[T.find('<!-- DEBRIEF -->'):T.find('<section class="slide deb"')]
    remix = []
    for r in (c.get('remix') or [])[:2]:
        m = re.match(r'\*\*(.+?):?\*\*:?\s*(.*)', r)
        remix.append(f'🔁 {clean(m.group(1)).rstrip(":")}: {short(m.group(2), 70)}' if m else '🔁 ' + short(r, 80))
    dsn = ns + 3
    out.append(deb)
    out.append(f'''<section class="slide deb" id="s{dsn}" aria-label="Slide {dsn}: Debrief">
<div class="head"><h2 class="d">Debrief</h2><span class="k">how did that go?</span></div>
<div class="grid">
<div class="qs"><div class="card"><span class="em">⭐</span><p>What’s one thing you learned from a teammate today?</p></div><div class="card"><span class="em">🤝</span><p>What helped our team work well together?</p></div><div class="card"><span class="em">🔧</span><p>What’s one thing we’d do differently next time?</p></div></div>
<div class="side">
<div class="five"><h3>Fist To Five ✋</h3><p>How well did everyone get a voice?</p><div class="hands" aria-hidden="true"><span>✊</span><span>☝️</span><span>✌️</span><span>🤟</span><span>🖖</span><span>🖐️</span></div></div>
<div class="remix"><h3>Remix It Next Time</h3>{''.join(f'<span class="chip">{E(x)}</span>' for x in remix)}</div>
</div>
</div>
</section>''')
    tail = T[T.find('<div class="foot">'):]
    tail = tail.replace('Cooperative Learning #96', f'Cooperative Learning #{n}')
    tail = re.sub(r'<span id="pg">1 / \d+</span>', f'<span id="pg">1 / {dsn}</span>', tail)
    tail = tail.replace('>💬 Question<', '>📚 Topic<').replace('Set today’s prompt', 'Set today’s topic')
    tail = tail.replace('💬 Today’s Question', '📚 Today’s Topic').replace('What’s one thing you’re looking forward to this week?', 'Today’s topic, prompt or task')
    tail = re.sub(r'const RUN=\{.*?\};', 'const RUN=null;', tail, count=1, flags=re.S)
    tail = tail.replace("'bb96", f"'{key}").replace('/^#s(\\d)$/', '/^#s(\\d+)$/')
    assert "bb96" not in tail
    out.append(tail)
    doc = '\n'.join(out)
    dd = f'{R}/decks/{n:03d}'
    os.makedirs(f'{dd}/img', exist_ok=True)
    shutil.copy(f'{R}/decks/096/img/logo.webp', f'{dd}/img/logo.webp')
    open(f'{dd}/index.html', 'w').write(doc)
    slides = ['Title and The Goal', f'How it works: {ns} cards you reveal one at a time']
    for i, (t, tm, det, q) in enumerate(steps):
        slides.append(f'Step {i+1} {t}: ' + ('big editable topic card + ' if i == 0 else 'photo + ') + f'{secs(tm)//60 if secs(tm)>=60 else secs(tm)}{"-min" if secs(tm)>=60 else "s"} timer')
    slides.append('Debrief')
    return slides

if __name__ == '__main__':
    S = json.load(open(f'{R}/site.json'))
    for a in sys.argv[1:]:
        n = int(a)
        sl = build(n)
        S['decks'][str(n)] = f'decks/{n:03d}/'
        S['deckSlides'][str(n)] = sl
        print(n, len(sl), 'slides')
    json.dump(S, open(f'{R}/site.json', 'w'), ensure_ascii=False, separators=(',', ':'))
