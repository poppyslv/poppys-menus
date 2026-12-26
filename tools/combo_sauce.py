"""Combos (Hot Stuff, TV 5): add 'INCLUDES ONE SAUCE' under 'Donuts, Churros & Churrito Bites'. Run on D5."""
import glob
f=glob.glob('sweetshop/project/D5-*.dc.html')[0]; s=open(f).read()
old='<p style="margin: 8px 0 0; font-size: 24px; font-weight: 700; line-height: 30px">Donuts, Churros &amp; Churrito Bites</p>'
assert s.count(old)==1
s=s.replace(old,old+'\n<p style="margin: 6px 0 0; font-size: 20px; font-weight: 700; line-height: 26px; letter-spacing: 1px; opacity: 0.92">INCLUDES ONE SAUCE</p>')
open(f,'w').write(s); print('ok')
