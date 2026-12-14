# 50 Tým snů: věda o skupinách (Ringelmann, Lewin–Lippitt–White, Tuckman) a delší anotace (Matěj: téma je zanedbané)
import json
kom=json.load(open('/home/claude/rvp/kom.json'))
f='data/temata_sc7.json'; d=json.load(open(f)); t=[x for x in d if x.get('pol')==2 and x['cislo']==50][0]
t['anotace']=("Jak funguje dobrý tým a jaký je dobrý vedoucí? Venku budeme plnit týmové výzvy, střídat role a zkoumat, co se v týmu děje, podobně jako psychologové. "
 "Přetahováním lana změříme, jestli ve skupině táhne každý naplno, vyzkoušíme si tři různé způsoby vedení a budeme sledovat, jak se náš tým během projektu mění – od oťukávání přes hádky až po chvíli, kdy to začne fungovat. "
 "Na konci nás čeká velká výzva, kterou zvládneme jen společně.")
t['aktivity']=[
 "Týmové výzvy venku a role v týmu (kdo vede, kdo hlídá čas, kdo povzbuzuje), v polovině se role vymění",
 "Táhne každý naplno? Přetahování lana nebo tah za lano se siloměrem jednotlivě a ve skupině (Ringelmannův pokus z roku 1913) a co s tím dělat",
 "Tři způsoby vedení: stejný úkol s vedoucím, který rozhoduje sám, s vedoucím, který rozhoduje se skupinou, a bez vedení (podle pokusu Lewina, Lippitta a Whitea s desetiletými kluky, 1939)",
 "Křivka týmu: kdy se dařilo a kdy jsme se hádali, porovnaná s fázemi skupiny podle Tuckmana (oťukávání, bouře, dohoda, výkon)",
 "Závěrečná velká výzva a ohlédnutí",
 "Pozorovatel: jeden člen týmu sleduje spolupráci a dává zpětnou vazbu",
 "Jaký je dobrý vedoucí: rozhovor s trenérem nebo vedoucím oddílu",
 "Psychologické bezpečí: podle výzkumu Googlu v dospělých pracovních týmech je nejdůležitější, aby se nikdo nebál zeptat nebo přiznat chybu; platí to i u nás?",
 "Hry Prázdninové školy Lipnice"]
t['jadro']=5
t['otazka']="Co dělá z party dobrý tým a jak ho vést?"
t['dif2']="Role a jejich střídání, pokus s lanem, tři způsoby vedení, zpětná vazba."
t['dif3']="Vedení a motivace, pokusy o skupinách a co z nich plyne, fáze týmu, pozorování týmu a reflexe vlastní role."
t['pokrok']=["1. tr.: Převezme úkol, dotáhne ho a řekne, co umí jiný člen týmu.",
 "2. tr.: Domluví se, kdo co udělá, vyzkouší jinou roli a z pokusu s lanem nebo se způsoby vedení řekne, co týmu pomáhá.",
 "3. tr.: Řekne, která role mu vyhovuje a proč, a popíše, v jaké fázi je jeho tým a co by mu pomohlo dál."]
t['pozn']="Ringelmannův pokus se dá zopakovat s lanem a siloměrem nebo osobní váhou; pozdější pokusy ukázaly, že část poklesu je ztráta koordinace a část menší snaha („sociální lenošení“). Tuckmanovy fáze jsou model z přehledu studií, ne zákon: ne každá skupina projde bouří."
t['inspirace']=t['inspirace']+[
 {"t":"Ingham a kol. (1974): The Ringelmann Effect – zopakování pokusu s lanem (PDF, anglicky)","u":"https://is.muni.cz/el/phil/jaro2020/PSX_512/um/Ingham_et_al_1974_Ringelmann_effect.pdf"},
 {"t":"Tuckman: Developmental sequence in small groups (1965) – autorův komentář ke klasické studii (PDF, anglicky)","u":"https://garfield.library.upenn.edu/classics1984/A1984TD25600001.pdf"},
 {"t":"Shrnutí pokusu Lewina, Lippitta a Whitea se třemi styly vedení (PDF, anglicky)","u":"https://faculty.fiu.edu/~brownj/Abstracts/Leadership_Styles.pdf"}]
json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
z=json.load(open('data/znalosti_v3.json')); c="CAS-VKO-001-ZV9-001"; assert c in kom
line=f"RVP – Výchova k občanství: společenské role [{c}]"
if line not in z['150']['znalosti']: z['150']['znalosti'].append(line)
json.dump(z,open('data/znalosti_v3.json','w'),ensure_ascii=False,indent=1); print('ok')

# --- Zapracování nezávislé kontroly (spouští se jako druhý krok) ---
def kontrola():
    d=json.load(open(f)); t=[x for x in d if x.get('pol')==2 and x['cislo']==50][0]
    A=t['aktivity']
    A[1]="Táhne každý naplno? Tah za lano jednotlivě a ve skupině měřený závěsnou váhou (Ringelmannův pokus, vydaný 1913) a co s tím dělat"
    A[2]="Tři způsoby vedení: stejný úkol s vedoucím, který rozhoduje sám (hraje ho průvodce), s vedoucím, který rozhoduje se skupinou, a s vedoucím, který do ničeho nezasahuje (podle pokusu Lewina, Lippitta a Whitea s desetiletými kluky)"
    A[3]="Křivka týmu: každý den zapíšeme, kdy se dařilo a kdy jsme se hádali, a na konci ji porovnáme s fázemi skupiny podle Tuckmana (oťukávání, bouře, dohoda, výkon, rozchod)"
    A[5]="Pozorovatel: jeden člen týmu sleduje spolupráci a dává zpětnou vazbu na situace, ne na osoby"
    A[7]="Psychologické bezpečí: podle výzkumu Googlu ve 180 jeho pracovních týmech bylo nejdůležitější, aby se nikdo nebál zeptat, přiznat chybu nebo říct nápad; platí to i u nás?"
    t['anotace']=t['anotace'].replace("Přetahováním lana změříme","Tahem za lano změříme")
    t['pozn']=("Ringelmann pokusy dělal už v 80. letech 19. století; pozdější zopakování ukázalo, že část poklesu je ztráta koordinace a část menší snaha („sociální lenošení“). "
      "Školní siloměr na tah skupiny nestačí – hodí se digitální závěsná váha do 200–300 kg ukotvená ke stromu nebo sloupu; výsledky jednotlivců se nečtou nahlas, porovnává se součet jednotlivců se skupinou. "
      "V pokusu Lewina, Lippitta a Whitea udělaly nejvíc práce skupiny se samovládným vedoucím, ale bylo v nich napětí; s demokratickým vedoucím měly nejvíc nápadů a chuti do práce; bez zasahování dopadly nejhůř. "
      "Tuckmanovy fáze jsou model z přehledu studií, ne zákon: ne každá skupina za čtyři dny projde bouří.")
    t['inspirace'].append({"t":"Kravitz a Martin (1986): Ringelmann Rediscovered – co Ringelmann skutečně zjistil (anglicky)","u":"https://mason.gmu.edu/~dkravitz/Pubs/JPSPv50p936.htm"})
    json.dump(d,open(f,'w'),ensure_ascii=False,indent=1); print('kontrola ok')
import sys
if len(sys.argv)>1 and sys.argv[1]=='kontrola': kontrola()
