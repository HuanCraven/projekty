# Zapracování nezávislé kontroly oseknutí bezpečnosti
import json,glob
files=sorted(glob.glob('data/temata_sc[2367].json')); D={f:json.load(open(f)) for f in files}
T={t['cislo']:t for f in files for t in D[f] if t.get('pol')==2}
def akt(c,old,new):
    for i,a in enumerate(T[c]['aktivity']):
        if old in a: T[c]['aktivity'][i]=a.replace(old,new); return
    raise SystemExit((c,old))
def rep(c,fld,old,new):
    assert old in T[c][fld],(c,old); T[c][fld]=T[c][fld].replace(old,new)
rep(38,'pozn',"nedělit děti podle skutečných znaků; kdo nechce, je pozorovatel.","nedělit děti podle skutečných znaků; vládcem je průvodce, ne dítě; hra nevychází za dveře třídy a končí viditelným výstupem z role; žádné skutečné totalitní symboly ani pozdravy; kdo nechce, je pozorovatel.")
rep(39,'pozn',"jen se souhlasem rodiny.","jen se souhlasem rodiny; plakáty o konkrétních režimech nezveřejňovat na webu (mohlo by to ohrozit příbuzné dítěte v té zemi).")
akt(6,"který se odevzdává do schránky","který se odevzdává do schránky (bez otázek na konkrétní lidi, aby se z něj nestal anonymní kanál pro ubližování)")
rep(6,'pozn',"Anonymita se snadno prolomí nechtěně: ručně","Anonymita se snadno prolomí nechtěně, proto: ručně")
akt(10,"co se změnilo a co zůstalo","co se změnilo a co zůstalo (nepovinné, ne každé dítě má fotky z dřívějška)")
akt(41,"Úklid parku v rukavicích (na jehly ani sklo nesahat, zavolat dospělého) a péče o zvířata v okolí (na cizí a divoká zvířata nesahat)","Úklid parku a péče o zvířata v okolí")
akt(46,"(plakát, komiks, street art jen odstranitelnými materiály a se souhlasem vlastníka plochy, jinak jde o sprejerství, performance)","(plakát, komiks, performance, street art jen odstranitelnými materiály a se souhlasem vlastníka plochy – jinak jde o sprejerství)")
akt(1,"Venkovní voda s otužilkyní nebo otužilcem, dobrovolně","Na závěr postupu venkovní voda s otužilkyní nebo otužilcem, dobrovolně")
akt(1,"Pravidla otužování: děti je samy sepíšou a pověsí","Bezpečnostní pravidla otužování: děti je samy sepíšou a pověsí")
for f in files: json.dump(D[f],open(f,'w'),ensure_ascii=False,indent=1)
print('ok')
