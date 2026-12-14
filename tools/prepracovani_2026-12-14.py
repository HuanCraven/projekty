# Prepracovani temat 106, 109, 112, 160, 129 podle zadani Mateje 14. 12. 2026
import json,glob
K=json.load(open('data/kameny.json'))
def V(c): assert c in K,c; return f"{c} {K[c]['n']}"
def addv(t,*codes):
    have={x.split()[0] for x in t['vedouci']+t['vedlejsi']}
    for c in codes:
        if c not in have: t['vedlejsi'].append(V(c))
def addi(t,*items):
    us={x['u'] for x in t.get('inspirace',[])}
    t['inspirace']=t.get('inspirace',[])+[x for x in items if x['u'] not in us]

def t106(t):
    t['anotace']="Budeme zkoumat své emoce: jak je poznáme v těle, jak se jmenují a co s nimi dělat. Uděláme i vlastní výzkum: sestavíme anonymní dotazník, sesbíráme data, nakreslíme grafy a porovnáme je s velkým výzkumem českých školáků. Na konci vyrobíme pro celou třídu „zásobník“ nápadů, co dělat, když je emoce moc silná."
    t['aktivity']+= [
      "Vlastní výzkum: děti vyberou otázku (např. Kdy se ve škole cítíme nejlépe? Co nám pomáhá, když jsme naštvaní?) a sestaví krátký anonymní dotazník (bez jmen, každá odpověď nepovinná)",
      "Emoční teploměr: během projektu třikrát denně anonymně nalepit lísteček na škálu 1–5; z dat vznikne graf průběhu dne a hledáme, kdy je ve třídě nejvíc napětí a proč",
      "Zpracování dat: tabulka četností a sloupcový graf (v 1. trojročí obrázkový graf), ve 3. trojročí i průměr a medián; co data říkají a co z nich vyvodit nejde (malý vzorek, souvislost není příčina)",
      "Srovnání s velkým výzkumem: co o pocitech českých školáků zjistila studie HBSC (např. kolik dětí se těší do školy) a v čem se naše data liší (pro 2. a 3. trojročí)",
      "Výsledky pro školu: plakát s grafy a jedním návrhem, co by pomohlo, předaný vedení nebo školnímu parlamentu"]
    t['dif1']="Pojmenovat základní emoce, poznat je u sebe i na obrázku, jednoduché strategie (dech, pohyb, říct to dospělému); obrázkový graf z lístečků."
    t['dif2']="Jemnější rozlišení emocí, deník a hledání spouštěčů, strategie podle situace; anonymní dotazník, tabulka a sloupcový graf."
    t['dif3']="Jak emoce ovlivňují rozhodování, souvislost s myšlenkami, pomoc kamarádovi, když je mu zle; vlastní výzkum s průměrem a mediánem a srovnání se studií HBSC."
    t['pozn']="Výzkum je anonymní: žádná jména, nic, podle čeho by šlo poznat konkrétní dítě, žádné otázky na rodinu nebo zdraví. Data zůstávají ve třídě; ven jde jen souhrn v grafu."
    t['pokrok'].append("2. a 3. tr.: Z vlastních dat sestaví graf a popíše, co z něj plyne a co z něj vyvodit nejde.")
    addv(t,"8.2.1.5","1.1.2.7")
    addi(t,{"t":"ČSÚ: Minisčítání, statistika pro děti 9–15 let s metodickými listy","u":"https://csu.gov.cz/miniscitani/"},
           {"t":"ČSÚ: vzorové lekce statistiky pro učitele","u":"https://csu.gov.cz/vzorove_lekce_pro_ucitele"},
           {"t":"Zdravá generace: česká část studie HBSC o životě školáků 11–15 let","u":"https://zdravagenerace.cz/"})
    return ["RVP – Matematika: získávání dat, graf a jeho čtení [MAT-MAT-004-ZV5-009]",
            "RVP – Informatika: data kolem nás a odpovědi na základě dat [INF-INF-001-ZV5-001]"]

