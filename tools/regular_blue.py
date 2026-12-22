"""Regular look: background (and the margin round the menu) becomes the darker blue #79D2E0, the New Year blue.
Thanksgiving and Christmas used the Regular colour; they are pinned to their old pale #EAF8FA so they don't change.
Run from the work folder on D1-6."""
import glob
OLD='position: relative; background: #EAF8FA; padding: 28px 48px'
NEW='position: relative; background: #79D2E0; padding: 28px 48px'
PIN='.season-tg,.season-xmas{background:#EAF8FA!important}\n'
for f in sorted(glob.glob('sweetshop/project/D[1-6]-*.dc.html')):
    s=open(f).read()
    if NEW not in s: assert s.count(OLD)==1,f; s=s.replace(OLD,NEW)
    if PIN not in s: s=s.replace('.season-ny{background:#79D2E0!important}\n','.season-ny{background:#79D2E0!important}\n'+PIN,1); assert PIN in s
    open(f,'w').write(s); print(f,'ok')
