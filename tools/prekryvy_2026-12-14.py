# Řešení překryvů (rozhodnutí Matěje 14. 12. 2026):
#  pomoc 29/38/39 odlišit předmětem + jiné tvrdé znalosti a aktivity;
#  27/46 rozdělit (27 fyzický prostor, 46 rozhodování);
#  7 a 52 dát vlastní obor (7 věda o tvořivosti, 52 ekonomie podnikání).
import json, glob
K=json.load(open('data/kameny.json')); kom=json.load(open('/home/claude/rvp/kom.json'))
files=sorted(glob.glob('data/temata_sc[2367].json')); D={f:json.load(open(f)) for f in files}
T={t['cislo']:t for f in files for t in D[f] if t.get('pol')==2}
Z=json.load(open('data/znalosti_v3.json'))
def kam(c): assert c in K,c; return f"{c} {K[c]['n']}"
def rvp(n, items):
    for c,_ in items: assert c in kom,c
    Z[str(100+n)]['znalosti']=[f"RVP – {kom[c]['obor']}: {txt} [{c}]" for c,txt in items]
def S(c,a,v): T[c]['aktivity']=a+v; T[c]['jadro']=len(a)

# ---- 39: zvířata a příroda (1. trojročí)
t=T[39]
t['nazev']="Kdo se postará o ty, kdo to sami nezvládnou? Zvířata kolem nás"
t['otazka']="Co zvíře potřebuje a jak to poznáme, když nám to neřekne?"
t['anotace']=("Zvíře si samo neřekne, co potřebuje. Zjistíme, co potřebuje pes v útulku, pták v zimě nebo morče ve třídě, a naučíme se to poznat z toho, jak se chová. "
 "Budeme pozorovat ptáky u krmítka a počítat, kdo k nám létá, navštívíme útulek a zeptáme se, jak se tam o zvířata starají. Pak pro zvířata v okolí sami něco uděláme a ověříme, jestli to pomohlo.")
S(39,["Co zvíře potřebuje: pět svobod (jídlo a voda, pohodlí, zdraví, život bez strachu, přirozené chování) na zvířatech, která děti znají",
      "Pozorování u krmítka: postavíme krmítko, určujeme ptáky a hodinu je počítáme jako při Ptačí hodince",
      "Jak zvíře mluví tělem: pozorovací arch chování (pes, kočka, morče) u školního zvířete nebo na videu",
      "Návštěva útulku: podle čeho poznají, že se zvířeti daří, a co potřebují",
      "Opravdová pomoc podle zjištěné potřeby (sbírka pro útulek, budka, krmítko) a ověření, jestli pomohla"],
     ["Péče o školní zvíře a deník","Hmyzí hotel nebo divoký kout na školním pozemku","Vyprávění rodičům o tom, co jsme zjistili a udělali"])
t['pokrok']=["1. tr.: Pojmenuje, co konkrétní zvíře potřebuje, a z jeho chování pozná, jestli se mu daří."]
t['dif1']="Pozorování a kreslení, čárky do tabulky u krmítka, péče o zvíře nebo krmítko s dospělým."
t['vedlejsi']=[kam('8.2.5.2'),kam('6.2.2.1'),kam('6.2.2.2')]
t['pozn']="Pět svobod je klasický rámec pro posuzování pohody zvířat (Farm Animal Welfare Council, 1979); dnes ho doplňuje model Pěti oblastí, který víc počítá i s dobrými zážitky zvířete."
t['inspirace']=[{"t":"Ptačí hodinka (Česká společnost ornitologická): jak počítat ptáky u krmítka","u":"https://ptacihodinka.birdlife.cz"},
 {"t":"Five Freedoms – pět svobod zvířat (Wikipedie, anglicky)","u":"https://en.wikipedia.org/wiki/Five_Freedoms"},
 {"t":"Univerzita v Edinburghu: od pěti svobod k modelu Pěti oblastí (PDF, anglicky)","u":"https://vet.ed.ac.uk/sites/default/files/2024-09/5%20Domains%20Model.pdf"}]
