# Posílení slabých témat oborem, se kterým děti samy pracují (rozhodnutí Matěje 15. 12. 2026: „všechna nabízená témata“)
# POZOR: spouštět jen jednou (základ přidává inspirace). Opravy po ověření zdrojů jsou ve funkci oprava(), už provedené.
# 1, 8, 9, 11, 19, 32, 33, 44, 45 + u 1 zpětná vazba „byla to pro mě výzva?“
import json, glob
files=sorted(glob.glob('data/temata_sc[2367].json')); D={f:json.load(open(f)) for f in files}
T={t['cislo']:t for f in files for t in D[f] if t.get('pol')==2}
def S(c,a,v): assert 4<=len(a)<=5,c; T[c]['aktivity']=a+v; T[c]['jadro']=len(a)
def I(c,t,u): T[c]['inspirace'].append({"t":t,"u":u})

# 1 Ledová výzva – křivka návyku + zpětná vazba „byla to výzva?“
t=T[1]
S(1,["Postupný plán: vzduchové koupele, studená voda na ruce a nohy, sprcha, na závěr dobrovolně venkovní voda s otužilcem",
     "Otužovací deník: co jsem dělal, jak dlouho a jak mi bylo",
     "Co se děje v těle, když je zima: třes, husí kůže, proč zahřeje pohyb",
     "Kdy se z toho stane zvyk? Každý den si zapíšu, jak moc to už dělám „samo“ (smajlíky 1–5), nakreslím křivku a porovnám ji s výzkumem",
     "Byla to pro mě výzva? Na začátku a na konci si každý na škále označí, jak velká výzva to pro něj je, a porovná to"],
    ["Pravidla otužování, která děti samy sepíšou","Závěrečná výzva a ohlédnutí: co mi pomáhalo, když se mi nechtělo"])
t['reflexe']="Na konci každého dne „teploměr odvahy“: jak moc jsem se bál a jak moc jsem to zvládl. Na konci projektu porovnám, jestli to pro mě pořád byla výzva."
t['pozn']="Ve výzkumu Lallyové a kol. (2010) trvalo v průměru 66 dní, než se nová denní činnost stala automatickou, u jednotlivých lidí od 18 do 254 dní – oblíbených „21 dní“ je mýtus. Za čtyři dny tedy zvyk nevznikne; křivka ukáže začátek cesty."
I(1,"UCL: How long does it take to form a habit? (Lally a kol., anglicky)","https://www.ucl.ac.uk/news/2009/aug/how-long-does-it-take-form-habit")

# 8 Autoportrét – proporce obličeje měřením
t=T[8]
t['aktivity'].insert(t['jadro'],"Proporce obličeje: změříme se navzájem a ověříme kreslířská pravidla (oči v polovině výšky hlavy, mezi očima šířka jednoho oka) – kde platí a kde ne; pak kresba podle zrcadla"); t['jadro']+=1
t['dif2']="Více technik, měření proporcí obličeje a kresba podle zrcadla, srovnání sebe a pohledu druhých, krátký text o sobě."
I(8,"Oehler (1927): Proportions of the Head – klasická kreslířská pravidla (Univerzitní knihovna Heidelberg)","https://digi.ub.uni-heidelberg.de/diglit/oehler1927/0062")

# 9 Na čem mi záleží – Schwartzovy hodnoty a data
t=T[9]
t['anotace']=("Na čem mi záleží, o čem sním a co dává mému životu smysl? Vyzkoušíme si dotazník, kterým psychologové a sociologové měří hodnoty lidí po celé Evropě, a anonymně porovnáme naši třídu s dospělými v Česku. "
 "Zeptáme se dospělých, co jim dává smysl, a zkusíme si naplánovat, jak dojít k vlastním snům. Co si o sobě zjistíš, zůstane tvoje. Sdílíš jen to, co chceš.")
S(9,["Hodnotová aukce a rozhovor, proč jsem dražil právě tohle",
     "Hodnotový dotazník podle Schwartze (zkrácená škála z Evropského sociálního výzkumu): vyplníme anonymně, výsledky jen za celou třídu, a porovnáme je s dospělými v Česku",
     "Kruh hodnot: které hodnoty spolu souvisejí a které stojí proti sobě – na výsledcích třídy",
     "Rozhovor s dospělým o tom, co mu dává smysl",
     "Sny a přání: co chci za rok a za pět let a co pro to můžu udělat teď; osobní mapa hodnot, která zůstane dítěti"],
    ["Dilema: když se dvě hodnoty dostanou do sporu","Moje silné stránky: karty silných stránek charakteru","Hodnoty v příbězích: postava, která se musela rozhodnout"])
