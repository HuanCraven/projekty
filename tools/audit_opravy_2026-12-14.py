# Opravy po auditu 52 temat podle pravidel (14. 12. 2026): 24 x 52, 5 bez zkresleni, skupiny B, C, D, E
import json,glob
K=json.load(open('data/kameny.json')); kom=json.load(open('/home/claude/rvp/kom.json'))
def setp(t,prefix,new):
    for k,a in enumerate(t['aktivity']):
        if a.startswith(prefix): t['aktivity'][k]=new; return
    raise SystemExit(f"{t['id']} nenalezeno {prefix}")
def addi(t,*items):
    us={x['u'] for x in t['inspirace']}; t['inspirace']+= [x for x in items if x['u'] not in us]
def addv(t,c):
    assert c in K
    if not any(v.startswith(c+' ') for v in t['vedouci']+t['vedlejsi']): t['vedlejsi'].append(f"{c} {K[c]['n']}")
z=json.load(open('data/znalosti_v3.json'))
def fix(t):
    i=t['id']; Z=z[str(i)]['znalosti']
    if i==105:
        t['anotace']="Jak naše mysl vnímá, čemu věnuje pozornost, jak si pamatuje a jak se učí? Vyzkoušíme si na sobě jednoduché psychologické pokusy, zjistíme, co mysli pomáhá a co ji ruší (spánek, únava, hlad, rušení), a navrhneme vlastní malý výzkum na spolužácích. Zjistíme, jak pracují psychologové a co se dá a nedá výzkumem dokázat."
        t['otazka']="Jak naše mysl vnímá, pamatuje si a učí se?"
        setp(t,"Pokusy na sobě","Pokusy na sobě: pozornost (kolik toho přehlédneme), paměť (kolik slov si zapamatuju a proč), přepínání mezi úkoly")
        setp(t,"Jak se učit podle psychologie","Jak se učit podle psychologie: během projektu pokus na sobě s opakováním v rozestupech a s vybavováním a porovnání s „čtením znovu“")
        t['aktivity'].append("Spánek a paměť: co se v noci děje s tím, co jsme se přes den naučili, a proč se před testem nevyplácí ponocovat")
        t['pokrok']=["Na vlastním pokusu vysvětlí, jak funguje pozornost nebo paměť a co ji ovlivňuje (spánek, únava, rušení).",
                     "Navrhne malý výzkum na spolužácích s etickými pravidly (anonymita, souhlas) a řekne, co výsledek dokazuje a co ne."]
        t['reflexe']="Ke konci projektu si vybere jeden poznatek o mysli a do konce projektu ho zkouší používat při učení. Pak zapíše, jestli to pomohlo."
        t['pozn']="Odlišuje se od tématu Mozek z 1. pololetí, které bylo o učení. Kognitivní zkreslení a manipulace patří do tématu 16 Mozek nás klame."
        Z[:]=[s.replace("; silné a slabé stránky vlastního myšlení; kognitivní zkreslení","; paměť, pozornost a spánek") for s in Z]
        addi(t,{"t":"The Learning Scientists: šest strategií učení podle výzkumu (materiály ke stažení, anglicky)","u":"https://www.learningscientists.org/downloadable-materials"})
    if i==116:
        t['reflexe']="Deník „kde mě to dostalo“: každý den projektu zapíše situaci, kdy ho něco ovlivnilo, a co by příště udělal jinak. Deník nemusí nikomu ukazovat."
    if i==127:
        setp(t,"Upravené fotky a videa","Upravené fotky a videa: co může být jinak, než vypadá")
        t['pokrok'][1]="2. tr.: Předvede klam a vysvětlí, jakou zkratkou si mozek ulehčuje práci."
    if i==117:
        setp(t,"Zobáky a potrava","Zobáky a potrava: děti jako „ptáci“ sbírají fazole nebo rýži kolíčkem, lžící či pinzetou. Kdo za minutu nasbírá aspoň 10 kusů, má v dalším kole „mládě“ se stejným zobákem (dědičnost); kdo ne, stává se zapisovatelem dat. Po změně potravy sledujeme, kterých zobáků přibývá")
        t['pokrok'][1]="3. tr.: Vyjmenuje tři podmínky přírodního výběru (proměnlivost, dědičnost, rozdílné rozmnožování) a vysvětlí jimi výsledky her na přírodní výběr."
    if i==119:
        t['pokrok'][1]="2. tr.: Porovná velikosti nebo vzdálenosti podle řádů (mocniny deseti) a umístí je na vlastní ose od nejmenšího po největší."
    if i==113:
        setp(t,"Deník tří dobrých věcí","Deník tří dobrých věcí: každý den projektu si zapíšu (nebo nakreslím) tři věci, které se povedly, a proč se povedly")
        setp(t,"Tajný kamarád","Tajný kamarád: po dobu projektu potajmu dělám radost jednomu spolužákovi a na konci se prozradíme")
    if i==126:
        setp(t,"Badatelská hodina","Badatelský blok každý den projektu: krátký plán, práce a zápis „co jsem dnes zjistil a co dál“")
    if i==134:
        setp(t,"Etika na hřišti","Etika na hřišti: během projektu děti sbírají situace ze školy bez jmen a tak, aby nešlo poznat, o koho jde, a nosí je do kruhu jako otázky")
        t['aktivity'].append("Test publicity a odstupu: bylo by mi příjemné, kdyby se o mém rozhodnutí dozvěděli všichni? Jak se na ně budu dívat za rok? Zkoušíme na dilematech")
    if i==145:
        t['aktivity'].append("Kdo naše sdělení uvidí: jak algoritmy sítí rozhodují o dosahu příspěvku (na ukázkách, bez vlastních účtů dětí)")
    if i==135:
        setp(t,"Kruh o jedné skutečné","Kruh o vymyšlené nebo anonymizované situaci ze třídy: co se stalo, kdo to odnesl, co to napraví (nikdo nemusí mluvit o vlastní chybě)")
        t['pokrok'][2]="Navrhne a udělá konkrétní nápravu, ne jen slova."
        t['pozn']=((t.get('pozn') or '')+" Vodítka pokroku se pozorují ve scénkách, ne na skutečném osobním selhání.").strip()
    if i==107:
        t['aktivity']+= ["Pozornost jako zboží: jak aplikace vydělávají (reklama, data) a proč jsou zdarma",
                         "Pokus: telefon na lavici, nebo v tašce? Děti porovnají, jak se jim daří soustředit na úlohu, a výsledky zakreslí (kdo telefon nemá, pracuje s modelovou situací)"]
        t['reflexe']="Před a po: během projektu sleduje, kolikrát sáhne po mobilu a co tomu předcházelo. Na konci porovná."
        t['pokrok'][1]="3. tr.: Vybere konkrétní strategii proti „ještě jednomu videu“, do konce projektu ji zkouší a pak ji vyhodnotí."
        addi(t,{"t":"E-Bezpečí (Univerzita Palackého): bezpečný internet pro děti, materiály pro školy","u":"https://www.e-bezpeci.cz"})
    if i==122:
        setp(t,"Rodinný nákupní košík","Nákupní košík v čase: kolik stál stejný nákup dřív a dnes podle dat ČSÚ (bez údajů z rodin). Co je inflace")
        addi(t,{"t":"ČSÚ: inflace a spotřebitelské ceny","u":"https://csu.gov.cz/inflace-spotrebitelske-ceny"})
    if i==124:
        t['anotace']="Jak bude vypadat svět za 30 let? Naučíme se, jak se dělají předpovědi a proč se pletou, a vytvoříme scénáře pro svět a Česko: jak se změní příroda, společnost, rodiny a práce. Budeme pracovat se skutečnými daty a předpověďmi. Napíšeme dopis sobě do budoucnosti."
        setp(t,"Tři scénáře pro naši čtvrť","Tři scénáře pro svět nebo Česko v roce 2056 (dobrý, špatný, nejpravděpodobnější) v jedné oblasti: klima a příroda, populace, práce, technologie")
        setp(t,"Rozhovor s babičkou","Rozhovor se starším člověkem (prarodič, soused, host): co si myslel o budoucnosti, když byl malý, a co se z toho splnilo")
        setp(t,"Výstava „svět 2056“","Výstava „svět 2056“ se scénáři a daty, o které se opírají")
        t['aktivity']+= ["Demografie v datech: jak se podle projekce ČSÚ změní počet dětí, lidí v práci a seniorů a co to znamená pro školy, práci a péči",
                         "Příroda za 30 let: proč předpovědi klimatu a ekosystémů pracují s více variantami a na čem závisí, která nastane"]
        t['pokrok'][0]="2. tr.: Rozliší předpověď, scénář a spekulaci a ke změně ve světě nebo v Česku vymyslí aspoň tři možné vývoje."
        t['pozn']="Odlišit od tématu 52 Město budoucnosti: tady jde o předpovědi, přírodu a společnost (ekologie, sociologie, demografie); naše čtvrť, architektura a měřítko patří do 52."
        Z[:]=[s for s in Z if 'PTU-000-000-ZV5-001' not in s]
        addi(t,{"t":"ČSÚ: projekce obyvatelstva do roku 2100 – počet seniorů výrazně vzroste","u":"https://csu.gov.cz/csu/czso/pocet-senioru-v-pristich-desetiletich-vyrazne-vzroste"})
    if i==152:
        t['anotace']="Jak by měla vypadat naše čtvrť za 30 let? Budeme ji zkoumat očima architektů: měřit, kreslit plánky v měřítku, rýsovat a stavět model. Zjistíme, komu by se v takové čtvrti žilo dobře a komu ne."
        setp(t,"Model čtvrti za 30 let","Model čtvrti za 30 let v jednotném měřítku (karton, lego, digitálně): přepočet skutečných rozměrů na model")
        t['aktivity']+= ["Měříme a rýsujeme: zaměříme kus ulice nebo školního dvora (krokováním, pásmem), nakreslíme plánek v měřítku a narýsujeme půdorys",
                         "Jak pracuje architekt: návštěva CAMP (Centrum architektury a městského plánování) nebo program o architektuře pro školy"]
        t['pokrok']+= ["2. tr.: Nakreslí plánek místa v měřítku a podle něj postaví model.",
                       "3. tr.: Narýsuje půdorys v měřítku a správně přepočítá rozměry mezi plánem a skutečností."]
        t['pozn']="Odlišit od tématu 24 Svět za 30 let: tady jde o architekturu, matematiku a rýsování v naší čtvrti; předpovědi, příroda a společnost patří do 24."
        addv(t,"8.2.1.3")
        Z.append("RVP – Matematika: konstrukce geometrických útvarů podle zadaných parametrů (2. trojročí) [MAT-MAT-003-ZV5-008]")
        addi(t,{"t":"FA VUT: Srozumitelná architektura – metodika pro 1. stupeň ZŠ","u":"https://fa.vut.cz/projekt/srozumitelnaarchitektura/files/Metodika_ZS_1_final.pdf"},
               {"t":"FA VUT: Srozumitelná architektura – metodika pro 2. stupeň ZŠ","u":"https://fa.vut.cz/projekt/srozumitelnaarchitektura/files/Metodika_ZS2_FINAL.pdf"},
               {"t":"CAMP – Centrum architektury a městského plánování (programy, výstavy)","u":"https://www.praha.camp"})
    if i==131:
        t['dif3']="Neziskovky a sociální služby do hloubky, návštěva a dobrovolnická práce."
    if i==132:
        setp(t,"Čtení příběhů mladším","Čtení příběhů mladším nebo rodičům")
    if i==133:
        setp(t,"Efekt přihlížejícího","Efekt přihlížejícího: proč nikdo nepomůže, když přihlíží hodně lidí")
        setp(t,"Divadlo fórum o šikaně","Divadlo fórum o šikaně: scéna skončí špatně, diváci vstupují a hledají řešení; jen vymyšlené situace, kdo nechce hrát, může být divák nebo pozorovatel")
    if i==141:
        setp(t,"Návštěva útulku","Návštěva útulku nebo domova pro seniory (v útulku podle jeho pravidel, se zvířaty jen pod dohledem, pozor na alergie)")
        addi(t,{"t":"CNN Prima: projekt Mezi námi – děti a senioři společně tvoří","u":"https://cnn.iprima.cz/projekt-mezi-nami-deti-a-seniori-spolecne-tvori-a-kresli-srdicka-k-valentynu-19107"})
    if i==142:
        t['sezona']="L (výjezd koncem května, termín ověřit)"
        t['pozn']=((t.get('pozn') or '')+" Náklady pouti nesmí nikoho vyřadit: předem se domluvit se školou, jak podpořit rodiny, kterým by se cesta nevešla do rozpočtu.").strip()
    if i==153:
        setp(t,"Týmové výzvy venku","Týmové výzvy venku (lanové aktivity jen s proškoleným instruktorem, hry na spolupráci)")
        addi(t,{"t":"Google re:Work: co dělá tým úspěšným – psychologické bezpečí (Project Aristotle, anglicky)","u":"https://rework.withgoogle.com/intl/en/guides/understand-team-effectiveness"})
    if i==154:
        t['pozn']=((t.get('pozn') or '')+" Bezpečnost akce: u jídla označit alergeny, s horkou vodou pracuje dospělý, peníze vybírají děti jen pod dohledem; akci odsouhlasí vedení školy.").strip()
        addi(t,{"t":"JSNS: Kdo jiný? – žákovské projekty od nápadu po vyhodnocení","u":"https://www.jsns.cz/projekty/kdo-jiny"})
    if i==118:
        addi(t,{"t":"NASA: Beginner's Guide to Aeronautics – proč letadlo letí (anglicky)","u":"https://www.grc.nasa.gov/www/k-12/airplane/"})
    for l in Z:
        if '[' in l: assert l.split('[')[-1].rstrip(']') in kom, l
IDS={105,116,127,117,119,113,126,134,145,135,107,122,124,152,131,132,133,141,142,153,154,118}
seen=set()
for f in sorted(glob.glob('data/temata_sc[2367].json')):
    d=json.load(open(f))
    for t in d:
        if t['id'] in IDS and t.get('pol')==2: fix(t); seen.add(t['id'])
    json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
json.dump(z,open('data/znalosti_v3.json','w'),ensure_ascii=False,indent=1)
print('ok, chybi:',IDS-seen)
