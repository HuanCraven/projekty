# Zapracování nezávislé kontroly jádra a zkrácení (14. 12. 2026)
# Pravidla: anotace musí mít oporu v jádru; vrací se obsahová fakta a neintuitivní upozornění,
# ne „nabídku ověřit“ (Matěj: inspirace jsou nápady, lidi si je prověří sami) ani samozřejmé bezpečnostní rady.
import json, glob
files = sorted(glob.glob('data/temata_sc[2367].json')); D = {f: json.load(open(f)) for f in files}
T = {t['cislo']: t for f in files for t in D[f] if t.get('pol') == 2}
def S(c, a, v):
    assert 4 <= len(a) <= 5, c
    T[c]['aktivity'] = a + v; T[c]['jadro'] = len(a)
def P(c, p): T[c]['pokrok'] = p
def R(c, fld, old, new):
    if isinstance(T[c][fld], list):
        for i, a in enumerate(T[c][fld]):
            if old in a: T[c][fld][i] = a.replace(old, new, 1); return
        raise AssertionError((c, fld, old))
    assert old in T[c][fld], (c, fld, old); T[c][fld] = T[c][fld].replace(old, new)

S(1, ["Postupný plán: vzduchové koupele, studená voda na ruce a nohy, sprcha, na závěr dobrovolně venkovní voda s otužilcem",
      "Otužovací deník: co jsem dělal, jak dlouho a jak mi bylo",
      "Co se děje v těle, když je zima: třes, husí kůže, proč zahřeje pohyb",
      "Návyk místo výkonu: malý denní úkol a jak dlouho vydržím"],
     ["Pravidla otužování, která děti samy sepíšou", "Závěrečná výzva a ohlédnutí: co mi pomáhalo, když se mi nechtělo"])
T[1]['dif1'] = "Hravé zkoušky chladu v krátkých dávkách, deník obrázky nebo smajlíky, hodně pohybu a společné rituály. Děti se učí poznat, kdy je toho dost."
S(2, ["Jedno dílo, dlouhý pohled: dítě si vybere dílo a nakreslí nebo napíše, co v něm vyvolalo",
      "Návštěva galerie s programem pro školy (např. Bílkova vila v Praze 6)",
      "Živé obrazy: skupina zahraje obraz jako zastavený okamžik, ostatní hádají, co se děje",
      "Malá výstava ve škole: vlastní díla a popisky od dětí"],
     ["Galerie emocí: obrázek nebo fotka, která ve mně něco vyvolává, a proč", "Provázení výstavou pro rodiče nebo mladší"])
S(3, ["Od zážitku ke scéně: rozcvičky a improvizace a pak vlastní zážitek převedený do dialogu nebo pohybu",
      "Divadlo fórum: diváci vstupují do scény a mění její konec",
      "Vstup do role a vystoupení z ní: postavu si „obléknu“ a na konci ji setřesu, řeknu své jméno a jednu věc, která patří mně, ne postavě",
      "Herecký deník: co jsem v roli prožíval a v čem je mi postava podobná",
      "Představení a rozhovor s diváky"],
     ["Postava na zdi: co postava cítí uvnitř a co o ní říkají ostatní", "Dopis postavě a odpověď v roli"])
S(5, ["Pokusy na sobě: pozornost, paměť, přepínání mezi úkoly",
      "Co mysli pomáhá a co škodí: spánek, hlad, únava, emoce (soukromý deník)",
      "Jak se dělá psychologický výzkum: otázka, hypotéza, etická pravidla",
      "Vlastní malý výzkum na spolužácích: co dokazuje a co ne",
      "Jak se učit podle psychologie: vybavování zpaměti × opakované čtení (vybavování vyhrává až s odstupem několika dní, ne hned)"],
     ["Přehlédnuté změny: co si nevšimneme, když sledujeme něco jiného",
      "Spánek a paměť: co se v noci děje s tím, co jsme se naučili",
      "Prezentace výsledků výzkumu pro ostatní třídy"])
