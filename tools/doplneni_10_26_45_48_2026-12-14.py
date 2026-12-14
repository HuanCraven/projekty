# Doplneni temat 10, 26, 45, 48 podle Mateje (14. 12. 2026)
import json,glob
K=json.load(open('data/kameny.json')); kom=json.load(open('/home/claude/rvp/kom.json'))
z=json.load(open('data/znalosti_v3.json'))
def addv(t,c):
    assert c in K
    if not any(v.startswith(c+' ') for v in t['vedouci']+t['vedlejsi']): t['vedlejsi'].append(f"{c} {K[c]['n']}")
def pozn(t,s): t['pozn']=((t.get('pozn') or '')+' '+s).strip()
def fix(t):
    i=t['id']; Z=z[str(i)]['znalosti']
    if i==110:
        t['anotace']=t['anotace'].rstrip('.')+". Zjistíme také, jak se obraz o sobě tvoří: proč se často vidíme tak, jak si myslíme, že nás vidí ostatní, a co s tím můžeme dělat."
        t['aktivity']+= [
          "Zrcadlové já: obraz o sobě si skládáme i z toho, jak si myslíme, že nás vidí druzí (sociolog Charles Cooley, 1902); zkoumáme na postavách z příběhů a filmů",
          "Nálepky a očekávání: jak nálepka („ten neposedný“, „ta šikovná“) mění chování i to, jak se člověk sám vidí; na vymyšlených postavách, ne na spolužácích; co s nálepkou, která mi nesedí",
          "Co z nás dělá nás: povaha, se kterou se rodíme, zkušenosti i lidé kolem; každý si pro sebe nakreslí „co mě formovalo“ a ukazovat to nemusí"]
        t['pokrok'].append("3. tr.: Vysvětlí, jak názory druhých ovlivňují, jak se vidí, a rozliší, co si myslí, že si o něm myslí ostatní, od toho, co skutečně řekli.")
        pozn(t,"Zrcadlové já je jen část pravdy: výzkumy ukazují, že se vidíme hlavně podle toho, co si myslíme, že si o nás myslí ostatní, a to se se skutečným názorem druhých často neshoduje; roli hraje i vrozená povaha. Děti se navzájem nehodnotí, s nálepkami se pracuje jen na vymyšlených postavách.")
        addv(t,"5.1.1.3")
        t['inspirace'].append({"t":"Simply Psychology: Cooleyho zrcadlové já a výzkumy, které ho ověřovaly (anglicky)","u":"https://www.simplypsychology.org/charles-cooleys-looking-glass-self.html"})
    if i==126:
        t['aktivity']+= [
          "Kabinety kuriozit v minulosti: Kunstkomora Rudolfa II. na Pražském hradě – co se v ní sbíralo, jak byla uspořádaná a proč; v čem se liší od dnešního muzea",
          "Věda pro veřejnost v 19. století: Royal Institution v Londýně pořádá od roku 1825 vánoční přednášky pro děti (nejslavnější měl Michael Faraday); na konci projektu uspořádáme vlastní „vánoční přednášku“ o svém tématu"]
        pozn(t,"Inspirace a zdroje se řídí tím, co si děti vyberou: průvodce pomáhá najít knihy, odborníky a muzea ke každému tématu zvlášť.")
        addv(t,"2.3.3.4")
        Z.append("RVP – Člověk a jeho svět: jak lidé žili dříve a jak žijí dnes (sbírky a věda v minulosti, 2. trojročí) [CJS-CJS-003-ZV5-013]")
        t['inspirace']+= [{"t":"Prague City Tourism: Rudolf II. a jeho Kunstkomora na Pražském hradě","u":"https://prague.eu/cs/hvezdy-lev-a-mandragora/"},
                          {"t":"Royal Institution: 200 let vánočních přednášek pro děti (anglicky)","u":"https://rigb.org/node/5944"}]
    if i==145:
        t['aktivity']+= [
          "Kampaně z posledních voleb: rozbor plakátů, hesel a videí stran z voleb do Poslanecké sněmovny 2025 – u všech stejnými otázkami (komu je určená, jakou emoci vyvolává, co slibuje, co zamlčí), bez hodnocení stran",
          "Host z politického života: beseda o tom, jak se dělá kampaň a jak vypadá práce politika; se souhlasem ředitele, ideálně několik hostů z různých stran nebo host mimo kampaň"]
        pozn(t,"Školský zákon (§ 32) zakazuje ve škole činnost politických stran a jejich propagaci; za nestrannost ručí ředitel. Kampaně všech stran rozebírat stejně, bez hodnocení, host nesmí agitovat ani rozdávat volební materiály.")
        Z.append("RVP – Výchova k občanství: průběh voleb a zapojování občanů do politického dění [CAS-VKO-002-ZV9-006]")
        t['inspirace']+= [{"t":"JSNS: Studentské volby 2025, příručka s lekcemi k volbám","u":"https://www.jsns.cz/nove/projekty/studentske_volby/2025-poslanecka/sv_2025_prirucka_140x297_05_online.pdf"},
                          {"t":"AI Kurikulum: lekce Strojová analýza politické komunikace (rozbor volebních vizuálů)","u":"https://kurikulum.aidetem.cz/metodiky/digikomp/Digitalni-kompetence-AI_medialni-vychova-06_plan-lekce.pdf"},
                          {"t":"Echo24: politici na školách a co dovoluje školský zákon","u":"https://www.echo24.cz/a/iSKVd/agitace-na-skolach-zakon-ji-stranam-zakazuje-politici-s-detmi-ale-beseduji"}]
    if i==148:
        t['aktivity']+= [
          "Kluci z Prahy (Janek Rubeš a Honza Mikulka): videa o tom, co v Praze nefunguje a jak se to dá změnit; rozbor jednoho videa – v čem je problém, kdo za něj odpovídá a co se pak stalo (videa vybírá průvodce předem)",
          "Město pro lidi: ukázky z filmu The Human Scale o architektovi Janu Gehlovi a počítání lidí na ulici jeho metodou (kolik jich jde, sedí, stojí, kolik místa mají auta)",
          "Vizuální smog a kdo o něm rozhoduje: pravidla Kultivované Prahy pro reklamy a cedule a nový pražský ombudsman pro veřejný prostor"]
        pozn(t,"Podávání podnětů na závady je v tématu Komu patří ulice? (29); tady jde o to, kdo o veřejném prostoru rozhoduje a jak ho ovlivnit.")
        t['inspirace']+= [{"t":"Kluci z Prahy: YouTube kanál Janka Rubeše a Honzy Mikulky (vybrat videa předem)","u":"https://www.youtube.com/@KluciZPrahy"},
                          {"t":"The Human Scale (2012): dokument o Janu Gehlovi a městech pro lidi (anglicky)","u":"https://bullfrogfilms.com/catalog/husc.html"},
                          {"t":"Manuál pro kultivovanou Prahu: pravidla proti vizuálnímu smogu","u":"https://kultivovana.praha.eu/"},
                          {"t":"ČT24: téma Veřejný prostor (mj. pražský ombudsman pro veřejný prostor)","u":"https://ct24.ceskatelevize.cz/tema/verejny-prostor-12315"}]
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
