"""Move the New Year confetti (incl. the pieces that thin out during the fireworks) from the layer behind the
cards (.ny-back) to the front layer (.ny), like the Christmas snow. Fireworks stay behind the cards."""
import re, glob
for f in sorted(glob.glob('sweetshop/project/D[1-6]-*.dc.html')):
    s = open(f, encoding='utf-8').read()
    i = s.index('<div class="ny-back">'); j = s.index('\n', i); back = s[i:j]
    thin = re.findall(r'<div class="ny-thin"[^>]*>(?:<div class="ny-c"[^>]*><i[^>]*></i></div>)*</div>', back)
    assert len(thin) == 1, (f, len(thin))
    back2 = back.replace(thin[0], '')
    pieces = re.findall(r'<div class="ny-c"[^>]*><i[^>]*></i></div>', back2)
    for p in pieces: back2 = back2.replace(p, '', 1)
    assert 'ny-c' not in back2
    s = s[:i] + back2 + s[j:]
    k = s.index('<div class="ny">') + len('<div class="ny">')
    s = s[:k] + ''.join(pieces) + thin[0] + s[k:]
    open(f, 'w', encoding='utf-8').write(s)
    print(f.split('/')[-1], len(pieces), 'pieces +', thin[0].count('ny-c"'), 'thinning pieces moved to the front')