P(5, ["3. tr.: Na vlastním pokusu vysvětlí, jak funguje pozornost nebo paměť, a navrhne malý výzkum, u kterého řekne, co dokazuje a co ne."])
S(6, ["Emoce v těle: kde cítím vztek, strach, radost (obrys těla a barvy)",
      "Slovník emocí: víc slov pro to, co cítíme",
      "Strategie pro silnou emoci (dech, pohyb, klidový kout, rozhovor) a „zásobník“ karet pro třídu",
      "Vlastní výzkum ve třídě: anonymní dotazník, graf a co z dat plyne a co ne"],
     ["Deník emocí: co jsem cítil, kdy a proč",
      "Emoční teploměr: anonymní lístky během dne a graf napětí ve třídě",
      "Srovnání s výzkumem HBSC o pocitech českých školáků (ptá se dětí od 11 let)",
      "Výsledky pro školu: plakát s grafy a jedním návrhem pro vedení nebo parlament"])
R(6, 'anotace', "a porovnáme je s velkým výzkumem českých školáků", "a starší je můžou porovnat s velkým výzkumem českých školáků")
R(7, 'aktivity', "Pokus: telefon na lavici, nebo v tašce?", "Pokus: telefon na lavici, nebo v tašce? (výzkumy se v tom neshodují)")
S(9, ["Rozcvičky tvořivosti a brainstorming s pravidly",
      "Problém ze školy: co nejvíc řešení a jedno dotáhnout do prototypu",
      "Plán, kritéria úspěchu předem a denní kontrola postupu",
      "Test prototypu s tím, pro koho je",
      "Veletrh nápadů: hodnocení podle vlastních kritérií a porovnání plánu se skutečností"],
     ["Surrealisté a nečekaná spojení: výstava a vlastní koláž"])
S(10, ["Dvojice portrétů: jak se vidím já a co na mně oceňuje kamarád (dvojici si dítě vybere samo)",
       "Koláž „kdo jsem“: zájmy, místa, lidé, věci",
       "Zrcadlové já (Cooley, 2. a 3. trojročí): obraz o sobě z toho, jak si myslíme, že nás vidí druzí",
       "Výstava autoportrétů s textem autora"],
      ["Fotografický autoportrét: světlo, úhel, co o mně fotka říká",
       "Autoportrét bez tváře: zátiší z věcí, které mě vystihují",
       "Autoportrét v galerii: jak se zobrazovali umělci",
       "Já dřív a teď: starší kresba nebo fotka a dnešek (nepovinné, ne každé dítě má fotky z dřívějška)",
       "Nálepky a očekávání na vymyšlených postavách (2. a 3. trojročí)",
       "Co nás utváří: povaha, zkušenosti, lidé kolem (kresba zůstává dítěti)"])
S(11, ["Hodnotová aukce a rozhovor, proč jsem dražil právě tohle",
       "Dilema: když se dvě hodnoty dostanou do sporu",
       "Sny a přání: co chci za rok a za pět let a co pro to můžu udělat teď",
       "Osobní mapa hodnot, která zůstane dítěti"],
      ["Rozhovor s dospělým o tom, co mu dává smysl",
       "Moje silné stránky: karty silných stránek charakteru",
       "Hodnoty v příbězích: postava, která se musela rozhodnout"])
P(11, ["2. tr.: Na aukci nebo na postavě z příběhu ukáže, jak se hodnoty projevují v chování; vlastní žebříček ukazovat nemusí.",
       "3. tr.: Na dilematu popíše napětí mezi dvěma hodnotami a vysvětlí, že je různí lidé řadí jinak; vlastní příklad uvede, jen když chce."])
S(12, ["Příběhy o stvoření z různých kultur a co mají společného",
       "Kruh velkých otázek",
       "Návštěva míst různých náboženství v Praze",
       "Svátky a rituály: proč je lidé slaví a jak se slavilo dřív (např. Národopisné muzeum)",
       "Rozhovor se starším člověkem o svátcích v jeho dětství"],
      ["Antické mýty na fresce Colloredo-Mansfeldského paláce (GHMP)",
       "Časová osa jednoho svátku: co je staré a co přibylo",
       "Svátky za první republiky a za komunismu (pro 3. trojročí)"])
P(12, ["1. tr.: Popíše jeden zvyk, který se o svátcích dělal dřív, a řekne, jestli se dělá i dnes.",
       "2. tr.: Z rozhovoru a dalšího zdroje porovná, jak se svátek slavil dřív a dnes.",
       "3. tr.: Porovná, jak na stejnou velkou otázku odpovídají dva mýty nebo náboženství."])