rvp(39,[("CJS-CJS-004-ZV5-016","vliv podmínek prostředí na organismy na základě vlastního pokusu"),
        ("CJS-CJS-004-ZV5-017","porovnání organismů podle znaků"),
        ("CJS-CJS-001-ZV5-003","člověk a příroda se navzájem ovlivňují"),
        ("INF-INF-001-ZV5-001","data, která pomohou se rozhodnout")])

# ---- 29: lidé a sociální služby (2. a 3. trojročí)
t=T[29]; t['urovne']="2,3"
t['anotace']=("Kdo pomáhá lidem, když to sami nezvládnou – po nemoci, ve stáří, bez domova nebo s postižením? Zjistíme, jak funguje sociální práce: jaké služby v Česku existují, kdo je provozuje a jak se k nim člověk dostane. "
 "V registru sociálních služeb najdeme, co je v Praze 6, navštívíme jednu organizaci a zeptáme se, co lidem opravdu pomáhá. Pak s ní uděláme něco, co sama potřebuje, a zjistíme, jestli to pomohlo.")
t['otazka']="Kdo pomáhá lidem, kteří to sami nezvládnou, a jak pomoci tak, aby pomoc opravdu pomohla?"
S(29,["Jak funguje sociální práce: druhy sociálních služeb (poradenství, péče, prevence) a kdo je platí",
      "Registr poskytovatelů sociálních služeb: jaké služby jsou v Praze 6, pro koho a kolik jich je (tabulka nebo mapa)",
      "Návštěva organizace a rozhovor: co pracovníci dělají a co lidem opravdu pomáhá",
      "Pomoc, která pomáhá: proč se nejdřív ptát a co organizace skutečně potřebuje",
      "Akce s organizací podle její potřeby a vyhodnocení"],
     ["Den v životě sociálního pracovníka nebo dobrovolníka (ve 3. trojročí i stínování)","Sbírka nebo výroba podle potřeby organizace","Reflexe: co jsem se naučil o druhých a o sobě"])
t['pokrok']=["2. tr.: Rozliší, jestli druhý potřebuje povzbudit, poradit, nebo prakticky pomoci, a ví, jaká služba by mu pomohla.",
             "3. tr.: Rozliší, kdy pomoc zvládne sám a kdy je lepší zprostředkovat odbornou pomoc, a vysvětlí proč."]
t['dif1']="—"; t['dif2']="Druhy služeb na příkladech, registr s pomocí průvodce, návštěva, akce podle potřeby."
t['dif3']="Sociální služby a jejich financování, práce s daty z registru, rozhovor, stínování."
t['inspirace'].append({"t":"MPSV: Registr poskytovatelů sociálních služeb (vyhledávání podle druhu a místa)","u":"https://www.mpsv.cz/registr-poskytovatelu-sluzeb"})
rvp(29,[("PTS-000-000-ZV9-004","potřeby lidí v obtížných životních situacích a rovné příležitosti"),
        ("PTS-000-000-ZV5-004","jak pomoci lidem v obtížných podmínkách (2. trojročí)"),
        ("CSP-OSV-002-ZV9-009","prosociální chování"),
        ("INF-INF-001-ZV9-001","získání informací z dat")])

# ---- 38: jak vznikají změny
t=T[38]
t['anotace']=("Jak se stane, že se něco ve světě opravdu změní k lepšímu? Budeme zkoumat příběhy zlepšovatelů – slavných i z naší čtvrti – jako detektivové: co chtěli změnit, co udělali, kdo jim pomohl a proč se to povedlo, nebo nepovedlo. "
 "Naučíme se nakreslit „cestu ke změně“, kterou používají neziskové organizace. Pak podle ní naplánujeme vlastní malé zlepšení, uděláme ho a změříme, jestli opravdu něco změnilo.")
