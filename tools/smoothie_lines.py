"""Smoothie flavors on 3 lines (Drinks, TV 6): pills 16px side padding (was 18), 8px gap (was 10), photo area 150px (was 170). Run on D6 after drinks_photos.py."""
import glob
f=glob.glob('sweetshop/project/D6-*.dc.html')[0]; s=open(f).read()
i=s.index('>Smoothies</h2>'); j=s.index('</div>',i)
seg=s[i:j]; n=seg.count('padding: 6px 18px'); assert n==6, n
seg=seg.replace('padding: 6px 18px','padding: 6px 16px').replace('<div style="display: flex; flex-wrap: wrap; gap: 10px">','<div style="display: flex; flex-wrap: wrap; gap: 8px">')
s=s[:i]+seg+s[j:]
old='<div style="position: relative; width: 170px; height: 176px; flex: none'
assert s.count(old)==1; s=s.replace(old,old.replace('170px','150px'))
s=s.replace('alt="Tropical Sunshine smoothie" style="position: relative; height: 176px; max-width: 210px','alt="Tropical Sunshine smoothie" style="position: relative; height: 176px; max-width: 190px')
open(f,'w').write(s); print('ok')
