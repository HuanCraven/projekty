# Přejmenování 29 a 39 (rozhodnutí Matěje 14. 12. 2026)
import json
f='data/temata_sc6.json'; d=json.load(open(f))
for t in d:
    if t.get('pol')==2 and t['cislo']==39: t['nazev']="Co zvíře potřebuje? Pomáháme zvířatům kolem nás"
    if t.get('pol')==2 and t['cislo']==29: t['nazev']="Sociální služby: kdo pomáhá, když to člověk sám nezvládne"
json.dump(d,open(f,'w'),ensure_ascii=False,indent=1); print('ok')