t['pokrok'][1]="3. tr.: Na výsledcích třídy vysvětlí, které hodnoty spolu souvisejí a které stojí proti sobě, a že je různí lidé řadí jinak; vlastní výsledek ukazovat nemusí."
t['pozn']=(t['pozn']+" Průměry hodnot se mezi zeměmi srovnávají jen opatrně (Anýžová 2014); srovnání třídy s dospělými je inspirace, ne závěr. Individuální výsledky nikdo nevidí.").strip()
I(9,"ESS: The Human Values Scale – zjištění Evropského sociálního výzkumu (PDF, anglicky)","https://www.europeansocialsurvey.org/sites/default/files/2023-06/ESS_Findings_HVS.pdf")
I(9,"Anýžová: Hodnotové orientace v Česku a v Evropě (ESS, PDF)","https://ess.soc.cas.cz/sites/ess.soc.cas.cz/files/2023-03/anyzova_hodnoty.pdf")

# 11 Recept na radost – pokus s dáváním měřený za celou třídu
t=T[11]
t['aktivity'][2]="Pokus „pro mě, nebo pro druhého“: jednou si drobnost nechám, jednou ji daruji a před a po označím náladu na škále 1–5; výsledky celé třídy dáme do grafu a porovnáme s výzkumem (i „víc radosti mi udělalo nechat si to“ je v pořádku)"
t['pozn']=("Deník tří dobrých věcí (Seligman a kol. 2005): replikace ukázaly menší účinek, než se uvádělo – je to příjemný zvyk, ne terapie. "
 "Pokus s dáváním: ve výzkumu Dunnové, Akninové a Nortona (2008) byli šťastnější lidé, kteří peníze utratili pro druhé; blízké zopakování vyšlo v roce 2022. U batolat (20 dětí) i u dospělých se účinek potvrzuje, ale bývá menší (Aknin a kol. 2020). Lze napojit na jarmarky a kavárny, které škola už dělá.")
I(11,"Zopakování pokusu Dunnové, Akninové a Nortona (PLOS ONE 2022, anglicky)","https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9451075/")

# 19 Na ramenou obrů – toustovač od nuly, iluze porozumění, pramen
t=T[19]
t['anotace']=("Dokázal bys sám postavit toustovač? Jeden designér to zkoušel devět měsíců. Rozebereme obyčejný spotřebič, spočítáme, z kolika dílů a materiálů je, a zjistíme, kolik lidí a staletí vědění za ním stojí. "
 "Vyzkoušíme, jestli věcem kolem sebe opravdu rozumíme, a v knihovně nebo archivu uvidíme, jak se vědění uchovává.")
S(19,["Časová osa vynálezů a „co by bez nich nešlo“",
      "Jak se předává vědění: tichá pošta × zápis × tisk",
      "Projekt toustovač: rozebereme malý spotřebič s odstřiženým kabelem (ne mikrovlnku ani televizi – kondenzátory), spočítáme díly a materiály a nakreslíme, odkud se berou",
      "Rozumím tomu? Ohodnotím, jak rozumím zipu nebo kolu u kola, zkusím to písemně vysvětlit a ohodnotím se znovu",
      "Knihovna, archiv nebo muzeum: jak se tu vědění uchovává a jak v něm hledat"],
     ["Vynálezce v nás: zlepšení obyčejné věci","Dílna středověkého malíře (NG, Klášter sv. Anežky)",
      "Ztracené vědění: co lidé uměli a dlouho se to nedařilo zopakovat (např. římský beton; 2. a 3. trojročí)","Časová schránka pro další ročníky"])
t['pokrok'][1]="2. tr.: Na rozebraném spotřebiči vysvětlí, kolik lidí, materiálů a generací stojí za výrobou obyčejné věci."
t['pozn']=("Thomas Thwaites zjistil, že levný toustovač má asi 400 dílů ze více než 100 materiálů; postavit ho od nuly mu trvalo devět měsíců. "
 "Iluze porozumění (Rozenblit a Keil 2002): lidé si myslí, že rozumějí přístrojům jako zip, ale po pokusu o vysvětlení se hodnotí níž. Napojení na SC7: 7.2.3.2 Měním svět technologiemi a objevy.")
