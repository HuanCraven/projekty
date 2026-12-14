# Oseknutí bezpečnostních podrobností (rozhodnutí Matěje 14. 12. 2026): ponechat jen skryté a neintuitivní věci.
# Plus rozdělení složených aktivit u témat 1, 2, 3 (6–8 aktivit).
import json,glob
files=sorted(glob.glob('data/temata_sc[2367].json')); D={f:json.load(open(f)) for f in files}
T={t['cislo']:t for f in files for t in D[f] if t.get('pol')==2}
def rep(c,field,old,new,idx=None):
    t=T[c]
    if idx is None:
        assert old in t[field],(c,field,old); t[field]=t[field].replace(old,new)
    else:
        for i,a in enumerate(t['aktivity']):
            if old in a: t['aktivity'][i]=a.replace(old,new); return
        raise SystemExit((c,old))
def akt(c,old,new): rep(c,'aktivity',old,new,idx=True)

# 1 Otužování
rep(1,'dif1'," Bezpečnost hlídá dospělý, děti se učí poznat, kdy je toho dost."," Děti se učí poznat, kdy je toho dost.")
T[1]['aktivity']=[
 "Otužovací deník: každý den zapsat, co jsem dělal, jak dlouho a jak mi bylo předtím a potom (škála smajlíků nebo čísla)",
 "Postupný plán: vzduchové koupele, studená voda na ruce a nohy, sprcha",
 "Venkovní voda s otužilkyní nebo otužilcem, dobrovolně",
 "Co se děje v těle, když je zima: třes, husí kůže a proč nás zahřeje pohyb",
 "Pravidla otužování: děti je samy sepíšou a pověsí",
 "Návyk místo výkonu: každý si vybere malý denní úkol (chůze naboso po sněhu, studená voda na obličej) a sleduje, jak dlouho vydrží",
 "Závěrečná výzva a ohlédnutí: co mi pomáhalo, když se mi nechtělo, a jak to použiju i jinde (učení, ranní vstávání)"]
# 2 Galerie
T[2]['aktivity']=T[2]['aktivity'][:4]+[
 "Malá výstava ve škole s popisky od dětí",
 "Provázení výstavou pro rodiče nebo mladší: děti si připraví, co o vybraných dílech řeknou"]
# 3 Divadlo
T[3]['aktivity']=[
 "Herecké rozcvičky: práce s tělem, hlasem a prostorem, improvizace na jednoduché zadání",
 "Od zážitku ke scéně: krátký text o tom, co jsem zažil, převedeme do dialogu nebo pohybu",
 "Divadlo fórum: scéna, do které vstupují diváci a zkoušejí ji změnit",
 "Vstup do role a vystoupení z ní: na začátku zkoušky si „obléknu“ postavu, na konci ji setřesu z těla, řeknu své jméno a jednu věc, která patří mně, ne postavě",
 "Herecký deník: po zkoušce si zapíšu, co jsem v roli prožíval a v čem je mi postava podobná a v čem ne",
 "Postava na zdi: do obrysu postavy píšeme, co cítí uvnitř a co o ní říkají ostatní",
 "Dopis postavě a odpověď v roli",
 "Představení a kruh po něm: zvlášť o tom, co jsem prožíval, a zvlášť o tom, jak se nám hrálo; potom rozhovor s diváky"]