t['otazka']="Proč se některé snahy o změnu povedou a jiné ne?"
S(38,["Příběhy zlepšovatelů a jejich rozbor: co chtěli změnit, co udělali, kdo pomohl, proč to vyšlo nebo nevyšlo",
      "Rozhovor se zlepšovatelem z okolí: jak začal a co mu pomohlo",
      "Cesta ke změně (teorie změny): od problému přes kroky k výsledku, jak ji kreslí neziskové organizace",
      "Vlastní malé zlepšení podle vzoru Kdo jiný? s měřením před a po",
      "Galerie zlepšovatelů a našich výsledků"],
     ["Mapa spolků a neziskovek v naší čtvrti","Proč dobré nápady někdy nevyjdou","Malé zlepšení doma"])
t['dif3']="Teorie změny, rozbor úspěšných i neúspěšných změn, měření dopadu vlastního projektu."
t['inspirace'].append({"t":"NCVO: Theory of Change – co je teorie změny a jak ji sestavit (anglicky)","u":"https://www.ncvo.org.uk/help-and-guidance/strategy-and-impact/strategy-and-business-planning/theory-of-change/"})
rvp(38,[("CAS-VKO-002-ZV9-012","návrh společensky prospěšné akce a zapojení"),
        ("CAS-DEJ-002-ZV9-018","jak historické poznání pomáhá v současném životě"),
        ("INF-INF-001-ZV9-001","získání informací z dat (měření dopadu)"),
        ("INF-INF-001-ZV5-001","data, která pomohou se rozhodnout (2. trojročí)")])

# ---- 27 × 46: rozdělit obsah
t27,t46=T[27],T[46]
S(27,["Procházka a mapa okolí školy: co je zanedbané a co hezké",
      "Čí to je a kdo to opraví: vlastník, správce, úředník",
      "Měříme veřejný prostor: počítání lidí čárkovací metodou Jana Gehla (kolik jde, sedí, stojí, kolik místa zabírají auta; kolemjdoucí nefotíme)",
      "Nahlásit závadu úřadu pod jménem třídy a průvodce a sledovat, co se stane (podněty bývají veřejné – bez jmen dětí, lidí a SPZ na fotkách)",
      "Vlastní úprava místa se souhlasem vlastníka: plán a provedení"],
     ["Město pro lidi: ukázky z filmu The Human Scale o Janu Gehlovi",
      "Vizuální smog: reklamy a cedule podle pravidel Kultivované Prahy",
      "Ombudsman pro veřejný prostor: jeho zřízení pražští zastupitelé schválili v únoru 2026",
      "Proč se věci ničí: teorie rozbitých oken a co o ní víme","Repair Café pro sousedy","Reflexe: co jsme změnili a co úřad udělal"])
moved=[i for i in t46['inspirace'] if any(x in i['t'] for x in ('Human Scale','kultivovanou','ombudsman'))]
t46['inspirace']=[i for i in t46['inspirace'] if i not in moved]; t27['inspirace']+=moved
t27['vedlejsi']=[v for v in t27['vedlejsi'] if not v.startswith('7.2.2.1')]+[kam('8.2.1.5')]
S(46,["Kdo o čem v Praze rozhoduje: škola, městská část, magistrát, stát",
      "Návštěva radnice nebo zasedání zastupitelstva",
      "Simulace zastupitelstva: děti projednají a odhlasují vymyšlený návrh podle jednacího řádu",
      "Participativní rozpočet Prahy 6: návrhy v okolí školy",
      "Vlastní návrh nebo petice a jeho prezentace"],
     ["Jak se píše petice a co s ní úřad musí udělat (zákon o právu petičním)",
      "Kluci z Prahy: rozbor jednoho videa – kdo za problém odpovídá a kdo rozhodl o nápravě (videa vybrat předem, bývají v nich vulgarismy)",
      "Vyhodnocení: co jsme se naučili o rozhodování ve městě"])