def t109(t):
    t['anotace']="Jak vymyslet hodně nápadů, vybrat ten nejlepší a dotáhnout ho do konce? Budeme střídat chvíle, kdy vymýšlíme co nejvíc, s chvílemi, kdy vybíráme a vylepšujeme. Jeden nápad pak systematicky naplánujeme, budeme průběžně kontrolovat, jak postupujeme, prototyp otestujeme s tím, kdo ho bude používat, a na konci výsledek zhodnotíme podle kritérií, která si stanovíme předem."
    t['otazka']="Jak vymyslet hodně nápadů a dotáhnout ten nejlepší do konce?"
    A=t['aktivity']
    A[:]=[a for a in A if not a.startswith("Veletrh nápadů")]
    A+= [
      "Plán projektu: rozložit nápad na úkoly, odhadnout, jak dlouho který potrvá, rozdělit role a nakreslit časovou osu na čtyři dny (ve 3. trojročí jednoduchý Ganttův diagram)",
      "Kritéria úspěchu předem: skupina si sama sestaví krátkou hodnoticí tabulku – podle čeho poznáme, že je výsledek hotový a dobrý",
      "Denní kontrola postupu: ráno tabule Udělat – Dělám – Hotovo, odpoledne krátké ohlédnutí (co se povedlo, co brzdí, co v plánu změníme)",
      "Test prototypu s uživatelem: ten, pro koho je nápad určený, ho vyzkouší; skupina zapíše, co funguje a co ne, a prototyp upraví",
      "Veletrh nápadů a hodnocení výstupu: prezentace prototypů, zpětná vazba od spolužáků, hodnocení podle vlastních kritérií a porovnání plánu se skutečností (co trvalo déle a proč)"]
    t['dif1']="Hra s materiálem a příběhem, hodně nápadů bez hodnocení, jednoduchý prototyp z krabic; obrázkový plán „co uděláme nejdřív, potom a nakonec“."
    t['dif2']="Střídání tvoření a výběru, kritéria, zpětná vazba; plán s úkoly a rolemi, tabule Udělat – Dělám – Hotovo."
    t['dif3']="Metody práce s nápady, testování prototypu s uživatelem, Ganttův diagram, průběžné úpravy plánu, hodnocení podle kritérií a reflexe vlastního tvůrčího procesu."
    t['reflexe']="Plán × skutečnost: na konci skupina položí původní plán vedle toho, co se opravdu stalo, a každý napíše, co by příště naplánoval jinak."
    t['pokrok']+= ["2. tr.: S pomocí rozloží úkol na kroky, rozvrhne je v čase a na konci porovná plán se skutečností.",
                   "3. tr.: Stanoví kritéria úspěchu předem, průběžně kontroluje postup a podle kritérií zhodnotí výstup."]
    addv(t,"7.3.2.2","7.3.2.3","7.3.2.4")
    addi(t,{"t":"Australian Curriculum: Project management F–6 (výuka řízení projektů na 1. stupni, anglicky)","u":"https://v8.australiancurriculum.edu.au/media/6832/project-management-f-6.pdf"},
           {"t":"PBLWorks: sledování postupu projektu se žáky (burndown chart, anglicky)","u":"https://www.pblworks.org/blog/spark-project-management-skills-burndown-chart"})
    return []

