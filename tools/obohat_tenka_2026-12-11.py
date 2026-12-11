import json,glob
REPO='/tmp/repo/projekty'
K=json.load(open(f'{REPO}/data/kameny.json'))
E={
119:dict(a=["Odhad měřítek: seřadit karty od viru přes mravence a člověka po Zemi a galaxii, pak ověřit v interaktivním „The Scale of the Universe“ a zjistit, kde jsme se nejvíc spletli",
            "Mikroskop z mobilu: kapka vody na čočce fotoaparátu jako lupa, vlastní fotky „neviditelného“ ze školy"],
     v=["8.2.1.3","1.1.2.7"],
     i=[{"t":"The Scale of the Universe 2 (interaktivní měřítko od kvarku po vesmír)","u":"https://htwins.net/scale2/"}]),
121:dict(a=["Strom předchůdců: vybrat jednu dnešní věc (telefon, kolo, lék) a dohledat, na jakých objevech stojí",
            "Ztracené vědění: co lidé uměli a zapomněli (např. římský beton) a vlastní časová schránka s tím, co chceme předat dalším ročníkům"],
     v=["1.2.2.5","2.3.3.6"],
     i=[{"t":"Národní technické muzeum: vzdělávací programy pro školy","u":"https://www.ntm.cz/en/educational-and-training-programmes"}]),
156:dict(a=["Propaganda dnes: stejnými otázkami (kdo mluví, komu, jakou emoci vyvolává, co zamlčí) rozebrat reklamy a příspěvky ze sítí",
            "Zakázané knihy: proč režim zakazoval konkrétní autory a jak lidé knihy přesto šířili (samizdat, exil)"],
     v=["2.1.2.2","7.2.1.1"],
     i=[{"t":"Libri prohibiti: knihovna samizdatové a exilové literatury","u":"https://www.libpro.cz"}]),
162:dict(a=["Odkud je ten obrázek: zpětné vyhledávání obrázku a hledání původního zdroje (ukázka s průvodcem)",
            "Dvě pravdy a jedna lež: tým dostane tři zprávy, jedna je vymyšlená, a hledá důkazy, která to je"],
     v=["2.1.2.2","8.2.4.1"],
     i=[{"t":"Zvol si info: workshopy a materiály k mediální gramotnosti","u":"https://zvolsi.info/"},
        {"t":"News Literacy Project: Checkology (lekce ověřování zpráv, anglicky)","u":"https://get.checkology.org"}]),
110:dict(a=["Autoportrét bez tváře: zátiší z věcí, které mě vystihují, nakreslené nebo nafocené",
            "Já dřív a teď: porovnat vlastní kresbu nebo fotku z dřívějška s dneškem a popsat, co se změnilo a co zůstalo"],
     v=["3.2.1.3","1.1.2.9"],
     i=[{"t":"SNG: metodický list Portrét a autoportrét ve výtvarném umění (slovensky, pro 2. stupeň)","u":"https://webumenia.sk/storage/uploads/Edu.SNG/Metodicke%20listy/metodicky_list_SNG_portret.pdf"}]),
130:dict(a=["Měření ve škole: týden sledovat spotřebu elektřiny nebo vyhozené jídlo (vážení zbytků po domluvě s jídelnou) a výsledky zakreslit do grafu",
            "Rozhovor se školníkem nebo vedoucí jídelny: co škola už dělá a kde by se dalo ušetřit"],
     v=["8.2.1.5","7.2.3.1"], i=[]),
131:dict(a=["Den v životě sociálního pracovníka nebo dobrovolníka: rozhovor nebo krátká stáž po domluvě s organizací",
            "Sbírka nebo výroba podle toho, co organizace skutečně potřebuje (zjistit předem, ne odhadovat)"],
     v=["5.1.1.1","6.2.2.2"],
     i=[{"t":"HESTIA: dobrovolnictví a programy pro mladé","u":"https://www.hest.cz"}]),
132:dict(a=["Dramatizace jedné kapitoly: děti zahrají scénu a publikum hlasuje, jak má příběh pokračovat",
            "Vlastní knížka: ilustrace a vazba vlastního příběhu s větvením"],
     v=["1.1.2.9","5.3.1.3"],
     i=[{"t":"Twine: nástroj na psaní příběhů s větvením (pro průvodce, anglicky)","u":"https://twinery.org"}]),
133:dict(a=["Pět způsobů, jak zasáhnout bezpečně: ozvat se, odvést pozornost, zavolat dospělého, zapamatovat si, co se stalo, a podpořit oběť potom",
            "Na koho se obrátit: mapa důvěryhodných dospělých ve škole a Linka bezpečí"],
     v=["4.2.2.4","5.3.2.2"],
     i=[{"t":"Linka bezpečí: pomoc pro děti a materiály pro školy","u":"https://www.linkabezpeci.cz"}]),
135:dict(a=["Chyby, které pomohly: objevy, které vznikly omylem, a chyby, které někdo musel napravit",
            "Deník chyb: týden si zapisuju jednu chybu a co jsem se z ní naučil"],
     v=["4.2.3.3","5.1.1.7"],
     i=[{"t":"Restorative Justice Council: co je restorativní přístup (anglicky)","u":"https://restorativejustice.org.uk/what-restorative-justice"}]),
136:dict(a=["Simulovaný soud: vymyšlený případ ze školního života s rolemi soudce, žalobce, obhajoby a svědků",
            "Ústavní soud: jak se brání práva z Listiny a jeden skutečný případ, o kterém soud rozhodoval"],
     v=["8.2.7.1","2.1.1.2"],
     i=[{"t":"Ústavní soud ČR","u":"https://www.usoud.cz"}]),
137:dict(a=["Kameny zmizelých v okolí školy: kdo tu bydlel a co se mu stalo (vycházka a krátký text ke každému kameni)",
            "Deník z doby okupace: čtení úryvků a rozhovor o tom, jak se žilo dětem"],
     v=["3.3.1.1","5.1.1.3"],
     i=[{"t":"Paměť národa: vzdělávací materiály","u":"https://www.pametnaroda.cz/cs/vzdelavani"},
        {"t":"Příběhy našich sousedů: rozhovory s pamětníky pro školy","u":"https://www.pribehynasichsousedu.cz"}]),
139:dict(a=["Práva dětí: která práva mají děti podle Úmluvy o právech dítěte a kde ve světě se nedodržují",
            "Host: člověk s handicapem nebo z organizace, která hájí rovná práva"],
     v=["5.1.1.1","6.2.2.1"],
     i=[{"t":"Amnesty International ČR: vzdělávání o lidských právech","u":"https://www.amnesty.cz/vzdelavani"}]),
143:dict(a=["Orientace v terénu: mapa a buzola, orientační hra v okolí školy jako příprava",
            "Bezpečnost výpravy: první pomoc, lékárnička a co dělat, když se někdo ztratí"],
     v=["8.2.3.4","8.2.6.4"],
     i=[{"t":"Český svaz orientačních sportů: orientační běh pro školy","u":"https://www.orientacnisporty.cz"}]),
144:dict(a=["Kdo o čem rozhoduje: rozhovor s vedením a školníkem (kolik co stojí, kdo musí souhlasit)",
            "Prototyp a zkušební týden: vyzkoušet nápad v malém, než se uskuteční"],
     v=["8.2.2.1","7.3.1.1"],
     i=[{"t":"Školní Pébéčko: participativní rozpočet pro ZŠ a SŠ (brožura)","u":"https://uploads-ssl.webflow.com/5a61da42ae3f8f00019b46bd/61d5820b29349000c2d92ae8_S%CC%8Ckolni%CC%81%20Pe%CC%81be%CC%81c%CC%8Cko%20broz%CC%8Cura%20pro%20mail_digital.pdf"}]),
146:dict(a=["Plakáty, které měnily dějiny: rozbor plakátů ze sametové revoluce nebo z kampaní za práva",
            "Umění pro jeden problém: skupiny vyberou problém ve škole nebo v okolí a navrhnou dílo, které na něj upozorní"],
     v=["1.1.2.9","7.2.1.1"],
     i=[{"t":"Kunsthalle Praha: programy pro školy","u":"https://www.kunsthallepraha.org/cs/skoly"}]),
148:dict(a=["Simulace zastupitelstva: děti projednají a odhlasují vymyšlený návrh podle pravidel jednání",
            "Kdo o čem rozhoduje: škola, městská část, magistrát, stát (třídění příkladů)"],
     v=["2.1.2.1","5.3.1.1"],
     i=[{"t":"Plánuj Jedničku: participativní rozpočet Prahy 1 (příklad postupu)","u":"https://www.planuj1.cz/participativni-rozpocty/"}]),
150:dict(a=["Výchozí volba: pokus se dvěma uspořádáními (např. ovoce na začátku řady) po domluvě s jídelnou",
            "Plakát, nebo šťouchnutí? Porovnat výzvu a úpravu prostředí na stejném problému"],
     v=["8.2.1.5","2.2.3.1"], i=[]),
161:dict(a=["Kolik to stojí: náklady, cena a zisk prototypu v jednoduché tabulce",
            "Když se nedaří: příběhy firem, které musely nápad změnit, a co z toho plyne",
            "Mini-trh: předobjednávky nebo prodej výrobku spolužákům a vyhodnocení zájmu"],
     v=["8.3.3.3","8.2.2.1"],
     i=[{"t":"UPOL: programy podnikavosti pro základní školy (Junior Achievement – Abeceda podnikání a další)","u":"https://centruminovacipdf.upol.cz/podnikavost/materialy/zakladni_skoly.pdf"}]),
147:dict(a=[],v=[],i=[{"t":"JSNS (Člověk v tísni): Kdo jiný?, týmové projekty žáků","u":"https://www.jsns.cz/projekty/kdo-jiny"}]),
149:dict(a=[],v=[],i=[{"t":"CEDU – Centrum pro demokratické učení","u":"https://www.cedu.cz"}]),
154:dict(a=[],v=[],i=[]),
}
done=set()
for f in sorted(glob.glob(f'{REPO}/data/temata_sc[2367].json')):
    d=json.load(open(f))
    for t in d:
        if t.get('pol')!=2: continue
        if t['id']==117:
            t['aktivity']=[ "Hra na přírodní výběr: děti jsou „ptáci“, kteří sbírají potravu (fazole, rýže) „zobákem“ z kolíčku, lžíce nebo pinzety. Kdo nasbírá dost, má v dalším kole „mláďata“. Když se změní potrava, sledujeme, které zobáky přibývají" if a.startswith('Souboj zobáků') else a for a in t['aktivity']]
        if t['id']==146:
            t['inspirace']=[x for x in t['inspirace'] if 'kunsthallepraha.org/en/for-schools' not in x['u']]
        if t['id'] not in E: continue
        e=E[t['id']]; done.add(t['id'])
        for a in e['a']:
            if a not in t['aktivity']: t['aktivity'].append(a)
        have={x.split()[0] for x in t['vedouci']+t['vedlejsi']}
        for code in e['v']:
            assert code in K,(t['id'],code)
            if code not in have: t['vedlejsi'].append(f"{code} {K[code]['n']}")
        us={x['u'] for x in t.get('inspirace',[])}
        t['inspirace']=t.get('inspirace',[])+[x for x in e['i'] if x['u'] not in us]
    json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
print('ok',sorted(set(E)-done))