t46['pozn']="Hlasovat v participativním rozpočtu mohou lidé od 15 let; děti návrh připraví a představí. Péče o veřejný prostor, hlášení závad a měření ulice jsou v tématu Komu patří ulice? (27); tady jde o to, kdo rozhoduje a jak rozhodnutí ovlivnit."
rvp(27,[("CJS-CJS-001-ZV5-003","člověk, společnost a příroda se navzájem ovlivňují"),
        ("CJS-CJS-001-ZV5-007","činnost obecního úřadu v dané lokalitě"),
        ("CAS-DEJ-002-ZV9-015","funkce a význam historických objektů ve veřejném prostoru"),
        ("GEO-GEO-004-ZV9-018","principy udržitelnosti při jednání v prostoru"),
        ("INF-INF-003-ZV9-010","tabulka evidence dat (měření ulice)"),
        ("CSP-TCH-002-ZV5-002","běžné nářadí a nástroje (2. trojročí)")])
rvp(46,[("CAS-VKO-002-ZV9-009","státní správa a samospráva a řešení lokálních problémů"),
        ("CAS-VKO-002-ZV9-006","volby a zapojení občanů do rozhodování"),
        ("CAS-VKO-002-ZV9-007","práce s právními texty (zákon o právu petičním, jednací řád)"),
        ("CJS-CJS-001-ZV5-005","princip hlasování (2. trojročí)"),
        ("PTS-000-000-ZV9-006","akce podporující demokratickou kulturu v komunitě"),
        ("MAT-MAT-005-ZV9-016","procenta a poměr v rozpočtu obce")])

# ---- 7: věda o tvořivosti (SC3)
t=T[7]
t['anotace']=("Dá se tvořivost změřit a natrénovat? Vyzkoušíme si úlohy, kterými psychologové tvořivost měří – třeba kolik použití vymyslíš pro obyčejnou cihlu – a spočítáme, jak jsme na tom na začátku a na konci projektu. "
 "Zjistíme, jestli víc nápadů vymyslí skupina, nebo stejný počet lidí, kteří přemýšlejí každý sám, a proč. Vyzkoušíme techniky, které pomáhají přijít na nečekané nápady, a jeden nápad dotáhneme až do prototypu.")
t['otazka']="Dá se tvořivost změřit a natrénovat?"
S(7,["Měříme tvořivost: úloha „k čemu všemu je cihla“ (Guilford) na začátku a na konci projektu; počítáme množství, pestrost a originalitu nápadů",
     "Skupina, nebo jednotlivci? Pokus: kolik nápadů vymyslí skupina a kolik stejný počet dětí, které přemýšlejí každé samo (podle Diehla a Stroebeho, 1987)",
     "Techniky pro nečekané nápady: náhodné slovo, změna pohledu, spojování nesouvisejícího",
     "Od nápadu k prototypu: jeden nápad rozpracujeme a vyzkoušíme s tím, pro koho je",
     "Výstava nápadů: co nám pomáhá a co brání tvořit"],
    ["Rozcvičky tvořivosti: kresba z jedné čáry, příběh ze tří náhodných slov",
     "Pomáhá pauza? Vyzkoušíme, jestli po přestávce nebo procházce vymyslíme víc",
     "Surrealisté a nečekaná spojení: výstava a vlastní koláž"])
t['pokrok']=["1. tr.: Vymyslí k věci víc použití a řekne nahlas i neobvyklý nápad.",
             "2. tr.: Vymýšlí bez hodnocení, nápady pak třídí a z vlastního měření řekne, jestli se zlepšil.",
             "3. tr.: Použije techniku pro nečekané nápady, vysvětlí výsledek pokusu skupina × jednotlivci a pojmenuje, co jeho tvořivost blokuje."]
