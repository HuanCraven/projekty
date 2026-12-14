# Upravy 47, 54, 38, 39 a anotace 44, 27, 40, 43 podle Mateje (14. 12. 2026)
import json,glob
K=json.load(open('data/kameny.json')); kom=json.load(open('/home/claude/rvp/kom.json'))
z=json.load(open('data/znalosti_v3.json'))
def pozn(t,s): t['pozn']=((t.get('pozn') or '')+' '+s).strip()
def addv(t,c):
    assert c in K
    if not any(v.startswith(c+' ') for v in t['vedouci']+t['vedlejsi']): t['vedlejsi'].append(f"{c} {K[c]['n']}")
def fix(t):
    i=t['id']; Z=z[str(i)]['znalosti']
    if i==147:
        t['aktivity']+= ["Učíme v týmech po třech: každý tým připraví jedno krátké stanoviště (10–15 minut) a mladší nebo rodiče mezi stanovišti rotují jako na veletrhu; každý člen týmu má vlastní část, kterou vysvětluje",
                         "Jak poznáme, že se to povedlo: po každém kole krátká karta sebehodnocení, lístek se zpětnou vazbou od publika („co jsem pochopil“, „co mi nebylo jasné“) a pozorování průvodce, který se střídá u 2–3 týmů"]
        pozn(t,"Jak to zvládnout s 18 dětmi: ne jedna hodina pro všechny, ale 6 týmů po třech a 6 stanovišť, mezi kterými publikum rotuje. Pokrok se sleduje z karet sebehodnocení, lístků od publika a z pozorování průvodce, který se během kol střídá; ne každé dítě průvodce uvidí celé, karty a lístky ale má od všech.")
    if i==154:
        t['aktivity'].append("Vyhodnocení až po akci: samostatný blok po slavnosti (konec června), kdy se teprve dá porovnat plán se skutečností a sepsat poučení")
        pozn(t,"Projektové dny slouží k přípravě, slavnost sama je až na konci roku a vyhodnocení proběhne až po ní: je potřeba s tím počítat v rozvrhu a předem si vyhradit čas na závěrečný blok.")
    if i==138:
        t['aktivity'].append("Hra na diktaturu (jeden blok): průvodce jako vládce zavede nesmyslná pravidla, zakázaná slova a „správné“ plakáty; pak hned rozbor – jak se to žilo, co chybělo (svobodné volby, nezávislé soudy, svobodná média) a proč se lidé přizpůsobili")
        t['anotace']=t['anotace']+" Na chvíli si zahrajeme i na zemi bez demokracie a zjistíme, co nám chybělo."
        t['pokrok'].append("2. tr.: Po hře na diktaturu popíše, co mu v ní chybělo, a přiřadí to k pilířům demokracie (volby, soudy, média).")
        pozn(t,"Hra na diktaturu: krátká a předem ohlášená, s jasným koncem a stop-slovem; vládcem je vždy průvodce, nikdy dítě, nikdo není skutečně potrestán ani ponižován a hned po hře následuje rozbor a vystoupení z role. Varováním, jak snadno se taková hra vymkne, je pokus Třetí vlna (1967).")
        t['inspirace'].append({"t":"Wikipedie: The Third Wave – školní pokus z roku 1967, který se vymkl kontrole (pro průvodce, anglicky)","u":"https://en.wikipedia.org/wiki/The_Third_Wave_(experiment)"})
        Z.append("RVP – Výchova k občanství: přednosti a dopady demokratické a autokratické formy vlády [CAS-VKO-002-ZV9-005]")
    if i==139:
        t['anotace']=t['anotace']+" Podíváme se i do světa: kde lidé žijí ve svobodě a kde ne, jak se to pozná a jak se tam žije dětem."
        t['aktivity']+= ["Demokracie na mapě světa: podle Freedom House a Our World in Data zjistíme, kde jsou svobodné volby a kde ne, a hledáme, co mají země na mapě společného (poloha, bohatství, historie) – základy politické geografie",
                         "Jak se žije v zemi bez svobody: skupiny si vyberou jednu zemi a srovnají s Českem, co tam smějí a nesmějí děti a dospělí (škola, internet, víra, cestování, noviny); výstupem je plakát pro ostatní"]
        t['pokrok'].append("3. tr.: Na mapě ukáže rozdíly ve svobodách mezi zeměmi a na příkladu jedné země vysvětlí, jak se nesvoboda projevuje v životě lidí.")
        pozn(t,"Indexy demokracie se liší metodou (Freedom House, V-Dem, The Economist) a některé země hodnotí rozdílně: je dobré to s dětmi zmínit. Pokud jsou ve třídě děti z některé ze zkoumaných zemí, zjistit předem citlivě, jak to vnímají, a nic nevynucovat.")
        t['inspirace']+= [{"t":"Freedom House: mapa svobody ve světě (anglicky)","u":"https://freedomhouse.org/explore-the-map"},
                          {"t":"Our World in Data: demokracie ve světě v datech a grafech (anglicky)","u":"https://ourworldindata.org/democracy"}]
        Z+= ["RVP – Člověk a jeho svět: specifika vybraných států v různých částech světa (2. trojročí) [CJS-CJS-001-ZV5-004]",
             "RVP – Výchova k občanství: přednosti a dopady demokratické a autokratické formy vlády [CAS-VKO-002-ZV9-005]"]
    if i==144:
        t['anotace']="Co by se ve škole dalo zlepšit? Dotazníkem a procházkou najdeme, co chybí nebo nefunguje, a vymyslíme nápady. S vedením a školníkem zjistíme, kolik by stály a kdo musí souhlasit, nápad vyzkoušíme v malém, uspořádáme kampaň a hlasování a vítězný nápad opravdu uskutečníme. Na konci zhodnotíme, co se povedlo a co bychom dělali jinak."
    if i==127:
        t['anotace']="Proč vidíme, co tam není? Budeme zkoumat optické klamy a další triky, které na nás hraje mozek, a zjistíme, že oči nefungují jako fotoaparát. Vyzkoušíme klamy těla (teplá a studená voda, zkřížené prsty), podíváme se, jak se dají upravit fotky a videa, vyrobíme vlastní klam a uspořádáme výstavu s volbou klamu roku."
    if i==140:
        t['anotace']="Kdo mění svět k lepšímu? Poznáme příběhy zlepšovatelů od známých osobností po lidi z naší čtvrti, zmapujeme spolky a neziskovky v okolí a uděláme rozhovor s někým z nich: jak začal a co mu pomohlo. Pak si podle metodiky Kdo jiný? naplánujeme vlastní malé zlepšení, uděláme ho a ověříme, jestli opravdu pomohlo. Na konci vystavíme galerii zlepšovatelů."
    if i==143:
        t['anotace']="Vydáme se na výpravu, kterou řídíme sami. Naučíme se orientovat s mapou a buzolou, připravíme bezpečnost a krizový plán a rozdělíme si role i rozpočet. Na cestě budeme zkoumat přírodu, historii i lidi, každý den si na poradě řekneme, co šlo a co ne, a překážky budeme řešit sami. Z výpravy vznikne průvodce místem pro ostatní."
    for l in Z:
        if '[' in l: assert l.split('[')[-1].rstrip(']') in kom, l
IDS={147,154,138,139,144,127,140,143}; seen=set()
for f in sorted(glob.glob('data/temata_sc[2367].json')):
    d=json.load(open(f))
    for t in d:
        if t['id'] in IDS and t.get('pol')==2: fix(t); seen.add(t['id'])
    json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
json.dump(z,open('data/znalosti_v3.json','w'),ensure_ascii=False,indent=1)
print('ok',IDS-seen)
