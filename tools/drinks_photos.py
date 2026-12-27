"""Drinks (TV 6): photos for Smoothies (Tropical Sunshine), Milkshakes, Dole Whip float and Root Beer float; Mangonada
photo a little smaller and a new Mangonada description. Run on D6."""
import glob
f=glob.glob('sweetshop/project/D6-*.dc.html')[0]; s=open(f).read()
B={'dole':'/_blob/9d8c47615febe347deb62ba0cfe4f09e','trop':'/_blob/b6bce9b11487bfe736bb540c7992e7c9','shake':'/_blob/ecc6ffa1514c62cf1db4ea69367d8c3b','root':'/_blob/155de89a180e9c95e13c1badb331891d'}
def pic(src,alt,h,w):
    return ('<div style="position: relative; width: %dpx; height: %dpx; flex: none; display: flex; align-items: flex-end; justify-content: center">\n'
            '<div style="position: absolute; left: 0px; right: 0px; top: %dpx; bottom: 0px; background: #62CADB; opacity: 0.45; border-radius: 46%% 54%% 42%% 58%% / 55%% 45%% 55%% 45%%"></div>\n'
            '<img src="%s" alt="%s" style="position: relative; height: %dpx; max-width: %dpx; object-fit: contain">\n</div>\n')%(w,h,round(h*0.2),src,alt,h,w+40)
def rep(old,new):
    global s; assert s.count(old)==1, old[:80]; s=s.replace(old,new)
# Mangonada: new description, smaller photo
rep('Ice Blended Mangos, Mango Nectar &amp; Lime Juice, Chamoy Sauce, Tajin &amp; Chamoy Spices, Fresh Mango, Tama-Roca Candy Stick',
    'Icy blended mango with a sweet-tangy chamoy swirl and a kick of Taj&iacute;n. Sweet, spicy and seriously refreshing!')
rep('<div style="position: relative; width: 144px; height: 228px; flex: none; display: flex; align-items: flex-end; justify-content: center">',
    '<div style="position: relative; width: 144px; height: 196px; flex: none; display: flex; align-items: flex-end; justify-content: center">')
rep('alt="Mangonada" style="position: relative; height: 228px">','alt="Mangonada" style="position: relative; height: 196px">')
# Smoothies: wrap the name + flavors with a photo
i=s.index('>Smoothies</h2>'); a=s.rfind('<div style="display: flex; flex-direction: column; gap: 12px">',0,i)
j=s.index('</span>\n</div>\n</div>',i)+len('</span>\n</div>\n</div>')
col=s[a:j].replace('<div style="display: flex; flex-direction: column; gap: 12px">','<div style="flex: 1; display: flex; flex-direction: column; gap: 12px">',1)
s=s[:a]+'<div style="display: flex; align-items: center; gap: 18px">\n'+col+'\n'+pic(B['trop'],'Tropical Sunshine smoothie',176,170)+'</div>'+s[j:]
# Milkshakes
old='<div style="display: flex; flex-direction: column; gap: 8px">\n<h2 style="margin: 0; font-family: \'Fredoka\', sans-serif; font-size: 54px; font-weight: 600; line-height: 1">Milkshakes</h2>\n<p style="margin: 0; font-size: 25px; font-weight: 600; line-height: 33px; color: #4B4E9E">Hand blended ice cream of your choice, Whipped Cream &amp; Cherry</p>\n</div>'
rep(old,'<div style="display: flex; align-items: center; gap: 18px">\n'+old.replace('<div style="display: flex; flex-direction: column; gap: 8px">','<div style="flex: 1; display: flex; flex-direction: column; gap: 8px">',1)+'\n'+pic(B['shake'],'Strawberry milkshake',176,120)+'</div>')
# Floats: photo at the right of each box
BOX='<div style="background: #EAF8FA; border-radius: 26px; padding: 26px 32px; display: flex; flex-direction: column; gap: 8px">\n<h3 style="margin: 0; font-family: \'Fredoka\', sans-serif; font-size: 52px; font-weight: 600; line-height: 1.05">%s</h3>'
for name,key,alt in (('Dole Whip','dole','Dole Whip float'),('Root Beer','root','Root beer float')):
    old=BOX%name; new=old.replace('padding: 26px 32px; display: flex','position: relative; padding: 26px 190px 26px 32px; display: flex',1)
    new+='\n<img src="%s" alt="%s" style="position: absolute; right: 18px; bottom: 8px; height: 215px; max-width: 170px; object-fit: contain">'%(B[key],alt)
    rep(old,new)
open(f,'w').write(s); print('ok')