t['dif1']="Hra s materiálem a příběhem, hodně nápadů bez hodnocení, kreslené nápady a jednoduchý prototyp z krabic."
t['dif2']="Úloha s cihlou na začátku a na konci, techniky pro nápady, třídění nápadů a prototyp."
t['dif3']="Pokus skupina × jednotlivci a jeho vyhodnocení, měření originality, reflexe vlastního tvůrčího procesu."
t['pozn']="V pokusu Diehla a Stroebeho (1987) vymyslely skupiny méně nápadů než stejný počet jednotlivců, jejichž nápady se sečetly; hlavní příčinou bylo, že ve skupině může mluvit jen jeden a ostatní čekají. Plánování a řízení projektu patří do témat SC7."
t['vedlejsi']=[kam('3.1.2.6'),kam('7.3.2.1')]
t['inspirace']=[i for i in t['inspirace'] if 'Proti proudu' in i['t']]+[
 {"t":"Guilford's Alternate Uses – úloha na měření divergentního myšlení (Wikipedie, anglicky)","u":"https://en.wikipedia.org/wiki/Guilford%27s_Alternate_Uses"},
 {"t":"Diehl a Stroebe (1987): Productivity loss in brainstorming groups (PDF, anglicky)","u":"https://www.uni-muenster.de/imperia/md/content/psyifp/aeechterhoff/wintersemester2011-12/seminarthemenfelderdersozialpsychologie/08_diehl_stoebe_productivityloss-brainstorming_jpsp1987.pdf"}]
rvp(7,[("UAK-VFV-001-ZV9-002","tvůrčí záměr a jeho realizace"),
       ("UAK-VFV-001-ZV5-004","experimentování s výtvarnými prostředky (2. trojročí)"),
       ("INF-INF-001-ZV9-001","získání informací z dat (vlastní měření)"),
       ("CSP-OSV-002-ZV9-007","sociální interakce ve skupině")])

# ---- 52: ekonomie podnikání
t=T[52]
t['anotace']=("Jak vzniká firma a jak poznat, jestli by si od tebe někdo něco opravdu koupil? Naučíme se ptát zákazníků tak, aby nám z ohleduplnosti nelhali, "
 "a spočítáme, kolik by výrobek stál, za kolik ho prodat a kolik kusů musíme prodat, aby se to vyplatilo. Nápad vyzkoušíme nanečisto na prvních zákaznících a setkáme se s podnikateli, kteří nám řeknou, co podnikání dává a co bere.")
t['otazka']="Jak poznat, jestli by si od nás někdo něco opravdu koupil?"
S(52,["Rozhovory se zákazníky podle knihy The Mom Test: ptát se na jejich život a minulost, ne na názor na náš nápad",
      "Kolik to stojí: náklady, cena, marže a bod zvratu v tabulce",
      "Nápad a první verze (prototyp) jako test, ne jako cíl",
      "Test na prvních zákaznících: předobjednávky nebo školní měna a co z nich plyne",
      "Setkání s podnikateli"],
     ["Prezentace nápadu porotě (pitch)","Když se nedaří: firmy, které musely nápad změnit","Jak se zakládá firma a co podnikatel platí"])
t['pokrok']=["3. tr.: Vede rozhovor se zákazníkem bez návodných otázek, spočítá bod zvratu a podle zjištění nápad upraví, nebo opustí."]
t['dif3']="Rozhovory se zákazníky, kalkulace a bod zvratu, test zájmu, rozhovor s podnikatelem."
t['inspirace'].append({"t":"Rob Fitzpatrick: The Mom Test – jak se ptát zákazníků (anotace knihy, anglicky)","u":"https://www.goodreads.com/book/show/52283963"})
rvp(52,[("CAS-VKO-003-ZV9-015","tvorba ceny, nabídka a poptávka"),
        ("CAS-VKO-003-ZV9-013","základní ekonomické pojmy"),
        ("MAT-MAT-005-ZV9-017","modelování nákladů a zisku výrazy"),
        ("MAT-MAT-005-ZV9-018","rovnice (bod zvratu)"),
        ("CSP-OSV-003-ZV9-011","význam práce pro sebe a společnost")])

for f in files: json.dump(D[f],open(f,'w'),ensure_ascii=False,indent=1)
json.dump(Z,open('data/znalosti_v3.json','w'),ensure_ascii=False,indent=1)
print('ok')
# Dodatek (spuštěn zvlášť): tvrdé znalosti bez sdílených kódů mezi 7, 27, 29, 38, 39, 42
