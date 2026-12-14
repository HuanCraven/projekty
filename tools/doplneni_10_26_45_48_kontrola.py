# Opravy po nezavisle kontrole doplneni 10, 26, 45, 48 (14. 12. 2026)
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
def fix(t):
    i=t['id']; Z=z[str(i)]['znalosti']
    if i==110:
        setp(t,"Zrcadlové já","Zrcadlové já (2. a 3. trojročí): obraz o sobě si skládáme i z toho, jak si myslíme, že nás vidí druzí (sociolog Charles Cooley, 1902); zkoumáme na postavách z příběhů a filmů")
        setp(t,"Nálepky a očekávání","Nálepky a očekávání (2. a 3. trojročí): jak nálepka („ten neposedný“, „ta šikovná“) mění chování i to, jak se člověk sám vidí; na vymyšlených postavách, ne na spolužácích; co s nálepkou, která mi nesedí")
        setp(t,"Co z nás dělá nás","Co nás utváří: povaha, se kterou se rodíme, zkušenosti i lidé kolem; každý si pro sebe nakreslí „co mě formovalo“, kresbu si nechá nebo odnese domů a nevystavuje se")
        setp(t,"Dvojice portrétů","Dvojice portrétů: jak se vidím já a co na mně oceňuje kamarád (dvojici si dítě vybere samo); rozhovor o rozdílech")
        t['pokrok'][-1]="3. tr.: Vysvětlí, jak názory druhých ovlivňují obraz o sobě, a odliší domněnku („myslím si, že si o mně myslí…“) od toho, co druzí skutečně řekli."
        t['pozn']="Zrcadlové já je jen část pravdy: s obrazem o sobě souvisí víc to, co si myslíme, že si o nás druzí myslí, než jejich skutečný názor – a ten odhad se se skutečností často rozchází, mimo jiné proto, že do druhých promítáme vlastní pohled na sebe. Roli hraje i vrozená povaha. Děti se navzájem nehodnotí: kamarád říká jen to, co na druhém oceňuje, s nálepkami se pracuje jen na vymyšlených postavách."
        dropv(t,"5.1.1.3"); addv(t,"5.1.1.2")
        Z+= ["RVP – Výchova k občanství: co nebo kdo má vliv na mě a na moje rozhodování [CAS-VKO-001-ZV9-004]",
             "RVP – Výchova k občanství: předsudky a stereotypy (nálepky) [CAS-VKO-001-ZV9-003]"]
    if i==126:
        setp(t,"Věda pro veřejnost v 19. století","Sběratelská horečka v 19. století: Britové sbírali kapradiny, mušle, motýly a minerály, kapradinové šílenství („pteridomanie“) zachvátilo celou společnost a některé druhy kvůli němu skoro vymizely; co z toho plyne pro naše sbírání")
        t['aktivity'].append("Vlastní vánoční přednáška: od roku 1825 pořádá Royal Institution v Londýně vánoční přednášky pro děti (nejslavnější, Chemickou historii svíčky, přednesl Michael Faraday); po jejím vzoru každý představí svůj objev s pokusem nebo exponátem")
        dropv(t,"2.3.3.4"); addv(t,"2.3.3.6")
        Z[:]=[s.replace(" (sbírky a věda v minulosti, 2. trojročí)"," (2. trojročí)") for s in Z]
        for x in t['inspirace']:
            if 'hvezdy-lev' in x['u']: x['t']="Prague City Tourism: Rudolf II. a rudolfínská Praha (zmínka o Kunstkomoře)"
            if 'rigb.org' in x['u']: x.update(t="Royal Institution: 200 let vánočních přednášek pro děti (anglicky)",u="https://www.rigb.org/explore-science/explore/blog/200-years-christmas-lectures")
        t['inspirace'].append({"t":"Royal Horticultural Society: pteridomanie, viktoriánská posedlost kapradinami (anglicky)","u":"https://collections.rhs.org.uk/view/353182"})
    if i==145:
        setp(t,"Kampaně z posledních voleb","Kampaně z posledních voleb (3. trojročí): rozbor plakátů, hesel a videí z komunálních voleb 2026 v Praze nebo Praze 6; vybíráme podle pevného pravidla (všechny strany, které se dostaly do zastupitelstva, nebo los) a u všech klademe stejné otázky: komu je určená, jakou emoci vyvolává, co slibuje a co v ní chybí, abychom se mohli rozhodnout. Strany nehodnotíme. Ve 2. trojročí jen rozbor formy (barvy, hesla, obrázky)")
        setp(t,"Host z politického života","Host z politického života: beseda o tom, jak se dělá kampaň a jak vypadá práce politika; se souhlasem ředitele, mimo předvolební období, s informováním rodičů, ideálně několik hostů z různých stran nebo host, který právě nekandiduje")
        t['pozn']=t['pozn'].replace("za nestrannost ručí ředitel","dodržování hlídá ředitel školy")
        t['inspirace']=[x for x in t['inspirace'] if 'echo24' not in x['u']]
        for x in t['inspirace']:
            if 'sv_2025_prirucka' in x['u']: x['t']="JSNS: Studentské volby 2025, sborník textů o volbách s lekcemi na konci (pro průvodce)"
            if 'aidetem' in x['u']: x['t']="AI Kurikulum: lekce Strojová analýza politické komunikace (pro 8.–9. ročník, jen předvedením na účtu průvodce)"
        t['inspirace'].append({"t":"Zákony pro lidi: školský zákon 561/2004 Sb., § 32","u":"https://www.zakonyprolidi.cz/cs/2004-561"})
        Z.append("RVP – Průřezové téma Společnost pro všechny: kriticky vyhodnocuje obsah a záměr mediálních sdělení (2. trojročí) [PTS-000-000-ZV5-002]")
    if i==148:
        setp(t,"Kluci z Prahy","Kluci z Prahy (Janek Rubeš a Honza Mikulka): videa o tom, co v Praze nefunguje a jak se to dá změnit; rozbor jednoho videa – v čem je problém, kdo za něj odpovídá a co se pak stalo. Videa vybírá průvodce předem (bývají v nich vulgarismy a konfrontace); probereme i to, že autoři natáčejí lidi bez jejich souhlasu – to nenapodobujeme")
        setp(t,"Město pro lidi","Město pro lidi: ukázky z filmu The Human Scale o architektovi Janu Gehlovi a počítání lidí na ulici jeho metodou (kolik jich jde, sedí, stojí, kolik místa zabírají auta); jen čárkovací arch, kolemjdoucí nefotíme ani netočíme, stanoviště mimo vozovku a s dospělým")
        setp(t,"Vizuální smog","Vizuální smog a kdo o něm rozhoduje: pravidla Kultivované Prahy pro reklamy a cedule. Kdo se stará o pořádek, osvětlení a zeleň: pražští zastupitelé v únoru 2026 schválili zřízení ombudsmana pro veřejný prostor")
        addv(t,"6.3.2.3")
        for x in t['inspirace']:
            if 'bullfrog' in x['u']: x['t']="The Human Scale (2012): dokument o Janu Gehlovi a městech pro lidi – stránka distributora, česká dostupnost neověřena (anglicky)"
            if 'tema/verejny-prostor' in x['u']: x.update(t="ČT24: Praha zavede ombudsmana pro veřejný prostor",u="https://ct24.ceskatelevize.cz/clanek/regiony/hlavni-mesto-praha/praha-zavede-ombudsmana-pro-verejny-prostor-rada-reagovala-na-petici-k-osvetleni-370288")
    for l in Z:
        if '[' in l: assert l.split('[')[-1].rstrip(']') in kom, l
IDS={110,126,145,148}; seen=set()
for f in sorted(glob.glob('data/temata_sc[2367].json')):
    d=json.load(open(f))
    for t in d:
        if t['id'] in IDS and t.get('pol')==2: fix(t); seen.add(t['id'])
    json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
json.dump(z,open('data/znalosti_v3.json','w'),ensure_ascii=False,indent=1)
print('ok',IDS-seen)
