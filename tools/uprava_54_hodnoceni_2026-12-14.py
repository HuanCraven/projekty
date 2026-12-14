# 54 Naše slavnost: hodnocení průběžně během přípravy (konec června už je po uzávěrce vysvědčení)
import json
f='data/temata_sc7.json'; d=json.load(open(f))
t=[x for x in d if x['id']==154][0]
t['anotace']="Uspořádáme slavnost na konci školního roku: od nápadu přes program, plán a rozpočet až po zkoušku nanečisto. Projektové dny slouží k přípravě, samotná slavnost proběhne až na konci roku. Během přípravy si sami hlídáme, jestli se držíme plánu, a když něco nefunguje, plán upravíme."
t['otazka']="Jak připravit velkou akci tak, aby se opravdu povedla?"
A=t['aktivity']
def setp(p,n):
    for k,a in enumerate(A):
        if a.startswith(p): A[k]=n; return
    raise SystemExit(p)
setp("Realizace slavnosti","Realizace slavnosti na konci roku (mimo projektové dny) a řešení nečekaných situací")
setp("Vyhodnocení až po akci","Kontrolní bod na konci každého projektového dne: co jsme splnili podle plánu, co se zpozdilo, co upravíme a kdo za to odpovídá")
A.append("Zkouška nanečisto: v posledním projektovém dni skupiny vyzkouší program a stanoviště na spolužácích, porovnají to s plánem a opraví, co nefunguje")
A.append("Krátké ohlédnutí po slavnosti, pokud zbude čas: co se povedlo a co bychom příště udělali jinak (do hodnocení se už nepočítá)")
t['dif3']="Děti řídí celou akci, rozpočet a tým a samy průběžně kontrolují plán."
t['pokrok']=["2. tr.: Během přípravy otevřeně řekne, co se mu daří a co ještě nefunguje, a s pomocí průvodce navrhne úpravu.",
             "3. tr.: Průběžně porovnává postup s plánem a rozpočtem; když narazí na překážku, upraví plán a zdůvodní změnu."]
p=t['pozn']; p=p[:p.index(" Projektové dny slouží k přípravě")]
t['pozn']=p+" Projektové dny slouží k přípravě, slavnost je až na konci roku, kdy už je uzavřené vysvědčení. Hodnocení proto dělá průvodce průběžně během přípravy (kontrolní body, zkouška nanečisto); jak přesně, je na něm."
json.dump(d,open(f,'w'),ensure_ascii=False,indent=1); print('ok')