def t112(t):
    t['anotace']="Odkud se vzal svět? Co je po smrti? Proč existuje zlo? Poznáme, jak na velké otázky odpovídají mýty a náboženství různých kultur. Podíváme se i do minulosti: jak lidé dřív slavili Vánoce, masopust nebo Velikonoce, proč to tak dělali a co se do dneška změnilo. Navštívíme místa, kde lidé věří, a budeme hledat vlastní odpovědi. Nikdo nikoho nepřesvědčuje, jde o to porozumět."
    t['aktivity']+= [
      "Jak se slavilo dřív: Vánoce, masopust, Velikonoce nebo posvícení v době našich prababiček (Národopisné muzeum, cyklus programů Poznej své kořeny)",
      "Rozhovor se starším člověkem (prarodič, soused, host): jak slavil svátky v dětství a co se změnilo; zápis a porovnání s dneškem, ve 2. trojročí aspoň se dvěma zdroji",
      "Časová osa jednoho svátku: odkud pochází (starší lidové zvyky, křesťanský význam, dnešní podoba) a proč se mění; prameny: obrázky, kalendáře, pranostiky, staré fotografie",
      "Svátky v různých dobách: jak se slavilo za první republiky a za komunismu (např. Děda Mráz, 1. máj) a proč režimy svátky měnily (pro 3. trojročí)"]
    t['dif1']="Příběhy, svátky a symboly, jak se slavilo za prababiček, vyprávění a výtvarné zpracování."
    t['dif2']="Srovnání mýtů a náboženství, návštěvy, rozhovory; jak se svátky slavily dřív a dnes podle dvou zdrojů."
    t['dif3']="Víra a věda, filozofické otázky, respekt k odlišnému přesvědčení; proměny svátků v dějinách a jak je využívaly různé režimy."
    t['pozn']="Nabídku programů v místech různých náboženství je potřeba ověřit. Rozhovor nemusí být s prarodičem: ne každé dítě ho má nebo s ním může mluvit, stačí kterýkoli starší člověk nebo host."
    t['pokrok'].append("2. tr.: Z rozhovoru a dalšího zdroje porovná, jak se svátek slavil dřív a dnes, a vysvětlí, proč se změnil.")
    addv(t,"3.3.1.2")
    addi(t,{"t":"Národní muzeum: nabídka pro školy, 2. pololetí 2025/26 (Národopisné muzeum, cyklus Poznej své kořeny; ověřit aktuální nabídku)","u":"https://www.nm.cz/file/d38aa9748a0a446264e9f15cb59328b9/54362/se_skolou_2_pololeti_25_26_4_FINAL.pdf"})
    return ["RVP – Člověk a jeho svět: bádání v lokální historii nejméně ve dvou zdrojích [CJS-CJS-003-ZV5-012]",
            "RVP – Člověk a jeho svět: jak lidé žili dříve a jak žijí dnes [CJS-CJS-003-ZV5-013]"]