S(13, ["Deník tří dobrých věcí",
       "Mapa radosti: činnosti, místa, lidé, kteří mě nabíjejí",
       "Pokus „pro mě, nebo pro druhého“: jednou si drobnost nechám, jednou ji daruji a porovnám náladu (i „víc radosti mi udělalo nechat si to“ je v pořádku)",
       "Dopis vděčnosti",
       "Dárek z toho, co umím"],
      ["Jak se dívat na nepovedený den: smutek a zlost jsou v pořádku",
       "Co dělá radost tělu: pohyb, pobyt venku, spánek",
       "Tajný kamarád (dvojice určí průvodce, aby nikdo nezůstal bez radosti)",
       "Společná akce radosti pro školu",
       "Možnost: dobročinný jarmark nebo kavárna – ceny, náklady, výtěžek a výběr organizace"])
S(14, ["Jak funguje menstruační cyklus: hormony, vajíčko, děloha a jak souvisí s možností mít jednou děti; správné názvy orgánů a model cyklu (výklad počítá s tím, že některé holky už menstruují)",
       "Jak se cyklus prožívá (bolest, únava, nálady, stud) a co může udělat spolužák nebo kamarád – tady mají hlavní roli kluci",
       "Menstruační potřeby: princip, pokus s nasákavostí, cena a odpad za rok (u tamponů nejnižší savost a výměna po 4–8 hodinách)",
       "Dospívání kluků (kratší blok) a srovnání s holkami podle růstových grafů WHO (ne podle dětí ze třídy)",
       "Péče o sebe: hygiena, spánek, pleť a „návod pro mladší“"],
      ["Host: lékařka/lékař nebo porodní asistentka, otázky předem a anonymně",
       "Pravda, nebo mýtus? Úvodní hra s tajným hlasováním",
       "Na co by se kluci chtěli zeptat holek a naopak",
       "Průzkum ve škole: menstruační potřeby na toaletách a návrh pro vedení",
       "Moje tělo je v pořádku: těla dospívají různě rychle, ideály ze sítí, moje hranice"])
R(14, 'pozn', "Od 1. 1. 2026 musí mít školní toalety pro žákyně starší 9 let menstruační potřeby.", "Od 1. 1. 2026 musí být na školních toaletách, které užívají žákyně starší 9 let, menstruační potřeby.")
R(16, 'aktivity', "Pokusy se zkreslením: ukotvení, potvrzovací zkreslení, tlak skupiny", "Pokusy se zkreslením: ukotvení (odhad čísla po zaznění náhodného čísla), potvrzovací zkreslení, tlak skupiny")
P(16, ["3. tr.: Na vlastním pokusu vysvětlí jedno zkreslení, u reklamy nebo příspěvku pojmenuje manipulativní techniku a řekne, co udělá při podezření (odstup, ověření)."])
R(17, 'aktivity', "Zobáky a potrava: hra na přírodní výběr s kolíčky, lžícemi a pinzetami", "Zobáky a potrava: hra na přírodní výběr s kolíčky, lžícemi a pinzetami; kdo nasbírá dost, má v dalším kole „mládě“ se stejným zobákem")
S(18, ["Lodě z alobalu: kolik unesou a proč (Archimédův zákon)",
       "Papírová letadla: dolet, úpravy tvaru a proč letadlo letí (vztlak)",
       "Rakety na vodu nebo vzduch venku",
       "Inženýrský deník: návrh, test, úprava, nový test"],
      ["Proč železná loď neklesne: kolik vody předměty vytlačí", "Exkurze do technického nebo leteckého muzea"])
S(19, ["Film Powers of Ten a vlastní „mocniny deseti“ z okolí školy",
       "Mikroskop: buňky cibule, slina, voda z louže",
       "Model sluneční soustavy nebo atomu v měřítku na hřišti",
       "Jak vidíme, co nevidíme: lupa, mikroskop, dalekohled, rentgen"],
      ["Odhad měřítek: seřadit karty, ověřit v The Scale of the Universe a najít, kde jsme se nejvíc spletli",
       "Mikroskop z mobilu: kapka vody na objektivu (nefunguje na každém telefonu)",
       "Kniha nebo plakát „od nejmenšího po největší“"])
