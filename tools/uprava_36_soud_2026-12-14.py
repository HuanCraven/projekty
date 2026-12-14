# 36: simulovaný soud zpět jako další nápad (rozhodnutí Matěje); z poznámky pryč věta „bez simulace soudu“
import json,glob
for f in glob.glob('data/temata_sc[2367].json'):
    d=json.load(open(f)); ch=False
    for t in d:
        if t.get('pol')==2 and t['cislo']==36:
            t['aktivity'].append("Simulovaný soud na vymyšleném případu: soudce, státní zástupce, obhajoba, svědci")
            t['pozn']=t['pozn'].replace("Bez simulace soudu – ta byla v 1. pololetí v tématu Právo pro život.","Simulace soudu byla i v 1. pololetí (Právo pro život) – tady jde o spravedlnost, ne o průběh soudu.").strip()
            print(t['pozn']); ch=True
    if ch: json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
