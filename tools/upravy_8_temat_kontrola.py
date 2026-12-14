# Opravy po nezavisle kontrole uprav 8 temat (14. 12. 2026)
import json,glob
K=json.load(open('data/kameny.json')); kom=json.load(open('/home/claude/rvp/kom.json'))
z=json.load(open('data/znalosti_v3.json'))
def setp(t,prefix,new):
    for k,a in enumerate(t['aktivity']):
        if a.startswith(prefix): t['aktivity'][k]=new; return
    raise SystemExit(f"{t['id']} nenalezeno {prefix}")
def addv(t,c):
    assert c in K
    if not any(v.startswith(c+' ') for v in t['vedouci']+t['vedlejsi']): t['vedlejsi'].append(f"{c} {K[c]['n']}")
def fix(t):
    i=t['id']; Z=z[str(i)]['znalosti']
    if i==147:
        setp(t,"Učíme v týmech po třech","Učíme v týmech po třech: každý tým připraví jedno stanoviště na 10 minut a publikum (domluvená mladší třída, v 1. trojročí třeba školka) mezi stanovišti rotuje jako na veletrhu; každý člen týmu má vlastní část, kterou vysvětluje. Při šesti týmech stačí 4–5 kol, aby se vešla do bloku")
        setp(t,"Jak poznáme, že se to povedlo","Jak poznáme, že se to povedlo: karta sebehodnocení s větami z pokroku podle trojročí, zpětná vazba od publika smajlíkem nebo razítkem na stanovišti (starší publikum může psát jeden lístek na konci) a průvodce, který podle předem daného rozpisu v každém kole obejde 2–3 týmy")
        t['pozn']=t['pozn'].split(" Jak to zvládnout")[0]+" Jak to zvládnout s 18 dětmi: ne jedna hodina pro všechny, ale 6 týmů po třech a 6 stanovišť, mezi kterými publikum rotuje. Průvodce nestihne vidět celý výstup každého dítěte, ale podle rozpisu uvidí každý tým aspoň dvakrát a karty sebehodnocení a zpětnou vazbu publika má od všech. Publikum je potřeba domluvit předem; rodiče přes den většinou nemohou."
    if i==154:
        t['anotace']="Uspořádáme slavnost na konci školního roku: od nápadu přes plán a rozpočet až po samotnou akci. Projektové dny slouží k přípravě; slavnost je až na konci června a vyhodnocení akce i celého pololetí proběhne až po ní."
        setp(t,"Realizace slavnosti","Realizace slavnosti na konci června (mimo projektové dny) a řešení nečekaných situací")
        t['aktivity']=[a for a in t['aktivity'] if not a.startswith("Vyhodnocení slavnosti a celého pololetí")]
        setp(t,"Vyhodnocení až po akci","Vyhodnocení až po akci: samostatný blok po slavnosti (konec června) – porovnání plánu se skutečností, poučení a ohlédnutí za celým pololetím")
        t['pozn']=t['pozn']+" Pokrok podle vodítek (co se povedlo, poučení) se dá posoudit až po slavnosti."
    if i==138:
        setp(t,"Hra na diktaturu","Hra na diktaturu (20–30 minut, pro 2. a 3. trojročí; v 1. trojročí jen mírná verze „nespravedlivá pravidla“ na 15 minut): průvodce jako vládce zavede nesmyslná pravidla, zakázaná slova a „správné“ plakáty; pak hned rozbor – jaké to bylo, co chybělo (svobodné volby, nezávislé soudy, svobodná média) a proč se lidé přizpůsobili")
        t['anotace']=t['anotace'].replace("Na chvíli si zahrajeme i na zemi bez demokracie a zjistíme, co nám chybělo.","Na chvíli si vyzkoušíme, jaké je žít v zemi bez demokracie, a zjistíme, co nám chybělo.")
        p=t['pozn']; p=p[:p.index(" Hra na diktaturu:")] if " Hra na diktaturu:" in p else p
        t['pozn']=p+" Hra na diktaturu: pevný konec, který se neprodlužuje; vládcem je vždy průvodce, nikdy dítě; žádná vazba na hodnocení, žádné donášení a odměny za ně, nedělit děti podle skutečných znaků (vzhled, původ, oblečení), žádné skutečné totalitní symboly ani pozdravy, hra nevychází za dveře třídy; viditelný vstup do role a výstup z ní (rekvizita), kdo nechce, je pozorovatel bez vysvětlování; předem informovat kolegy a rodiče; pozor na děti s vlastní zkušeností s režimem nebo válkou. Varováním je pokus Třetí vlna (1967) se studenty střední školy, který se podle pozdějšího popisu učitele vymkl kontrole, když ho prodloužil, vázal na známky a nechal studenty donášet."
        Z+= ["RVP – Dějepis: diktatury a autoritativní režimy [CAS-DEJ-001-ZV9-012]",
             "RVP – Člověk a jeho svět: role prezidenta, politiků, soudců a policistů (2. trojročí) [CJS-CJS-001-ZV5-006]"]
    if i==139:
        setp(t,"Demokracie na mapě světa","Demokracie na mapě světa: podle Freedom House zjistíme, které země jsou svobodné, částečně svobodné a nesvobodné, a porovnáme to s daty na Our World in Data; u každého hodnocení uvádíme, kdo ho dělá a z kterého roku. Budeme hledat, co mají společného země se stejným hodnocením – souvislosti, ne příčiny, i s protipříklady (bohaté nesvobodné země, chudší demokracie) – základy politické geografie")
        setp(t,"Jak se žije v zemi bez svobody","Jak se žije v zemi bez svobody: skupiny si vyberou jednu zemi ze seznamu, který průvodce připraví předem (země, na kterých se indexy shodují), a srovnají s Českem, co tam smějí a nesmějí děti a dospělí (škola, internet, víra, cestování, noviny); podle stejného indexu prozkoumají i hodnocení Česka včetně slabin. Nesvobodná země neznamená špatní lidé – hodnotíme režim, ne obyvatele")
        t['anotace']=t['anotace'].replace("Podíváme se i do světa: kde lidé žijí ve svobodě a kde ne, jak se to pozná a jak se tam žije dětem.","Podíváme se i do světa: kde lidé žijí ve svobodě a kde ne, jak se to pozná a jak se tam žije dětem i dospělým.")
        p=t['pozn']; p=p[:p.index("Indexy demokracie")]
        t['pozn']=(p+" Indexy demokracie se liší metodou (Freedom House, V-Dem, Democracy Index Economist Intelligence Unit) a některé země hodnotí rozdílně: je dobré to s dětmi zmínit. Pokud jsou ve třídě děti z některé ze zkoumaných zemí, předem citlivě mluvit s rodiči (ne s dítětem před třídou), nedělat z dítěte mluvčího jeho země a jeho zemi vybírat jen se souhlasem rodiny; plakáty o konkrétních režimech s dětmi nezveřejňovat na webu.").strip()
        addv(t,"6.3.2.2"); addv(t,"2.1.2.2")
        Z.append("RVP – Zeměpis: kriticky využívá mapy a geografická data [GEO-GEO-001-ZV9-001]")
    if i==144:
        t['anotace']=t['anotace'].replace("a vítězný nápad opravdu uskutečníme.","a vítězný nápad opravdu uskutečníme, pokud to vedení a rozpočet dovolí.")
    if i==140:
        t['anotace']=t['anotace'].replace("uděláme rozhovor s někým z nich","uděláme rozhovor s někým, kdo v nich působí").replace("podle metodiky Kdo jiný?","podle vzoru Kdo jiný?")
    if i==143:
        t['anotace']=t['anotace'].replace("připravíme bezpečnost a krizový plán","promyslíme bezpečnost a připravíme krizový plán").replace("překážky budeme řešit sami","překážky se budeme snažit řešit sami").replace("Z výpravy vznikne průvodce místem pro ostatní.","Z výpravy vznikne brožura o místě pro ostatní.")
    for l in Z:
        if '[' in l: assert l.split('[')[-1].rstrip(']') in kom, l
IDS={147,154,138,139,144,140,143}; seen=set()
for f in sorted(glob.glob('data/temata_sc[2367].json')):
    d=json.load(open(f))
    for t in d:
        if t['id'] in IDS and t.get('pol')==2: fix(t); seen.add(t['id'])
    json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
json.dump(z,open('data/znalosti_v3.json','w'),ensure_ascii=False,indent=1)
print('ok',IDS-seen)
