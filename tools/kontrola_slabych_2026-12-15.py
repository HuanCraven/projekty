# Opravy po nezávislé kontrole slabých témat (15. 12. 2026). Idempotentní kromě nahrazení textů (hlídá assert).
import json, glob
files=sorted(glob.glob('data/temata_sc[2367].json')); D={f:json.load(open(f)) for f in files}
T={t['cislo']:t for f in files for t in D[f] if t.get('pol')==2}
def R(c,k,stare,nove):
    v=T[c][k]
    if isinstance(v,list):
        i=[j for j,x in enumerate(v) if stare in x]; assert i,(c,k,stare); v[i[0]]=v[i[0]].replace(stare,nove)
    else: assert stare in v,(c,k,stare); T[c][k]=v.replace(stare,nove)
# 1 (jen 1. trojročí): křivka bez srovnání s výzkumem
R(1,'aktivity',"(smajlíky 1–5), nakreslím křivku a porovnám ji s výzkumem","(smajlíky 1–5) a průvodce z nich na konci ukáže křivku")
# 8
R(8,'anotace',"kresbou, fotografií, koláží i textem","kresbou, koláží i textem")
R(8,'anotace',"Zjistíme také, jak se obraz o sobě tvoří","Starší zjistí také, jak se obraz o sobě tvoří")
R(8,'aktivity',"změříme se navzájem a ověříme","změříme se u zrcadla (nebo ve dvojici, kdo chce) a ověříme")
R(8,'aktivity',"Výstava autoportrétů s textem autora","Výstava autoportrétů s textem autora (co vystaví, si vybere dítě)")
# 9
R(9,'aktivity',"Hodnotová aukce a rozhovor, proč jsem dražil právě tohle","Hodnotová aukce za sebe nebo za vymyšlenou postavu; rozhovor o tom, proč jsem dražil právě tohle, je dobrovolný")
R(9,'aktivity',"Hodnotový dotazník podle Schwartze (zkrácená škála z Evropského sociálního výzkumu): vyplníme anonymně,","Hodnotový dotazník podle Schwartze (zkrácená škála z Evropského sociálního výzkumu; psaná pro dospělé, ve 2. trojročí zjednodušit znění): vyplníme anonymně online, aby nešlo poznat rukopis,")
# 11
R(11,'anotace',": jako tajný kamarád, dárkem z toho, co umíme, nebo malým pokusem",": dopisem, dárkem z toho, co umíme, nebo malým pokusem")
R(11,'pozn',"zopakování z roku 2022 ale původní výsledek spíš nepotvrdilo (jen jednoduchá otázka hned po utracení šla stejným směrem). U batolat (20 dětí) i u dospělých se účinek potvrzuje, ale bývá menší (Aknin a kol. 2020).",
  "malé zopakování z roku 2022 původní měření nepotvrdilo, stejným směrem šla jen jednoduchá otázka hned po utracení. Větší registrovaná replikace u dospělých (Aknin a kol. 2020) vyšla převážně ve prospěch, s menším účinkem. Pokus s batolaty (20 dětí): Aknin, Hamlin a Dunn 2012.")
# 19
R(19,'aktivity',"Rozumím tomu? Ohodnotím","Rozumím tomu? (2. a 3. trojročí) Ohodnotím")
R(19,'pokrok',"Na tiché poště nebo na příkladu řemesla vysvětlí","Na tiché poště vysvětlí")
T[19]['inspirace']=[i for i in T[19]['inspirace'] if 'goout' not in i['u']]
# 32
R(32,'anotace',"a starší porovnají své volby","a starší mohou porovnat své volby")
T[32]['pozn']+=" Scénáře srovnávají i lidi podle postavení a postavy (bezdomovec, zločinec, sportovec) – průvodce je projde předem."
# 33
R(33,'aktivity',"Náprava v praxi: malá skutečná náprava, kterou si každý vybere sám","Náprava v praxi: malá skutečná náprava nebo dobrý skutek, který si každý vybere sám")
# 44
for i in T[44]['inspirace']:
    if 'reinasofia' in i['u']: i['t']="Museo Reina Sofía: turné Guerniky po USA v roce 1939 na pomoc španělským uprchlíkům (anglicky)"
# 45
R(45,'anotace',"třeba optický klam, loďku z alobalu nebo Stroopův pokus","třeba optický klam, loďku z alobalu nebo pro čtoucí publikum Stroopův pokus")
R(45,'aktivity',"Krátký kvíz před a po","Krátký kvíz před a po (pro nečtoucí obrázkový)")
R(45,'pozn',"pět až šest měsíců","zhruba šest měsíců")
R(45,'pokrok',"a nechá publiku prostor pro vlastní úsudek","a podle kvízu před a po vyhodnotí, co se publikum naučilo")
seen=set(); T[45]['inspirace']=[i for i in T[45]['inspirace'] if not (i['u'] in seen or seen.add(i['u']))]
for f in files: json.dump(D[f],open(f,'w'),ensure_ascii=False,indent=1)
print('ok')