def t160(t):
    t['anotace']="Naučíme se hrát šachy a přitom plánovat dopředu, soustředit se a zvládnout prohru. Zjistíme, co se děje v mozku, když se soustředíme, proč někdy přemýšlíme rychle a jindy pomalu a jak vydržet i u úkolu, který zrovna nebaví. Na konci sami uspořádáme turnaj nebo naučíme hrát mladší."
    t['otazka']="Jak se soustředit, přemýšlet dopředu a zvládnout prohru?"
    t['aktivity']+= [
      "Co se děje v mozku, když se soustředím: přední část mozku (prefrontální kůra) jako „ředitel“, který rozhoduje, čemu věnovat pozornost; u dětí ještě roste, proto je soustředění dřina a dá se trénovat",
      "Rychlé a pomalé myšlení: „tah z hlavy“ a „tah s přemýšlením“ (podle Systému 1 a 2 Daniela Kahnemana); bleskovka proti partii, kde si před každým tahem položím kontrolní otázku, a porovnání chyb",
      "Pokus s barevnými slovy (Stroopův jev): proč je těžké říct barvu, když čtu slovo; měříme čas a porovnáme děti, které už čtou, s těmi, které teprve začínají",
      "Flow: kdy jsem byl tak zabraný, že jsem zapomněl na čas; zjistíme, že to přichází, když je úkol tak akorát těžký (ne moc lehký, ne moc těžký), a hledáme takové úlohy v šachu",
      "Vydržet i u nudného: krátké tréninky vytrvalosti (úloha, která nebaví, s časomírou), strategie, jak u ní zůstat (rozdělit na kousky, říkat si nahlas, co dělám, odměna po dokončení), a rozbor, co pomohlo"]
    t['dif1']="Hra a příběhy figur, krátké úlohy, střídání hry s pohybem, učení se prohrávat; mozek a soustředění na obrázcích a v příbězích, krátké tréninky vytrvalosti."
    t['pozn']="Velký pokus v Anglii nepotvrdil, že šachy zlepšují matematiku. Téma proto opírat o cíle SC3 (plánování, soustředění, zvládání prohry). Mozek, flow a rychlé a pomalé myšlení jsou pro 1. trojročí náročné: vykládat jednoduše, přes zážitek a obrázky, bez odborných pojmů navíc."
    t['reflexe']="Na konci každého dne: kdy jsem dnes byl soustředěný, kdy jsem táhl „z hlavy“ a co mi pomohlo vydržet."
    t['pokrok']+= ["Vlastními slovy řekne, kdy přemýšlí rychle a kdy pomalu, a před důležitým tahem se zastaví a tah zkontroluje.",
                   "Vydrží u méně zábavné úlohy domluvenou dobu a řekne, co mu pomohlo."]
    addv(t,"3.1.2.1","1.2.2.4")
    addi(t,{"t":"Frontiers for Young Minds: řídicí centrum mozku (prefrontální kůra) pro děti, anglicky","u":"https://kids.frontiersin.org/articles/10.3389/frym.2023.773036"},
           {"t":"Neuroscience for Kids: Stroopův jev, pokus a kartičky","u":"https://faculty.washington.edu/chudler/words.html"},
           {"t":"Greater Good (UC Berkeley): Can schools help students find flow?","u":"https://greatergood.berkeley.edu/article/item/can_schools_help_students_find_flow"},
           {"t":"Scientific American: úryvek z knihy D. Kahnemana o Systému 1 a 2 (česky vyšlo jako Myšlení rychlé a pomalé)","u":"https://www.scientificamerican.com/article/kahneman-excerpt-thinking-fast-and-slow/"})
    return ["RVP – Člověk a jeho svět: poznatky o fungování lidského těla (mozek a pozornost) [CJS-CJS-005-ZV5-024]"]

