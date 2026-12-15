# Opravy po 3. obsahovém auditu (pravidlo 17), 15. 12. 2026 – minimální zásahy.
import json, glob
files=sorted(glob.glob('data/temata_sc[2367].json')); D={f:json.load(open(f)) for f in files}
T={t['cislo']:t for f in files for t in D[f] if t.get('pol')==2}
def R(c,k,stare,nove):
    v=T[c][k]
    if isinstance(v,list):
        i=[j for j,x in enumerate(v) if stare in x]; assert i,(c,k,stare); v[i[0]]=v[i[0]].replace(stare,nove)
    else: assert stare in v,(c,k,stare); T[c][k]=v.replace(stare,nove)
R(37,'aktivity',"volební právo žen v Československu od roku 1920","volební právo žen v Československu: poprvé v obecních volbách 1919, do parlamentu 1920")
R(10,'pokrok',"Řekne, jak by sám odpověděl na jednu velkou otázku, a vyslechne jinou odpověď.","Řekne jednu možnou odpověď na velkou otázku (svou, nebo z příběhu) a vyslechne jinou.")
R(31,'aktivity',"Divadlo fórum o šikaně na vymyšlených situacích","Divadlo fórum o šikaně na vymyšlených situacích (fyzické, slovní i skryté ubližování)")
R(31,'pokrok',"Vysvětlí efekt přihlížejícího a konformitu, porovná je","Vysvětlí efekt přihlížejícího, porovná ho")
R(35,'aktivity',"(Příběhy našich sousedů)","(Příběhy našich sousedů; ve 2. trojročí rozhovor mimo program)")
R(9,'pozn',"(v EU 16 let)","(v ČR 15 let)")
R(28,'pokrok',"Řekne, proč třídí odpad nebo šetří vodu, a nedělá to jen proto, že se to má.","Řekne, proč třídí odpad nebo šetří vodu.")
R(1,'pokrok'," a řekne, co mu pomáhalo, když se mu nechtělo","")
nazvy={"J. Sci. Educ. Technol. (Springer)":"Understanding Scale: Powers of Ten (J. Sci. Educ. Technol., anglicky)",
 "Popis projektu":"Příběhy našich sousedů (Post Bellum): popis projektu",
 "praha1.cz":"Praha 1: Školy si v Pébéčku rozdělí milion korun",
 "Press Herald":"Press Herald: článek o postrkování (anglicky)",
 "APA":"APA Monitor (2014): psychologové a postrkování (anglicky)",
 "úvod knihy":"Thaler a Sunstein: Nudge, úvodní kapitola (anglicky, PDF)"}
for t in T.values():
    for i in t['inspirace']:
        if i['t'] in nazvy: i['t']=nazvy[i['t']]
for f in files: json.dump(D[f],open(f,'w'),ensure_ascii=False,indent=1)
print('ok')