I(19,"Thomas Thwaites: How I built a toaster – from scratch (TED, anglicky, české titulky)","https://www.ted.com/talks/thomas_thwaites_how_i_built_a_toaster_from_scratch")
I(19,"Rozenblit a Keil (2002): iluze porozumění (anglicky)","https://pmc.ncbi.nlm.nih.gov/articles/PMC3062901")

# 32 Etická dílna – materiál a data
t=T[32]
t['anotace']=("Co je správné? Budeme se rozhodovat v těžkých situacích z bajek, příběhů i ze světa techniky a učit se svá rozhodnutí vysvětlit. "
 "Spočítáme, jak se rozhodla naše třída, a starší porovnají své volby s miliony lidí z celého světa. Nejde o správnou odpověď, ale o důvody.")
S(32,["Bajka nebo příběh jako materiál: co udělala postava, koho se to týká a co by bylo fér",
      "Dilemata a rozhodovací kroky: dvě odpovědi, jejich důvody a hlasování třídy",
      "Morální stroj (3. trojročí, podle uvážení průvodce): dilemata samořiditelného auta z výzkumu MIT a srovnání voleb třídy se světem",
      "Test publicity a odstupu: rozhodl bych se stejně, kdyby to všichni viděli, nebo za rok?",
      "Vlastní dilema pro ostatní"],
     ["Filozofický kruh","Zlaté pravidlo a jeho varianty","Etika na hřišti: situace ze školy jako otázky do kruhu, tak aby nešlo poznat, o koho jde"])
t['pozn']="Morální stroj (Moral Machine, MIT) nasbíral 40 milionů rozhodnutí z 233 zemí; hlavní preference jsou podobné, ale míra se mezi zeměmi liší. Scénáře řeší, koho auto srazí – jen pro starší a podle uvážení průvodce."
I(32,"MIT News: výsledky experimentu Moral Machine (anglicky)","https://news.mit.edu/2018/how-autonomous-vehicles-programmed-1024")

# 33 Chyba, omluva, náprava – šest prvků omluvy a pokus
t=T[33]
t['anotace']=("Každý dělá chyby. Naučíme se chybu přiznat, omluvit se a napravit, co se dá. Podle výzkumu zjistíme, z čeho se skládá dobrá omluva, obodujeme omluvy z příběhů i ze zpráv "
 "a pokusem ověříme, která omluva přesvědčí víc. Zjistíme také, jak se dá pokažený vztah opravit.")
S(33,["Šest prvků omluvy (Lewicki a kol. 2016): lítost, vysvětlení, přiznání odpovědnosti, slib, nabídka nápravy, prosba o odpuštění – bodujeme vymyšlené i veřejné omluvy (pro mladší tři kroky: co se stalo, byla to moje chyba, co udělám)",
      "Pokus: dvě verze téže omluvy (s nabídkou nápravy a bez ní), spolužáci anonymně hodnotí, která přesvědčí víc, a porovnáme to s výzkumem",
      "Scénky: jak se omluvit a jak omluvu přijmout",
      "Kruh o vymyšlené situaci: co se stalo, kdo to odnesl, co to napraví",
      "Náprava v praxi: malá skutečná náprava, kterou si každý vybere sám (nehodnotí se, vodítka se sledují ve scénkách)"],
     ["Hurá, chyba (DOX): chyba jako příležitost","Chyby, které pomohly: objevy z omylu","Deník chyb jen pro sebe"])
t['pozn']="Ve výzkumu Lewickiho a kol. bylo nejdůležitější přiznání odpovědnosti, druhá nabídka nápravy; prosba o odpuštění přesvědčila nejméně. Vodítka pokroku se pozorují ve scénkách, ne na skutečném osobním selhání."
I(33,"Ohio State University: The 6 elements of an effective apology (anglicky)","https://news.osu.edu/the-6-elements-of-an-effective-apology-according-to-science/")

# 44 Umění, které mění svět – konkrétní díla a anketa diváků
t=T[44]
t['anotace']=("Může obraz nebo socha změnit svět? Prozkoumáme díla, která vyvolala bouři: Picassovu Guernicu, která obletěla svět, aby upozornila na válku, a pražský růžový tank, o kterém se hádala celá země. "
 "Z dobových ohlasů zjistíme, co se stalo potom. Pak vytvoříme vlastní dílo s jedním sdělením a anketou zjistíme, jestli změnilo pohled diváků.")
