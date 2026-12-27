"""Smoothies (Drinks, TV 6): swap in the second Tropical Sunshine photo (pineapple, coconut, guava and grapes). Run on D6."""
import glob
f=glob.glob('sweetshop/project/D6-*.dc.html')[0]; s=open(f).read()
old='/_blob/b6bce9b11487bfe736bb540c7992e7c9'; assert s.count(old)==1
s=s.replace(old,'/_blob/ad116d318e3bf2de0403f0fcbfa003f9'); open(f,'w').write(s); print('ok')