# 5 Mysl
rep(5,'pozn'," Výzkum na spolužácích: anonymní, se souhlasem, bez otázek na zdraví a rodinu, data zůstávají ve třídě.","")
# 6 Emoce – ponechat jen neintuitivní (rukopis, e-maily ve formuláři, co dělat se signálem)
T[6]['pozn']="Anonymita se snadno prolomí nechtěně: ručně psané odpovědi jen zaškrtávací (rukopis by prozradil autora), elektronický formulář bez přihlášení a bez sběru e-mailů. Když z anonymních odpovědí vyplyne, že je někomu zle, průvodce to obecně otevře v kruhu a připomene, na koho se obrátit."
akt(6," (bez jmen, bez otázek na konkrétní spolužáky a průvodce, každá odpověď nepovinná)","")
akt(6," (tak, aby nebylo vidět, kdo kam lepí)","")
# 10 Autoportrét
rep(10,'pozn'," Děti se navzájem nehodnotí: kamarád říká jen to, co na druhém oceňuje, s nálepkami se pracuje jen na vymyšlených postavách."," S nálepkami se pracuje jen na vymyšlených postavách.")
akt(10," (jen ve škole, fotky ne na web, každý souhlasí s vystavením)","")
akt(10," (nepovinné, dítě si samo vybere, co ukáže)","")
# 12 Velké otázky
rep(12,'pozn'," Ptát se na zvyky, ne na víru rodiny; dítě nemusí o své rodině sdílet nic. Rozhovor se zapisuje, nenahrává a nezveřejňuje, dotazovaný s ním souhlasí."," Ptát se na zvyky, ne na víru rodiny.")
akt(12,"; zápis (bez nahrávání) a porovnání s dneškem","; zápis a porovnání s dneškem")
# 13 Radost
T[13]['pozn']=("Deník tří dobrých věcí vychází ze cvičení Seligmana a kol. (2005). Replikace ukázala, že štěstí podobně zvedá i obyčejné vzpomínání na dobré věci a že účinek na depresi je skromnější, než se původně uvádělo. Je to příjemný zvyk, ne terapie. "
 "Pokus s dáváním je dobrovolný a výsledek „mně víc radosti udělalo nechat si to“ je v pořádku. Ve výzkumu dávala batolata (20 dětí) pamlsky loutce a jejich radost hodnotili dospělí z videa. Náš pokus je ukázka, ne opakování výzkumu. U dospělých replikace účinek dávání potvrzují, ale bývá menší (Aknin a kol. 2020). "
 "Tajný kamarád: dvojice určí průvodce tak, aby každé dítě někoho mělo a nikdo nezůstal bez radosti. Lze napojit na jarmarky a kavárny, které škola už dělá.")