R(21, 'aktivity', "Ztracené vědění: např. římský beton", "Ztracené vědění: co lidé uměli a dlouho se to nedařilo zopakovat (např. římský beton; 2. a 3. trojročí)")
R(22, 'aktivity', "Hra na společnou pastvinu", "Hra na společnou pastvinu: co se stane se společným, když si každý bere víc")
R(22, 'aktivity', "Nákupní košík v čase: inflace podle dat ČSÚ", "Nákupní košík v čase: inflace podle průměrných cen ČSÚ (ne útrata rodin)")
R(22, 'aktivity', "Návštěvnické centrum ČNB", "Návštěvnické centrum ČNB: odkud se berou peníze")
P(23, ["3. tr.: Na mapě vysvětlí, jak poloha, zdroje a poměr sil ovlivňují jednání vybraného státu, a proč nad státy nestojí žádný rozhodčí."])
S(24, ["Jak se předpovídá a proč se předpovědi pletou",
       "Tři scénáře pro svět nebo Česko v roce 2056",
       "Demografie v datech: projekce ČSÚ má tři varianty – rozdíl mezi předpovědí a scénářem",
       "Příroda za 30 let: proč předpovědi klimatu pracují se scénáři (teplota do poloviny století roste ve všech, rozcházejí se hlavně potom)",
       "Dopis sobě za 30 let"],
      ["Rozhovor se starším člověkem: co čekal od budoucnosti a co se splnilo",
       "Kolo budoucnosti: jedna změna a její dopady",
       "Signály změny ve zprávách",
       "Výstava „svět 2056“"])
R(26, 'aktivity', "Sběratelská horečka 19. století: kapradinové šílenství v Británii", "Sběratelská horečka 19. století: kapradinové šílenství v Británii, kvůli kterému některé druhy skoro vymizely, a co z toho plyne pro naše sbírání")
S(27, ["Sbírka klamů: velikost, barva, pohyb, nemožné obrazce",
       "Klamy těla: teplá a studená voda, zkřížené prsty a kulička (Aristotelův klam)",
       "Proč klamy fungují: jak mozek doplňuje, co nevidí",
       "Upravené fotky a videa",
       "Výroba vlastního klamu a výstava s volbou klamu roku"], [])
R(29, 'aktivity', "Nahlásit závadu úřadu a sledovat, co se stane (podněty bývají veřejné – bez lidí a SPZ na fotkách)", "Nahlásit závadu úřadu pod jménem třídy a průvodce a sledovat, co se stane (podněty bývají veřejné – bez jmen dětí, lidí a SPZ na fotkách)")
S(30, ["Ekotým a analýza školy: odpad, energie, voda, jídlo",
       "Výběr jednoho tématu a plán",
       "Měření spotřeby elektřiny nebo vyhozeného jídla před a po jedné úpravě, graf (bez evidence, kdo co nesnědl)",
       "Klimatické dezinformace: jak poznat nepravdivé tvrzení",
       "Akce ke Dni Země"],
      ["Rozhovor se školníkem nebo vedoucí jídelny", "Eko-ateliér na zámku Troja (GHMP)"])
