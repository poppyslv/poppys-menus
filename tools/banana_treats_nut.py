"""Nut mark after the Frozen Banana Treats description (Treats, TV 3). Run on D3 after nut_marks_cakes.py."""
import glob, re
f=glob.glob('sweetshop/project/D3-*.dc.html')[0]; s=open(f).read()
nut=re.search(r'<svg viewBox="0 0 24 34" width="18" height="26" style="vertical-align: -5px; margin-left: 6px; margin-right: 0" aria-label="contains nuts">.*?</svg>',s,re.S).group(0)
m=re.search(r'(>Frozen Banana Treats</h2>\s*<p[^>]*>)(.*?)(</p>)',s,re.S); assert m
txt=m.group(2).rstrip(); head,last=txt.rsplit(' ',1)
s=s[:m.start(2)]+head+' <span style="white-space: nowrap">'+last+nut+'</span>'+s[m.end(2):]
open(f,'w').write(s); print('ok:',txt[-40:])