akt(13," (spánek neměníme, jen si ho zapíšeme)","")
# 14 Tělo v proměně – ponechat neintuitivní
T[14]['pozn']="Jádrem tématu je menstruační cyklus, kluci se v něm mají vyznat a vědět, jak se chovat; jejich vlastní dospívání má kratší blok. Od 1. 1. 2026 musí mít školní toalety, které užívají žákyně starší 9 let, menstruační potřeby; děti můžou zmapovat, jak to funguje u nás. Odkazy v inspiraci jsou podklady pro průvodce, ne pro děti (obsahují i témata pro starší)."
akt(14,"; i tady platí nekomentovat a nevtipkovat","")
akt(14,". Pracujeme jen s grafy, nikdy s výškou či váhou dětí ze třídy",". Pracujeme jen s grafy, ne s výškou či váhou dětí ze třídy")
akt(14,", průvodce je předem projde, vytřídí posměšné a osobní a odpoví na ně",", průvodce je předem projde a odpoví na ně")
akt(14,". Žádné otázky na vlastní tělo nebo menstruaci, dívčí toalety mapují holky nebo průvodkyně","")
rep(14,'dif2',"Věcný jazyk, prostor pro anonymní otázky (anonymní lístky píšou všichni, případně je průvodce přepíše, aby nešlo poznat písmo), nikdy se neptat, kdo už menstruuje; spolupráce s rodiči (informovat je předem).","Anonymní lístky píšou všichni, případně je průvodce přepíše, aby nešlo poznat písmo; nikdy se neptat, kdo už menstruuje.")
# 17
akt(17,"; pracujeme se znaky vlastními nebo spolužáků, ne s rodiči, a kdo nechce, nemusí","; pracujeme se znaky vlastními nebo spolužáků, ne s rodiči (ne každé dítě je s rodiči příbuzné)")
# 29 Komu patří ulice
T[29]['pozn']="Děti nedělají údržbu za školu a nejde ani o kurz řemesla (to je téma Vyrobeno vlastníma rukama z 1. pololetí): samy vybírají, co a proč upraví, a hlavním obsahem je, jak funguje péče o veřejný prostor a kdo o něm rozhoduje. Odvoz pytlů domluvit předem s městskou částí."
akt(29,"; fotky míst (bez lidí) a značky do mapy","; fotky míst a značky do mapy")
akt(29,"; na fotkách žádní lidé ani SPZ, podněty bývají veřejné","; podněty bývají veřejné, proto na fotkách nejsou lidé ani SPZ")
akt(29," s písemným souhlasem vlastníka a pod vedením dospělého"," se souhlasem vlastníka")
akt(29," (jen s partnerem, který opravny pořádá, a se souhlasem vedení; elektrospotřebiče na 230 V děti neopravují)"," (s partnerem, který opravny pořádá)")
# 33
akt(33,"; jen vymyšlené situace, kdo nechce hrát, může být divák nebo pozorovatel","; jen vymyšlené situace, ne skutečné případy ze třídy")
# 34
akt(34," bez jmen a tak, aby nešlo poznat, o koho jde,"," tak, aby nešlo poznat, o koho jde,")
# 37
akt(37," (vycházka a krátký text ke každému kameni, citlivě a přiměřeně věku)"," (vycházka a krátký text ke každému kameni)")
# 38 Hra na diktaturu – jen to, co se ve Třetí vlně pokazilo
T[38]['pozn']="Studentské volby JSNS jsou určené pro žáky od 15 let. Pro nás jsou inspirací, ne hotovým programem. Hra na diktaturu: pevný konec, který se neprodlužuje; žádná vazba na hodnocení, žádné donášení a odměny za ně, nedělit děti podle skutečných znaků; kdo nechce, je pozorovatel. Pozor na děti s vlastní zkušeností s režimem nebo válkou. Varováním je pokus Třetí vlna (1967) se studenty střední školy, který se podle pozdějšího popisu učitele vymkl kontrole, když ho prodloužil, vázal na známky a nechal studenty donášet."
# 39
rep(39,'pozn',"; plakáty o konkrétních režimech s dětmi nezveřejňovat na webu.",".")
# 41
akt(41," (v útulku podle jeho pravidel, se zvířaty jen pod dohledem, pozor na alergie)","")
# 42
rep(42,'pozn'," Bezpečnost výjezdu: souhlas rodičů, zdravotní omezení dětí, dostatečný doprovod, lékárnička, prevence klíšťat.","")
# 45
rep(45,'pozn',"Plakáty a videa s dětmi jen se souhlasem se zveřejněním; na sítě jen přes účet školy (dítě do 15 let samo souhlas ke službám nedává). ","")
akt(45,"; se souhlasem ředitele, mimo předvolební období, s informováním rodičů, ideálně","; mimo předvolební období, ideálně")
# 46
akt(46," křídou nebo jinými odstranitelnými materiály se souhlasem vlastníka plochy"," jen odstranitelnými materiály a se souhlasem vlastníka plochy, jinak jde o sprejerství")
akt(46," (se souhlasem)","")
# 48
akt(48,"; jen čárkovací arch, kolemjdoucí nefotíme ani netočíme, stanoviště mimo vozovku a s dospělým","; jen čárkovací arch, kolemjdoucí nefotíme ani netočíme")
# 49 Ostrov
T[49]['pozn']="Školní pravidla neměníme, to dělá školní parlament; téma pracuje s vymyšleným ostrovem a s dohodou jen pro skupinu na dobu projektu. Pravidla dohody: žádné kolektivní tresty ani veřejné evidování jmen (tabule hanby, body ztracené před všemi); děti nevykonávají sankce na dětech, napravení se domlouvá s průvodcem; pravidlo ani sankce nesmí mířit na konkrétní dítě. Průvodce má právo veta."
akt(49,". Krize hrají postavy z karet nebo průvodce, nikdy skutečné dítě",". Krize hrají postavy z karet nebo průvodce, ne skutečné dítě")
# 54
rep(54,'pozn'," Bezpečnost: u jídla označit alergeny, s horkou vodou pracuje dospělý, u stanovišť pro mladší děti je dozor dospělého. Pokud má akce vstupné nebo prodej, peníze vybírají děti jen pod dohledem a hotovost přebírá a uschovává dospělý. Akci odsouhlasí vedení školy. Fotky a jména dětí na pozvánkách, v propagaci a z průběhu slavnosti jen se souhlasem zákonných zástupců se zveřejněním; na sítě jen přes účet školy.","")
for f in files: json.dump(D[f],open(f,'w'),ensure_ascii=False,indent=1)
print('ok')