S(44,["Díla, která něco změnila: Guernica (Picasso, 1937) a růžový tank (David Černý, 1991) – dobové ohlasy jako pramen: kdo jak reagoval a co se stalo potom",
      "Návštěva galerie nebo veřejné plastiky",
      "Vlastní dílo s jedním sdělením (street art jen odstranitelně a se souhlasem vlastníka plochy)",
      "Výstava nebo akce s anketou diváků před a po: změnilo dílo jejich pohled?"],
     ["Plakáty, které měnily dějiny","Rozhovor s umělcem nebo kurátorem o tom, jak dílo působí"])
t['pozn']="Rozdíl proti tématu 2 Hurá do galerie: tady jde o umění jako čin a jeho dopad na veřejnost, ne o vlastní zážitek z díla. Guernica po výstavě v Paříži objela svět, aby upozornila na válku ve Španělsku a vybrala peníze pro uprchlíky."
I(44,"ČT24: Zrůžovělý ruský tank vyvolal vášně","https://ct24.ceskatelevize.cz/clanek/kultura/zruzovely-rusky-tank-vyvolal-vasne-po-cernem-ho-natirali-i-poslanci-ruska-ambasada-protestovala-36375")
I(44,"Museo Reina Sofía: Guernica a její cesta světem (anglicky)","https://guernica.museoreinasofia.es/en/taxonomy/term/6206")

# 45 Učíme druhé – obsah z katalogu a měření, co se publikum naučilo
t=T[45]
t['anotace']=("Kdo něco umí, může to naučit druhé. Vybereme si pokus nebo dovednost, kterou opravdu ovládáme – třeba optický klam, loďku z alobalu nebo Stroopův pokus – a připravíme z ní stanoviště pro mladší nebo pro rodiče. "
 "Krátkým kvízem před a po změříme, jestli se publikum opravdu něco naučilo.")
S(45,["Co budeme učit: ověřený pokus nebo dovednost, kterou sami ovládáme (z jiného tématu katalogu nebo z výuky), a pro koho",
      "Jak učit: aktivity, pomůcky, otázky a trénink lektora",
      "Vyzkoušení na spolužácích",
      "Učíme na stanovištích: publikum (např. mladší třída) rotuje mezi týmy",
      "Naučilo se to publikum? Krátký kvíz před a po a co z něj plyne pro příště"],
     ["Učení ve dvojicích: starší doučuje mladší","Osvětová akce pro rodiče"])
t['pozn']=("Vrstevnické doučování přináší podle přehledu EEF v průměru pět až šest měsíců pokroku navíc, nejlépe při procvičování toho, co se už probíralo, a s předem připravenými doučujícími – proto učit, co sami umějí. "
 "Se stanovišti a rotujícím publikem se zapojí celá skupina najednou; publikum je dobré domluvit předem.")
I(45,"EEF Teaching and Learning Toolkit: Peer tutoring (anglicky)","https://educationendowmentfoundation.org.uk/education-evidence/teaching-learning-toolkit/peer-tutoring")

for f in files: json.dump(D[f],open(f,'w'),ensure_ascii=False,indent=1)
print('ok')

# --- opravy po ověření zdrojů (15. 12.) ---
def oprava():
    D2={f:json.load(open(f)) for f in files}
    T2={t['cislo']:t for f in files for t in D2[f] if t.get('pol')==2}
    t=T2[11]
    t['pozn']=t['pozn'].replace("blízké zopakování vyšlo v roce 2022","zopakování z roku 2022 ale původní výsledek spíš nepotvrdilo (jen jednoduchá otázka hned po utracení šla stejným směrem)")
    t=T2[9]
    t['pozn']=t['pozn'].replace(" Průměry hodnot se mezi zeměmi srovnávají jen opatrně (Anýžová 2014); srovnání třídy s dospělými je inspirace, ne závěr."," Srovnání malé třídy s celostátním vzorkem dospělých je inspirace k rozhovoru, ne závěr.")
    for i in t['inspirace']:
        if 'anyzova' in i['u']: i['t']="Anýžová: Čeho si Češi váží a jaké hodnoty dnes preferují? (ESS, PDF)"
    t=T2[8]
    t['aktivity']=[a.replace("– kde platí a kde ne","– kde platí a kde ne; pravidla jsou pro dospělé, u dětí leží oči níž, takže je zajímavé změřit i dospělého") for a in t['aktivity']]
    t['pozn']=(t.get('pozn','')+" Oehler (1927) sám upozorňuje, že míry se u jednotlivých lidí hodně liší.").strip()
    for f in files: json.dump(D2[f],open(f,'w'),ensure_ascii=False,indent=1)
