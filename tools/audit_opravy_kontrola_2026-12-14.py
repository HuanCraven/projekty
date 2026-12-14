# Opravy po nezavisle kontrole auditu + nazvy 41 a 12 (rozhodnuti Mateje 14. 12. 2026)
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
def dropv(t,c): t['vedlejsi']=[v for v in t['vedlejsi'] if not v.startswith(c+' ')]
def pozn(t,s): t['pozn']=((t.get('pozn') or '')+' '+s).strip()
def fix(t):
    i=t['id']; Z=z[str(i)]['znalosti']
    if i==113: t['pokrok']=[p.replace("zařadí do týdne","zařadí do dne") for p in t['pokrok']]
    if i==116:
        t['pokrok'].insert(0,"Na vlastním pokusu vysvětlí jedno zkreslení (ukotvení, potvrzovací zkreslení) a přizná situaci, kdy se týká i jeho.")
        t['pozn']="Navazuje na téma Jak funguje mysl (5) a připravuje na téma Propaganda a cenzura (56)."
    if i==145:
        setp(t,"Kde končí kampaň","Kde končí kampaň a začíná manipulace (navazuje na témata Mozek nás klame (16) a Propaganda a cenzura (56))")
        t['pokrok'][1]="3. tr.: Zvolí formu a kanál podle publika a vysvětlí, podle jakých signálů sítě obecně řadí příspěvky (reakce, sdílení, doba sledování)."
        pozn(t,"Plakáty a videa s dětmi jen se souhlasem se zveřejněním; na sítě jen přes účet školy (dítě do 15 let samo souhlas ke službám nedává).")
    if i==131:
        t['pokrok'][2]="3. tr.: Rozliší, kdy pomoc zvládne sám a kdy je lepší zprostředkovat odbornou pomoc, a vysvětlí proč."
        setp(t,"Den v životě","Den v životě sociálního pracovníka nebo dobrovolníka: návštěva nebo rozhovor (u 3. trojročí i stínování na jedno dopoledne po domluvě s organizací, bez kontaktu s klienty a jejich údaji)")
    if i==119:
        t['pokrok'][2]="3. tr.: Zorientuje se na své ose „mocnin deseti“ v řádech velikostí i času a vysvětlí, jak vědci měří to, co nevidí."
    if i==153:
        t['aktivity'].append("Co dělá tým úspěšným: výzkum Googlu u dospělých pracovních týmů ukázal jako nejdůležitější „psychologické bezpečí“ – nikdo se nebojí zeptat nebo přiznat chybu; zkusíme, jestli to platí i u nás, a domluvíme se, jak ho v týmu podpořit")
    if i==124:
        dropv(t,"7.1.1.1"); addv(t,"6.3.2.1")
        t['anotace']=t['anotace'].replace("jak se změní příroda, společnost, rodiny a práce","jak se změní příroda, společnost a práce")
        setp(t,"Rozhovor se starším","Rozhovor se starším člověkem (někdo z rodiny nebo host ve škole): co si myslel o budoucnosti, když byl malý, a co se z toho splnilo")
        setp(t,"Demografie v datech","Demografie v datech: jak se podle projekce ČSÚ změní počet dětí, lidí v práci a seniorů a co to znamená pro školy, práci a péči; projekce má nízkou, střední a vysokou variantu – rozdíl mezi předpovědí a scénářem")
        setp(t,"Příroda za 30 let","Příroda za 30 let: proč předpovědi klimatu a ekosystémů pracují s několika scénáři a na čem záleží, který se naplní (teplota podle IPCC poroste do poloviny století ve všech scénářích, rozcházejí se hlavně potom)")
        t['inspirace'].append({"t":"IPCC AR6 WG1: hlavní zjištění o klimatu a scénářích (anglicky)","u":"https://www.ipcc.ch/report/ar6/wg1/resources/spm-headline-statements"})
        Z+= ["RVP – Zeměpis: pohyb a struktura obyvatelstva (demografie) [GEO-GEO-002-ZV9-008]",
             "RVP – Udržitelné prostředí: klima, životní styl a společnost [PTU-000-000-ZV9-002]",
             "RVP – Člověk a jeho svět: člověk, společnost a příroda se navzájem ovlivňují (2. trojročí) [CJS-CJS-001-ZV5-003]",
             "RVP – Člověk a jeho svět: jak lidé žili dříve a jak žijí dnes (rozhovor, 2. trojročí) [CJS-CJS-003-ZV5-013]"]
    if i==152:
        t['nazev']="Město budoucnosti: naše čtvrť očima architektů"
        dropv(t,"2.3.4.2"); dropv(t,"6.3.2.1"); addv(t,"8.2.1.1")
        t['pokrok']=["1. tr.: Změří krokováním kus dvora a nakreslí jednoduchý plánek.",
                     "Popíše, co se mu ve čtvrti líbí a co ne, a podle toho vytvoří vizi.",
                     "2. tr.: Z mapy pocitů a procházky pojmenuje, čeho se v budoucnosti čtvrti obává a co mu dává naději.",
                     "2. tr.: Nakreslí plánek místa v měřítku a podle něj postaví model.",
                     "3. tr.: Pojmenuje, které hodnoty utvářely jeho návrh, a nespokojenost z procházky převede na konkrétní pozitivní vizi.",
                     "3. tr.: Narýsuje půdorys v měřítku a správně přepočítá rozměry mezi plánem a skutečností."]
        setp(t,"Model čtvrti za 30 let","Model čtvrti za 30 let (karton, lego, digitálně); ve 2. a 3. trojročí v jednotném měřítku s přepočtem skutečných rozměrů")
        setp(t,"Jak pracuje architekt","Jak pracuje architekt: návštěva CAMP (Karlín, výprava na půl dne) nebo program o architektuře pro školy")
        for x in t['inspirace']:
            if 'Metodika_ZS_1' in x['u']: x['t']="FA VUT: Srozumitelná architektura – vnímání a proměna prostoru třídy, metodika pro 1. stupeň (1,5–3 h)"
            if 'Metodika_ZS2' in x['u']: x['t']="FA VUT: Srozumitelná architektura – vnímání a proměna prostoru třídy, metodika pro 2. stupeň (1,5–3 h)"
    if i==105:
        t['anotace']=t['anotace'].replace("co mysli pomáhá a co ji ruší (spánek, únava, hlad, rušení)","co mysli pomáhá (spánek, odpočinek, jídlo) a co jí škodí (únava, hlad, vyrušování)")
        setp(t,"Jak se učit podle psychologie","Jak se učit podle psychologie: první den se naučíme sadu slov; část si v dalších dnech vybavujeme zpaměti, část jen znovu čteme. Čtvrtý den porovnáme, co si pamatujeme (vybavování vyhrává až s odstupem, ne hned)")
        setp(t,"Spánek a paměť","Spánek a paměť: co se v noci děje s tím, co jsme se přes den naučili, a proč se před testem nevyplácí ponocovat (spánek neměníme, jen o něm mluvíme)")
        setp(t,"Jak mysl ovlivňují","Jak mysl ovlivňují emoce, spánek a hlad: soukromý deník a hledání souvislostí (sdílí se jen to, co dítě chce)")
        t['reflexe']="Druhý den si vybere jeden poznatek o mysli, do konce projektu ho zkouší při učení a poslední den zapíše, jestli pomohl."
        pozn(t,"Výzkum na spolužácích: anonymní, se souhlasem, bez otázek na zdraví a rodinu, data zůstávají ve třídě.")
    if i==107:
        setp(t,"Pokus: telefon na lavici","Pokus: telefon na lavici, nebo v tašce? Vyzkoušíme, jestli nás telefon na dosah ruší (výzkumy se v tom neshodují), a výsledky zakreslíme; kdo telefon nemá, pracuje s modelovou situací")
        for x in t['inspirace']:
            if 'e-bezpeci' in x['u']: x['t']="E-Bezpečí (Univerzita Palackého): bezpečný internet pro děti, materiály pro školy (hlavně kyberbezpečnost)"
    if i==126:
        setp(t,"Rozhovor s odborníkem","Rozhovor s odborníkem: dítě připraví otázky a napíše e-mail, který odejde přes průvodce nebo s průvodcem v kopii; setkání je ve škole nebo za přítomnosti dospělého")
    if i==141:
        t['nazev']="Kdo se postará o ty, kdo to sami nezvládnou? Zvířata a lidé kolem nás"
        setp(t,"Mapa potřeb","Mapa potřeb v okolí školy: park, útulek, domov pro seniory (mapujeme místa a organizace, ne konkrétní sousedy)")
        setp(t,"Úklid parku","Úklid parku v rukavicích (na jehly ani sklo nesahat, zavolat dospělého) a péče o zvířata v okolí (na cizí a divoká zvířata nesahat)")
    if i==112:
        t['nazev']="Velké otázky: mýty, víra a svátky"
    if i==117:
        setp(t,"Dědičnost:","Dědičnost: které znaky si předáváme (jazyk do ruličky, ušní lalůčky) a proč to není tak jednoduché; pracujeme se znaky vlastními nebo spolužáků, ne s rodiči, a kdo nechce, nemusí")
        t['pokrok'][1]=t['pokrok'][1].replace("výsledky her na přírodní výběr","výsledky her Maskování a Zobáky")
    if i==122:
        setp(t,"Nákupní košík v čase","Nákupní košík v čase: kolik stál stejný nákup před deseti lety a dnes podle průměrných cen ČSÚ (nezjišťujeme, kolik utrácejí rodiny). Co je inflace")
        for x in t['inspirace']:
            if 'inflace-spotrebitelske-ceny' in x['u']: x.update(t="ČSÚ: průměrné ceny vybraných potravin – časové řady",u="https://csu.gov.cz/produkty/setreni-prumernych-cen-vybranych-vyrobku-potravinarske-vyrobky-casove-rady")
    if i==134:
        setp(t,"Test publicity","Test publicity a odstupu: bylo by mi příjemné, kdyby se o mém rozhodnutí dozvěděli všichni? Jak se na něj budu dívat za rok? Zkoušíme na dilematech")
    if i==135:
        setp(t,"Kruh o vymyšlené","Kruh o vymyšlené situaci nebo skutečné, upravené tak, aby nešlo poznat, o koho jde: co se stalo, kdo to odnesl, co to napraví (nikdo nemusí mluvit o vlastní chybě)")
    if i==142:
        pozn(t,"Projektové dny slouží k přípravě, samotná pouť je samostatný výjezd. Bezpečnost výjezdu: souhlas rodičů, zdravotní omezení dětí, dostatečný doprovod, lékárnička, prevence klíšťat.")
    if i==154:
        pozn(t,"Pozvánky a propagace s dětmi jen se souhlasem se zveřejněním, na sítě přes účet školy. U projektu Kdo jiný? ověřit, zda běží aktuální ročník.")
    for l in Z:
        if '[' in l: assert l.split('[')[-1].rstrip(']') in kom, l
IDS={113,116,145,131,119,153,124,152,105,107,126,141,112,117,122,134,135,142,154}; seen=set()
for f in sorted(glob.glob('data/temata_sc[2367].json')):
    d=json.load(open(f))
    for t in d:
        if t['id'] in IDS and t.get('pol')==2: fix(t); seen.add(t['id'])
    json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
json.dump(z,open('data/znalosti_v3.json','w'),ensure_ascii=False,indent=1)
print('ok, chybi:',IDS-seen)