T[30]['pokrok'][0] = "1. tr.: Řekne, proč třídí odpad nebo šetří vodu, a nedělá to jen proto, že se to má."
R(31, 'aktivity', "Den v životě sociálního pracovníka nebo dobrovolníka", "Den v životě sociálního pracovníka nebo dobrovolníka (ve 3. trojročí i stínování)")
P(32, ["1. tr.: Ve vlastním příběhu nebo scénce ukáže, jak se hrdina může zastat druhého (řekne to nahlas, odvede kamaráda, přivolá dospělého)."])
R(33, 'aktivity', "Pět způsobů, jak zasáhnout bezpečně", "Pět způsobů, jak zasáhnout bezpečně: ozvat se, odvést pozornost, zavolat dospělého, zapamatovat si, co se stalo (nenatáčet), podpořit toho, komu ubližovali")
R(34, 'aktivity', "Etika na hřišti: situace ze školy jako otázky do kruhu", "Etika na hřišti: situace ze školy jako otázky do kruhu, tak aby nešlo poznat, o koho jde")
R(36, 'aktivity', "Ústavní soud a jeden skutečný případ", "Ústavní soud: jak se bránit ústavní stížností a jeden skutečný případ")
R(38, 'pozn', "Proto pevný konec, žádná vazba na hodnocení ani donášení,", "Proto pevný konec, vládcem je průvodce, ne dítě, děti se nedělí podle skutečných znaků, žádná vazba na hodnocení ani donášení,")
S(39, ["Příběhy lidí, kteří bojovali za rovná práva",
       "Hra „krok vpřed“: výchozí podmínky a příležitosti",
       "Průzkum přístupnosti školy a návrh zlepšení",
       "Demokracie na mapě světa: Freedom House a Our World in Data (kdo hodnotí a z kterého roku), souvislosti i protipříklady, hodnocení Česka včetně slabin – základy politické geografie",
       "Jak se žije v zemi bez svobody: srovnání jedné země s Českem; země z předem připraveného seznamu, kde se indexy shodují (hodnotíme režim, ne obyvatele)"],
      ["Mapa společenských stereotypů (DOX)", "Práva dětí podle Úmluvy o právech dítěte",
       "Host z organizace, která hájí rovná práva", "Kampaň nebo výstava pro školu"])
R(39, 'pozn', "nedělat z dítěte mluvčího jeho země;", "nedělat z dítěte mluvčího jeho země a jeho zemi vybírat jen se souhlasem rodiny;")
R(41, 'aktivity', "Mapa potřeb v okolí školy: park, útulek, domov pro seniory", "Mapa potřeb v okolí školy: park, útulek, domov pro seniory (místa a organizace, ne konkrétní sousedé)")
T[42]['dif3'] = "Děti řídí plánování samy, vedou tým a motivují ostatní."
S(43, ["Hlavní otázka výpravy a dílčí zkoumání",
       "Plán: trasa, rozpočet, role, krizový plán",
       "Orientace s mapou a buzolou",
       "Výprava s prací v terénu a denní porada týmu",
       "Brožura o místě pro ostatní a vyhodnocení"],
      ["Bezpečnost výpravy a první pomoc"])
P(43, ["2. tr.: Předem promyslí, co se může pokazit, hlídá plán a při nečekané situaci navrhne úpravu."])
S(44, ["Hledání příležitostí: co ve škole chybí nebo nefunguje",
       "Návrhy s rozpočtem a rozhovor s vedením a školníkem",
       "Vyzkoušet nápad v malém",
       "Kampaň a hlasování",
       "Realizace vítězného návrhu, pokud to vedení a rozpočet dovolí"],
      ["Vyhodnocení: co se povedlo a co bychom dělali jinak"])
R(45, 'aktivity', "Kampaně z komunálních voleb 2026 (3. trojročí): stejné otázky u všech stran, strany nehodnotíme", "Kampaně z komunálních voleb 2026 (3. trojročí): všechny strany v zastupitelstvu (nebo los) a u všech stejné otázky, strany nehodnotíme")
R(45, 'pozn', "Kampaň se probírá jako řemeslo", "Host neagituje ani nerozdává materiály, ideálně mimo předvolební období. Kampaň se probírá jako řemeslo")
R(48, 'aktivity', "Kluci z Prahy: rozbor jednoho videa (vybrat předem, bývají v nich vulgarismy)", "Kluci z Prahy: rozbor jednoho videa (vybrat předem, bývají v nich vulgarismy; natáčení lidí bez souhlasu nenapodobujeme)")
R(48, 'aktivity', "Město pro lidi: The Human Scale (Jan Gehl) a počítání lidí na ulici", "Město pro lidi: The Human Scale (Jan Gehl) a počítání lidí na ulici čárkovací metodou (kolemjdoucí nefotíme)")
R(48, 'aktivity', "Vizuální smog a Kultivovaná Praha, ombudsman pro veřejný prostor", "Vizuální smog a Kultivovaná Praha; zřízení ombudsmana pro veřejný prostor schválené v únoru 2026")
S(49, ["Ostrov: třída ztroskotá, smíšené kmeny řeší jídlo, vodu, oheň a kdo rozhoduje",
       "Krize dne a změny pravidel s vedlejšími účinky (krize hrají postavy z karet, ne skutečné dítě)",
       "Lovci kliček: jak pravidlo obejít a jak ho přepsat",
       "Dohoda pro skupinu do konce projektu, denní kontrola a úpravy; na konci vystoupení z rolí",
       "Odměny a tresty: k čemu slouží a co dáme do dohody"],
      ["Proč máme pravidla: hra bez pravidel a s pravidly",
       "Skuteční trosečníci z Tongy (1965–66); ve 2. trojročí srovnání s Pánem much (převyprávět bez krutých detailů)"])