def t129(t):
    t['anotace']="Prostor kolem nás patří všem – ale kdo se o něj stará? Zmapujeme okolí školy: co je rozbité, zanedbané nebo by mohlo být lepší. Zjistíme, kdo za co odpovídá, nahlásíme závady úřadu a budeme sledovat, co se stane. Naplánujeme vlastní malou úpravu se souhlasem vlastníka, uděláme ji a zamyslíme se, co z toho vydrží. Možná uspořádáme i opravnu pro sousedy."
    t['otazka']="Komu patří prostor kolem nás a kdo se o něj stará?"
    t['aktivity']=[
      "Procházka a mapa okolí školy: co je rozbité, špinavé nebo zanedbané a co je naopak hezké; fotky míst (bez lidí) a značky do mapy",
      "Čí to je a kdo to opraví: vlastník a správce (městská část, magistrát, technická správa, majitel domu); rozhovor nebo dopis úředníkovi, který se stará o veřejný prostor",
      "Nahlásit závadu: společně podat podnět přes aplikaci nebo e-mail úřadu a sledovat, jestli a kdy se vyřeší (výsledek dopsat i po projektu)",
      "Plán vlastní úpravy: vybrat jedno místo, zjistit, co smíme (souhlas vlastníka), rozpočet, materiál, role a časový plán",
      "Úprava v praxi: úklid, výsadba, vyčištění nebo nátěr se souhlasem vlastníka a pod vedením dospělého (např. v rámci akce Ukliďme Česko)",
      "Repair Café pro sousedy: děti s dospělými opravují věci, které lidé přinesou (nabídka, ne povinnost)",
      "Proč se věci ničí a proč na tom záleží: teorie rozbitých oken a co o ní víme (pokusy ji podporují i zpochybňují); debata, jak udržet, co jsme opravili",
      "Reflexe: co jsme změnili, kdo nám pomohl, co úřad udělal a co ne, a co bychom příště dělali jinak"]
    t['dif2']="Mapa okolí, hlášení závady s pomocí dospělého, úklid nebo výsadba, rozhovor s úředníkem."
    t['dif3']="Plán a rozpočet úpravy, jednání s úřadem a vlastníkem, Repair Café pro veřejnost, kritické čtení teorie rozbitých oken."
    t['pozn']="Nejde o práci pro školu místo údržby ani o kurz řemesla (to je téma Vyrobeno vlastníma rukama z 1. pololetí): děti samy vybírají, co a proč upraví, a hlavním obsahem je, jak funguje péče o veřejný prostor a kdo o něm rozhoduje. Bezpečnost: rukavice, žádná místa u silnice, na injekční stříkačky a nebezpečný odpad nesahat a ohlásit dospělému."
    t['reflexe']="Fotky před a po a krátký zápis „co jsme udělali, co udělal úřad a jak to vydrží“."
    t['pokrok']=["2. tr.: Najde v okolí zanedbané místo a s ostatními ho se souhlasem vlastníka zvelebí.",
                 "3. tr.: Zjistí, kdo za místo odpovídá, podá podnět úřadu a vysvětlí, co se s ním stalo.",
                 "3. tr.: Vysvětlí teorii rozbitých oken i to, proč ji někteří vědci zpochybňují."]
    addv(t,"7.2.2.1","7.3.2.2")
    t['inspirace']=[x for x in t['inspirace'] if 'ashoka' not in x['u']]
    addi(t,{"t":"Změňte.to: podněty a hlášení závad ve veřejném prostoru Prahy","u":"https://zmente.to/"},
           {"t":"ZmapujTo: aplikace pro hlášení problémů v obcích a přírodě","u":"https://www.zmapujto.cz/"},
           {"t":"Kritika pokusů k teorii rozbitých oken (Group Processes & Intergroup Relations, 2014, anglicky)","u":"https://dare.uva.nl/id/9893b3c4-27bf-4b3c-9ece-124342815915"})
    return "REPLACE",["RVP – Člověk a jeho svět: činnost obecního úřadu v dané lokalitě [CJS-CJS-001-ZV5-007]",
            "RVP – Udržitelné prostředí: opatření pro udržitelnost ve škole, obci či okolní krajině (2. trojročí) [PTU-000-000-ZV5-002]",
            "RVP – Výchova k občanství: činnost státní správy a samosprávy při řešení lokálních problémů [CAS-VKO-002-ZV9-009]",
            "RVP – Výchova k občanství: návrh společensky prospěšné akce [CAS-VKO-002-ZV9-012]",
            "RVP – Technika: běžné nářadí a nástroje (2. trojročí) [CSP-TCH-002-ZV5-002]"]

F={106:t106,109:t109,112:t112,160:t160,129:t129}
z=json.load(open('data/znalosti_v3.json'))
kom=json.load(open('/home/claude/rvp/kom.json'))
for f in sorted(glob.glob('data/temata_sc[2367].json')):
    d=json.load(open(f))
    for t in d:
        if t['id'] in F and t.get('pol')==2:
            r=F[t['id']](t)
            if isinstance(r,tuple): mode,lines=r
            else: mode,lines='ADD',r
            for l in lines: assert l.split('[')[-1].rstrip(']') in kom, l
            k=str(t['id'])
            if mode=='REPLACE': z[k]['znalosti']=lines
            else: z[k]['znalosti']+= [l for l in lines if l not in z[k]['znalosti']]
    json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
json.dump(z,open('data/znalosti_v3.json','w'),ensure_ascii=False,indent=1)
print('ok')
