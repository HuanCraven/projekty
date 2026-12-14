# 54: otevřeně uvést, že projekt pokračuje i doma mimo projektové dny (rozhodnutí Matěje)
import json
f='data/temata_sc7.json'; d=json.load(open(f)); t=[x for x in d if x['id']==154][0]
s=" Pozor: projekt nekončí projektovými dny. Do slavnosti je potřeba dotáhnout úkoly z plánu i ve volném čase a doma, a na slavnosti samotné jsou organizátoři celou dobu. Vyber si ho, jen když do toho chceš jít."
if "Pozor: projekt nekončí" not in t['anotace']: t['anotace']+=s
t['pozn']=t['pozn'].replace("Kdo a kdy dokončí úkoly mezi projektovými dny a slavností, určí plán.","Úkoly mezi projektovými dny a slavností děti dotahují i doma podle plánu; anotace to říká otevřeně, aby si projekt vybraly děti, které jsou ochotné do toho jít.")
assert "dotahují i doma" in t['pozn']
json.dump(d,open(f,'w'),ensure_ascii=False,indent=1); print('ok')