R(49, 'pozn', "U dohody se vyplácí:", "U dohody platí:")
R(50, 'aktivity', "Příklady postrkování", "Příklady postrkování (např. moucha v pisoáru na letišti Schiphol)")
S(52, ["Procházka čtvrtí a mapa pocitů", "Měříme a rýsujeme: plánek v měřítku", "Model čtvrti za 30 let",
       "Dopady: komu by se v takové čtvrti žilo dobře a komu ne", "Rozhovor s architektem nebo urbanistou"],
      ["Navrhujeme v Minecraftu (Block by Block)", "Jak pracuje architekt: CAMP nebo program o architektuře", "Výstava modelů a hlasování rodičů"])
S(53, ["Týmové výzvy venku a hry na spolupráci", "Role v týmu a jejich výměna", "Pozorovatel a zpětná vazba",
       "Jaký je dobrý vedoucí: rozhovor s trenérem nebo vedoucím oddílu", "Závěrečná velká výzva a ohlédnutí"],
      ["Hry Prázdninové školy Lipnice", "Křivka týmu: kdy se dařilo a kdy jsme se hádali",
       "Psychologické bezpečí: podle výzkumu Googlu v dospělých pracovních týmech je nejdůležitější, aby se nikdo nebál zeptat nebo přiznat chybu; platí to i u nás?"])
S(54, ["Nápad a program: víc nápadů a výběr toho, který přinese nejvíc za rozumnou práci a peníze",
       "Plán s termíny, odpovědnostmi, rozpočtem a kritérii hotového úkolu",
       "Co se může pokazit a záložní plán",
       "Kontrolní bod na konci dne: co je splněno, co se zpozdilo, co upravíme",
       "Zkouška nanečisto na spolužácích a opravy"],
      ["Pozvánky a propagace", "Stanoviště pro mladší děti"])
S(56, ["Rozbor propagandy: plakáty, předměty, slogany (JSNS Bedny komunismu)",
       "Cenzorská dílna: přepsat zprávu propagandisticky a zpět",
       "Propaganda dnes: kdo mluví, komu, jakou emoci vyvolává, co zamlčí",
       "Samizdatový sborník z vlastních komentářů a esejí"],
      ["Newspeak: jak slova zakrývají skutečnost", "Zakázané knihy a jak se šířily"])
S(60, ["Základy hry a plánování dopředu: „co udělá soupeř, když já…“",
       "Jak zvládnout prohru",
       "Soustředění a vytrvalost: hra s časomírou, úlohy, které nebaví, a co se při tom děje v mozku",
       "Rychlé a pomalé myšlení (Systém 1 a 2): rychlá partie proti partii s kontrolní otázkou",
       "Turnaj nebo výuka šachů pro mladší"],
      ["Stroopův jev: pokus s barevnými slovy (pro nečtenáře s obrázky)", "Flow: kdy zapomenu na čas"])
S(61, ["Problém, který stojí za vyřešení: rozhovory s lidmi", "Nápad a prototyp (MVP)",
       "Test na prvních zákaznících a úprava", "Setkání s podnikateli"],
      ["Prezentace nápadu porotě (pitch)", "Kolik to stojí: náklady, cena, zisk",
       "Když se nedaří: firmy, které musely nápad změnit", "Mini-trh: předobjednávky nebo školní měna"])
S(62, ["Detektivní kufřík: kdo, odkud, proč, co chybí", "Fakt, názor, nebo reklama?",
       "Upravená fotka: jak to poznat", "Vlastní noviny se zdroji"],
      ["Dvě pravdy a jedna lež", "Odkud je ten obrázek: zpětné vyhledávání", "Kde se berou zprávy: redakce nebo novinář"])

for f in files: json.dump(D[f], open(f, 'w'), ensure_ascii=False, indent=1)
print('ok')
