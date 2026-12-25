"""Bananarama has Heath bar (almonds): add the nut mark after its description. Run on D2."""
import glob, re
f=glob.glob('sweetshop/project/D2-*.dc.html')[0]; s=open(f).read()
nut=re.search(r'<svg viewBox="0 0 24 34" width="18" height="26" style="vertical-align: -5px; margin-left: 6px" aria-label="contains nuts">.*?</svg>',s,re.S).group(0)
old='with crunchy toffee &amp; gooey caramel.</p>'
assert s.count(old)==1
s=s.replace(old,'with crunchy toffee &amp; gooey <span style="white-space: nowrap">caramel.'+nut+'</span></p>')
open(f,'w').write(s); print('ok')
