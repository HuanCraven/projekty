# Opravy po nezavisle kontrole a rozhodnuti Mateje 14. 12. 2026 (nazev 129, Sachy i pro 2. trojroci)
import json,glob
K=json.load(open('data/kameny.json'))
def V(c): assert c in K,c; return f"{c} {K[c]['n']}"
def setp(A,prefix,new):
    for k,a in enumerate(A):
        if a.startswith(prefix): A[k]=new; return
    raise SystemExit('nenalezeno '+prefix)
def fix(t,z):
    i=t['id'];A=t['aktivity'];Z=z[str(i)]['znalosti']
    if i==106:
        setp(A,"Týdenní deník emocí","Deník emocí během projektu: co jsem cítil, kdy, kde a proč. Na konci mapa „co mě rozladí a co mi pomůže“")
        setp(A,"Vlastní výzkum","Vlastní výzkum ve třídě: děti vyberou otázku (např. Kdy se ve škole cítíme nejlépe? Co nám pomáhá, když jsme naštvaní?) a sestaví krátký dotazník se zaškrtávacími odpověďmi, který se odevzdává do schránky (bez jmen, bez otázek na konkrétní spolužáky a průvodce, každá odpověď nepovinná)")
        setp(A,"Emoční teploměr","Emoční teploměr: děti během projektu třikrát denně anonymně nalepí lísteček na škálu 1–5 (tak, aby nebylo vidět, kdo kam lepí); z dat vznikne graf průběhu dne a hledáme, kdy je ve třídě nejvíc napětí a proč")
        setp(A,"Srovnání s velkým výzkumem","Srovnání s velkým výzkumem: co o pocitech českých školáků zjistila studie HBSC (např. kolik dětí se těší do školy) a v čem se naše data liší; HBSC se ptá dětí od 11 let, takže srovnání sedí hlavně pro starší (2. a 3. trojročí)")
        t['dif3']="Jak emoce ovlivňují rozhodování, souvislost s myšlenkami, pomoc kamarádovi, když je mu zle; vlastní výzkum s průměrem a mediánem."
        t['dif2']="Jemnější rozlišení emocí, deník a hledání spouštěčů, strategie podle situace; dotazník, tabulka, sloupcový graf a srovnání se studií HBSC."
        t['pozn']="Výzkum je anonymní: žádná jména, ručně psané odpovědi jen zaškrtávací (rukopis by prozradil autora), elektronický formulář bez přihlášení a bez sběru e-mailů, žádné otázky na rodinu, zdraví ani konkrétní lidi. Data zůstávají ve třídě; ven jde jen souhrn v grafu. Dotazník vyplňuje vlastní třída, sběr v jiných třídách jen po domluvě s jejich průvodci. Když z anonymních odpovědí vyplyne, že je někomu zle, průvodce to obecně otevře v kruhu a připomene, na koho se obrátit."
        Z[:]=[s for s in Z if 'JJK-CJL-001-ZV5-008' not in s]
        Z.append("RVP – Matematika: základní charakteristiky souboru dat, průměr a medián (3. trojročí) [MAT-MAT-004-ZV9-012]")
    if i==109:
        t['anotace']="Jak vymyslet hodně nápadů, vybrat ten nejlepší a dotáhnout ho do konce? Budeme střídat chvíle, kdy vymýšlíme co nejvíc, s chvílemi, kdy vybíráme a vylepšujeme. Jeden nápad pak naplánujeme krok za krokem a průběžně budeme kontrolovat, jak postupujeme. Prototyp vyzkoušíme s tím, pro koho je, a nakonec ho zhodnotíme podle kritérií, která si stanovíme na začátku."
        setp(A,"Plán projektu","Plán projektu: rozložit nápad na úkoly, odhadnout, jak dlouho který potrvá, rozdělit role a nakreslit časovou osu na čtyři dny (v 1. trojročí obrázkový plán „nejdřív – potom – nakonec“)")
        setp(A,"Kritéria úspěchu předem","Kritéria úspěchu stanovená předem: skupina si sama sestaví krátkou hodnoticí tabulku – podle čeho poznáme, že je výsledek hotový a dobrý")
        setp(A,"Denní kontrola postupu","Denní kontrola postupu: ráno práce s tabulí Udělat – Dělám – Hotovo, odpoledne krátké ohlédnutí (co se povedlo, co brzdí, co v plánu změníme); ve 3. trojročí i graf zbývající práce")
        setp(A,"Test prototypu","Test prototypu s uživatelem: ten, pro koho je nápad určený (např. mladší třída ve škole), ho vyzkouší; skupina zapíše, co funguje a co ne, a prototyp upraví")
        t['dif3']="Metody práce s nápady, testování prototypu s uživatelem, graf zbývající práce, průběžné úpravy plánu, hodnocení podle kritérií a reflexe vlastního tvůrčího procesu."
        t['pozn']="Na čtyři dny je program nabitý: návštěva výstavy je volitelná a uživatel pro test prototypu by měl být přímo ve škole."
        t['pokrok'].insert(1,"1. tr.: S pomocí seřadí kroky plánu (nejdřív – potom – nakonec) a na konci řekne, co se podle plánu povedlo.")
        for x in t['inspirace']:
            if 'pblworks' in x['u']: x['t']="PBLWorks: graf zbývající práce (burndown chart) pro žákovské projekty, pro 3. trojročí, anglicky"
        Z.append("RVP – Informatika: posloupnost kroků řešení jednoduchého problému (2. trojročí) [INF-INF-002-ZV5-004]")
    if i==112:
        t['otazka']="Jak lidé odpovídají na velké otázky a jak se to ukazuje na tom, co a jak slaví?"
        setp(A,"Rozhovor se starším","Rozhovor se starším člověkem (prarodič, soused, host): jaké zvyky měl o svátcích v dětství a co se změnilo; zápis (bez nahrávání) a porovnání s dneškem, ve 2. trojročí porovnání aspoň dvou zdrojů")
        setp(A,"Časová osa jednoho svátku","Časová osa jednoho svátku: které zvyky jsou starší a které přibyly později, a jak to víme; prameny: obrázky, kalendáře, pranostiky, staré fotografie")
        setp(A,"Svátky v různých dobách","Svátky v různých dobách: jak se slavilo za první republiky a za komunismu (např. Děda Mráz místo Ježíška, který se v rodinách neujal; 1. máj od dělnické oslavy k povinnému průvodu) a proč režimy svátky měnily (pro 3. trojročí)")
        t['pozn']="Nabídku programů v místech různých náboženství je potřeba ověřit. Výprav je víc, než se do čtyř dnů vejde: vybrat 1–2. Rozhovor nemusí být s prarodičem: ne každé dítě ho má nebo s ním může mluvit, stačí kterýkoli starší člověk nebo host. Ptát se na zvyky, ne na víru rodiny; dítě nemusí o své rodině sdílet nic. Rozhovor se zapisuje, nenahrává a nezveřejňuje, dotazovaný s ním souhlasí."
        t['pokrok']+= ["1. tr.: Popíše jeden zvyk, který se o svátcích dělal dřív, a řekne, jestli se dělá i dnes.",
                       "3. tr.: Na příkladu vysvětlí, jak a proč různé režimy měnily svátky a jak na to reagovali lidé."]
        t['vedlejsi'].append(V("2.1.2.2"))
    if i==160:
        t['urovne']="1,2" if isinstance(t['urovne'],str) else [1,2]
        t['anotace']="Naučíme se hrát šachy a přitom plánovat dopředu, soustředit se a zvládnout prohru. Zjistíme, co se děje v mozku, když se soustředíme, proč někdy přemýšlíme rychle a jindy pomalu a jak vydržet i u úkolu, který zrovna nebaví. Mladší se to naučí přes hru a pokusy, starší půjdou víc do hloubky. Na konci sami uspořádáme turnaj nebo naučíme hrát mladší."
        setp(A,"Co se děje v mozku","Co se děje v mozku, když se soustředím: přední část mozku (prefrontální kůra) jako „ředitel“, který rozhoduje, čemu věnovat pozornost; u dětí ještě roste a s věkem a cvikem se zlepšuje. Ve 2. trojročí: pozornost je omezená, přepínání mezi úkoly stojí čas i chyby (pokus s rušením)")
        setp(A,"Rychlé a pomalé myšlení","Rychlé a pomalé myšlení: „rychlý tah, jak mě napadne“ a „tah s rozmyslem“ (podle Systému 1 a 2 Daniela Kahnemana); rychlá hra proti partii, kde si před každým tahem položím kontrolní otázku, a porovnání chyb. Ve 2. trojročí i chytáky, na které rychlé myšlení naletí, a kdy se mu naopak dá věřit")
        setp(A,"Pokus s barevnými slovy","Pokus s barevnými slovy (Stroopův jev): proč je těžké říct barvu, když čtu slovo; měříme čas a porovnáme třídu se staršími dětmi nebo dospělými. Pro nečtenáře varianta s obrázky (na slunce říct „noc“, na měsíc „den“). Ve 2. trojročí vlastní pokus s tabulkou a grafem časů")
        setp(A,"Flow:","Flow: kdy jsem byl tak zabraný, že jsem zapomněl na čas; přichází, když je úkol tak akorát těžký, má jasný cíl a hned vidím, jak se mi daří – šachy to všechno mají. Hledáme takové úlohy a ve 2. trojročí si každý zapíše, kdy flow zažívá mimo šachy")
        t['dif1']="Hra a příběhy figur, krátké úlohy, střídání hry s pohybem, učení se prohrávat; mozek a soustředění na obrázcích a v příbězích, pokus s obrázky místo slov, krátké tréninky vytrvalosti."
        t['dif2']="Strategie a rozbor partií, plán na několik tahů; jak funguje pozornost a proč nejde dělat dvě věci naráz, Systém 1 a 2 na chytácích i v partiích, vlastní pokus se Stroopovým jevem s tabulkou a grafem, flow ve vlastním životě, plán, jak trénovat soustředění."
        t['pozn']="Velký pokus v Anglii nepotvrdil, že šachy zlepšují matematiku. Téma proto opírat o cíle SC3 (plánování, soustředění, zvládání prohry). V 1. trojročí vykládat mozek, flow a rychlé a pomalé myšlení jednoduše, přes zážitek a obrázky; 2. trojročí jde do hloubky, takže skupiny se budou výrazně lišit (případně je vést odděleně). Aktivit je víc, než se do čtyř dnů vejde: vybírat."
        t['reflexe']="Na konci každého dne: kdy jsem dnes byl soustředěný, kdy jsem táhl rychle bez rozmyslu a co mi pomohlo vydržet."
        t['pokrok']=["1. tr.: "+p for p in t['pokrok']]+[
            "2. tr.: Vysvětlí rozdíl mezi rychlým a pomalým myšlením na příkladu z partie i ze života a řekne, kdy se rychlému myšlení dá věřit.",
            "2. tr.: Z vlastního pokusu popíše, co ruší jeho pozornost, a navrhne a vyzkouší jednu strategii, jak se soustředit déle."]
        Z[:]=[s.replace("[MAT-","(2. trojročí) [MAT-").replace("[INF-","(2. trojročí) [INF-").replace("[CZB-","(2. trojročí) [CZB-").replace("(mozek a pozornost) [CJS","(mozek a pozornost, 2. trojročí) [CJS") if "trojročí" not in s else s for s in Z]
        Z.append("RVP – Matematika: získávání dat, graf a jeho čtení (pokus se Stroopovým jevem, 2. trojročí) [MAT-MAT-004-ZV5-009]")
        t['inspirace'].append({"t":"Daniel Kahneman: Myšlení rychlé a pomalé (české vydání, Databáze knih)","u":"https://www.databazeknih.cz/knihy/mysleni-rychle-a-pomale-140504"})
    if i==129:
        t['nazev']="Komu patří ulice? Péče o veřejný prostor"
        setp(A,"Nahlásit závadu","Nahlásit závadu: společně podat podnět pod jménem třídy a průvodce (ne dětí) přes aplikaci nebo e-mail úřadu a sledovat, jestli a kdy se vyřeší (výsledek dopsat i po projektu); na fotkách žádní lidé ani SPZ, podněty bývají veřejné")
        setp(A,"Úprava v praxi","Úprava v praxi: úklid, výsadba, vyčištění nebo nátěr vodou ředitelnou barvou s písemným souhlasem vlastníka a pod vedením dospělého (např. v rámci jarní akce Ukliďme Česko)")
        setp(A,"Repair Café","Repair Café pro sousedy: děti s dospělými opravují věci, které lidé přinesou (jen s partnerem, který opravny pořádá, a se souhlasem vedení; elektrospotřebiče na 230 V děti neopravují)")
        t['pozn']="Děti nedělají údržbu za školu a nejde ani o kurz řemesla (to je téma Vyrobeno vlastníma rukama z 1. pololetí): samy vybírají, co a proč upraví, a hlavním obsahem je, jak funguje péče o veřejný prostor a kdo o něm rozhoduje. Bezpečnost při úklidu: rukavice, reflexní vesty, žádná místa u silnice ani černé skládky s neznámým odpadem, na sklo, ostré předměty, injekční stříkačky a nebezpečný odpad nesahat a ohlásit dospělému; odvoz pytlů domluvit předem s městskou částí."
        t['pokrok'][0]="2. tr.: Najde v okolí zanedbané místo a se souhlasem vlastníka ho s ostatními zvelebí."
        t['inspirace']=[x for x in t['inspirace'] if 'zmapujto' not in x['u']]
        for x in t['inspirace']:
            if 'zmente.to' in x['u']: x['t']="Změňte.to: podněty a hlášení závad ve veřejném prostoru Prahy (ověřit, jak podněty vyřizuje Praha 6)"
        Z.append("RVP – Udržitelné prostředí: opatření v místní komunitě, plán, realizace a vyhodnocení (3. trojročí) [PTU-000-000-ZV9-003]")
kom=json.load(open('/home/claude/rvp/kom.json'))
z=json.load(open('data/znalosti_v3.json'))
for f in sorted(glob.glob('data/temata_sc[2367].json')):
    d=json.load(open(f))
    for t in d:
        if t['id'] in (106,109,112,160,129) and t.get('pol')==2: fix(t,z)
    json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
for i in (106,109,112,160,129):
    for l in z[str(i)]['znalosti']:
        if '[' in l: assert l.split('[')[-1].rstrip(']') in kom,l
json.dump(z,open('data/znalosti_v3.json','w'),ensure_ascii=False,indent=1)
print('ok')
