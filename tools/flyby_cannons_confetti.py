"""Drafts D1-6:
 - fly-bys (sleigh, New Year plane, cupid, leprechaun): steady speed in a straight line; each TV starts 2.4 s
   after the one before = the moment the nose leaves the previous screen (800 px/s)
 - New Year: corner confetti cannons removed
 - New Year: only about 20% of the confetti in front of the menus, the rest behind the cards"""
import re, glob
FLY = '@keyframes wallfly{0%{transform:translate(-1000px,15px)}3.042%{transform:translate(1920px,15px)}100%{transform:translate(1920px,15px)}}'
for f in sorted(glob.glob('sweetshop/project/D[1-6]-*.dc.html')):
    n = int(f.split('/')[-1][1])
    s = open(f, encoding='utf-8').read()
    s = s.replace('</style>\n</helmet>', FLY + '\n</style>\n</helmet>', 1)
    for cls in ('xm-sleigh', 'vd-cupid', 'sp-fly', 'ny-plane'):
        old = re.search(r'\.%s\{[^}]*\}' % cls, s).group(0)
        new = old.replace('transform:translate(-900px,40px)', 'transform:translate(-1000px,15px)').replace('animation:xmsleigh 120s linear infinite', 'animation:wallfly 120s linear infinite')
        assert new != old, cls; s = s.replace(old, new)
        s, k = re.subn(r'(class="%s" data-wave="\d" data-period="120" data-gap=")2\.43(")' % cls, r'\g<1>2.4\2', s)
        if cls != 'ny-plane': assert k == 1, (cls, k)
    off = 60 + (n - 1) * 2.4
    s, k = re.subn(r'class="ny-plane" data-sync="120,[\d.]+" style="animation-delay: -[\d.]+s"', f'class="ny-plane" data-sync="120,{off:.2f}" style="animation-delay: -{off:.2f}s"', s)
    assert k == 1
    # remove the corner cannons
    s, k = re.subn(r'<div class="ny-can".*?</svg></div>', '', s)
    assert k == 2, k
    # confetti: keep ~20% in front, move the rest behind the cards
    a0 = s.index('<div class="ny">'); a1 = s.index('\n', a0); line = s[a0:a1]
    thin = re.search(r'<div class="ny-thin"[^>]*>((?:<div class="ny-c"[^>]*><i[^>]*></i></div>)*)</div>', line)
    topen = re.match(r'<div class="ny-thin"[^>]*>', thin.group(0)).group(0)
    tpieces = re.findall(r'<div class="ny-c"[^>]*><i[^>]*></i></div>', thin.group(1)); assert len(tpieces) == 11
    line = line.replace(thin.group(0), '', 1)
    pieces = re.findall(r'<div class="ny-c"[^>]*><i[^>]*></i></div>', line); assert len(pieces) == 11, len(pieces)
    for p in pieces: line = line.replace(p, '', 1)
    front = ''.join(pieces[:2]) + topen + ''.join(tpieces[:2]) + '</div>'
    back = ''.join(pieces[2:]) + topen + ''.join(tpieces[2:]) + '</div>'
    line = line.replace('<div class="ny">', '<div class="ny">' + front, 1)
    s = s[:a0] + line + s[a1:]
    b0 = s.index('<div class="ny-back">') + len('<div class="ny-back">')
    s = s[:b0] + back + s[b0:]
    open(f, 'w', encoding='utf-8').write(s)
    print(f.split('/')[-1], 'ok')
