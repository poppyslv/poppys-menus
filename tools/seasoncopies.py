"""Regenerate the canvas rows.
Permanent rows: regular menus (M1-6) + one row per season the live designs support
  (T Thanksgiving, X Christmas, N New Year, W Winter - a season appears once M1 has its preview switch).
Drafts: base drafts D1-6 (local only, not shown on the canvas) + one row per affected look,
  listed in sweetshop/drafts.json as [prefix, previewProp, row note]. No D files -> "Drafts – none".
Run from the scratchpad folder: python3 -I tools/seasoncopies.py"""
import json, os, re
d = 'sweetshop/project/'
M = [('M1-IceCream', 'Ice Cream'), ('M2-Sundaes', 'Specialty Sundaes'), ('M3-Treats', 'Treats'),
     ('M4-Cakes', 'Ice Cream Cakes'), ('M5-HotFresh', 'Hot Stuff'), ('M6-Drinks', 'Drinks')]
SEASONS = [('T', 'thanksgivingPreview', 'Thanksgiving', 'Thanksgiving – automatic Nov 1 to Thanksgiving Day'),
           ('X', 'christmasPreview', 'Christmas', 'Christmas – automatic from the day after Thanksgiving to Dec 19'),
           ('N', 'newYearPreview', 'New Year', 'New Year – automatic Dec 20 to Jan 10'),
           ('W', 'winterPreview', 'Winter', 'Winter Wonderland – automatic Jan 11 to Jan 31'),
           ('V', 'valentinePreview', 'Valentine', 'Valentine’s Day – automatic Feb 1 to Feb 14'),
           ('P', 'stPatricksPreview', 'St Patrick', 'St Patrick’s Day – automatic Mar 1 to Mar 17')]
LABEL = {p: l for _, p, l, _ in SEASONS}

def switch_on(s, prop):
    a = '"%s":{"editor":"boolean","default":false' % prop
    assert s.count(a) == 1, prop
    return s.replace(a, a.replace('false', 'true'))

c = json.load(open(d + 'canvas.json'))
boards, order, notes = {}, [], {}
m1 = open(d + M[0][0] + '.dc.html').read()
rows = [('', None, 'Regular', 'Regular menus – TVs 1 to 6, left to right (all year)')] + [r for r in SEASONS if '"%s":' % r[1] in m1]
y = 0
for pre, prop, label, note in rows:
    notes['row' + label.replace(' ', '')] = {'x': 0, 'y': y, 'text': note, 'kind': 'title1', 'maxW': 11920}
    for i, (f, t) in enumerate(M, 1):
        if pre:
            s = switch_on(open(d + f + '.dc.html').read(), prop).replace('<title>', '<title>%s – ' % label, 1)
            name = f'{pre}{i}-{f[3:]}.dc.html'; open(d + name, 'w').write(s); title = f'{label} – TV {i} {t}'
        else:
            name = f + '.dc.html'; title = f'TV {i} – {t}'
        boards[name] = {'x': (i - 1) * 2000, 'y': y + 260, 'w': 1920, 'h': 1080, 'title': title}
        order.append(name)
    y += 1600

# Drafts
base = sorted(f for f in os.listdir(d) if re.match(r'^D\d-.*\.dc\.html$', f))
cfg = json.load(open('sweetshop/drafts.json')) if (base and os.path.exists('sweetshop/drafts.json')) else []
if base and not cfg:
    cfg = [['D', None, 'Drafts – changes waiting to go live (NOT on the TVs). Say GL to make them live.']]
keep = set()
if not base:
    notes['rowDrafts'] = {'x': 0, 'y': y, 'kind': 'title1', 'maxW': 11920, 'text': 'Drafts – none. Everything is live.'}
for k, (pre, prop, note) in enumerate(cfg):
    notes['rowDrafts' + ('' if k == 0 else pre)] = {'x': 0, 'y': y, 'kind': 'title1', 'maxW': 11920, 'text': note}
    for b in base:
        i = int(b[1]); t = M[i - 1][1]
        s = open(d + b).read()
        if prop:
            s = switch_on(s, prop).replace('<title>Draft – ', '<title>Draft – %s – ' % LABEL[prop], 1)
        name = pre + b[1:]; keep.add(name)
        if pre != 'D': open(d + name, 'w').write(s)
        boards[name] = {'x': (i - 1) * 2000, 'y': y + 260, 'w': 1920, 'h': 1080,
                        'title': 'Draft %s– TV %d %s' % ((LABEL[prop] + ' ') if prop else '', i, t)}
        order.append(name)
    y += 1600
# remove draft-row copies that are no longer used
for f in os.listdir(d):
    if re.match(r'^D[A-Z]\d-.*\.dc\.html$', f) and f not in keep: os.remove(d + f)
c['boards'] = boards; c['order'] = order; c['notes'] = notes
c['noteOrder'] = list(notes)
json.dump(c, open(d + 'canvas.json', 'w'), ensure_ascii=False, indent=1)
print('rows:', [r[2] for r in rows], '| draft rows:', [x[0] for x in cfg])
