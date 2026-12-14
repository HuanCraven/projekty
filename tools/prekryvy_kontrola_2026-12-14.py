# Zapracování nezávislé kontroly řešení překryvů (14. 12. 2026)
import json, glob
kom=json.load(open('/home/claude/rvp/kom.json'))
files=sorted(glob.glob('data/temata_sc[2367].json')); D={f:json.load(open(f)) for f in files}
T={t['cislo']:t for f in files for t in D[f] if t.get('pol')==2}
Z=json.load(open('data/znalosti_v3.json'))
def A(c,old,new):
    L=T[c]['aktivity']; i=[k for k,a in enumerate(L) if a.startswith(old)]; assert i,(c,old); L[i[0]]=new
def zn_del(c,code): L=Z[str(100+c)]['znalosti']; n=len(L); Z[str(100+c)]['znalosti']=[s for s in L if f'[{code}]' not in s]; assert len(Z[str(100+c)]['znalosti'])<n,(c,code)
def zn_add(c,code,txt): assert code in kom; Z[str(100+c)]['znalosti'].append(f"RVP – {kom[code]['obor']}: {txt} [{code}]")

# 39 – na jaře bez krmítka, jednoduchý pokus
t=T[39]
A(39,"Pozorování u krmítka","Pozorování ptáků: hodinu je počítáme jako při Ptačí hodince (ta je v lednu); na jaře už ne u krmítka, ale u pítka, budky nebo v parku")
A(39,"Opravdová pomoc","Opravdová pomoc podle zjištěné potřeby (sbírka pro útulek, budka nebo pítko) a ověření, jestli pomohla – například pokus, které ze dvou míst pro pítko ptáci navštěvují víc")
t['anotace']=t['anotace'].replace("Budeme pozorovat ptáky u krmítka a počítat, kdo k nám létá","Budeme pozorovat ptáky a počítat, kdo k nám létá")
t['pozn']=("Pět svobod vychází z Brambellovy zprávy (1965), jako seznam je formulovala rada FAWC v roce 1979; dnes je doplňuje model Pěti oblastí, který víc počítá i s dobrými zážitky zvířete. "
 "Česká společnost ornitologická upozorňuje, že přikrmování v době hnízdění může ptákům škodit – na jaře proto budka nebo pítko, ne krmítko.")
t['inspirace'].append({"t":"ČSO: poziční dokument k přikrmování ptáků (PDF)","u":"https://www.birdlife.cz/wp-content/uploads/2025/08/Pozicni-dokument-CSO-prikrmovani-ptaku.pdf"})

# 29 – správné pojmy, nový odkaz registru, ohled na klienty
A(29,"Jak funguje sociální práce","Jak funguje sociální práce: tři skupiny sociálních služeb (sociální poradenství, služby sociální péče, služby sociální prevence) a kdo je platí")
for i in T[29]['inspirace']:
    if 'Registr poskytovatelů' in i['t']: i['u']="https://mpsv.gov.cz/registr-poskytovatelu-sluzeb"
T[29]['pozn']=(T[29].get('pozn','')+" Klienti služeb nejsou exponáty: bez fotek klientů a předem se zeptat organizace, jestli a jak jim návštěva dětí vyhovuje; stínování jen tam, kde to organizace dovolí.").strip()
T[29]['inspirace'].append({"t":"MPSV: druhy sociálních služeb (PDF)","u":"https://mpsv.gov.cz/cms/documents/ae70fccc-2884-b1af-c0b9-fc49605885f5/druhy_soc_sluzeb.pdf"})

# 38 – 1. trojročí o změně, ne o dobrém skutku; hranice se 42 a 29
t=T[38]
A(38,"Cesta ke změně","Cesta ke změně (teorie změny): začneme změnou, kterou chceme vidět, a zpětně hledáme kroky, které k ní vedou – tak to kreslí neziskové organizace")
A(38,"Vlastní malé zlepšení","Vlastní malé zlepšení podle vzoru „Kdo jiný?“ s měřením před a po")
t['aktivity']=[a for a in t['aktivity'] if not a.startswith("Mapa spolků")]
A(38,"Proč dobré nápady","Slavné změny, které se nepovedly, a proč")
t['pokrok'][0]="1. tr.: Pozná v příběhu, co chtěl zlepšovatel změnit, co pro to udělal a jestli se to povedlo."
t['dif1']="Příběhy zlepšovatelů, kreslená cesta ke změně (co chceme – co uděláme – jak poznáme, že to pomohlo), malé zlepšení ve třídě."
t['pozn']="Vlastní zlepšení mimo školu (čtvrť, rodina, spolek); změny ve škole patří do tématu Změňme školu (42), pomoc lidem a sociální služby do tématu 29."
zn_add(38,"PTS-000-000-ZV5-005","přispívání k demokratické kultuře ve třídě a škole (2. trojročí)")

# 27 – Gehl přesněji, ombudsman, podnět první den
A(27,"Měříme veřejný prostor","Měříme veřejný prostor podle metod Jana Gehla: čárkami do tabulky zapisujeme, kolik lidí prochází, sedí, stojí a kolik místa zabírají auta (kolemjdoucí nefotíme)")
A(27,"Nahlásit závadu","Nahlášení závady úřadu pod jménem třídy a průvodce hned první den a sledování, co se stane (podněty bývají veřejné – bez jmen dětí, lidí a SPZ na fotkách)")
A(27,"Ombudsman pro veřejný prostor","Ombudsman pro veřejný prostor: jeho zřízení pražští zastupitelé schválili v únoru 2026 – zjistíme, jestli už funguje")
T[27]['inspirace'].append({"t":"Gehl a Svarre: How to Study Public Life (Island Press, 2013) – metody počítání lidí ve veřejném prostoru","u":"https://press.princeton.edu/node/68606"})
T[27]['pozn']=T[27]['pozn']+" Úřad na podnět často odpoví až po projektu – je dobré domluvit, kdo odpověď přinese třídě."
zn_del(27,"CAS-DEJ-002-ZV9-015")

# 46 – rozhodování, petice v jádru, procenta rozpočtu
t=T[46]
t['anotace']=t['anotace']+" Vyzkoušíme si zasedání zastupitelstva nanečisto a zjistíme, co musí úřad s peticí udělat."
A(46,"Kdo o čem v Praze","Kdo o čem rozhoduje a kdo hlasuje: zastupitelstvo, rada, starosta, magistrát, stát")
A(46,"Participativní rozpočet","Participativní rozpočet Prahy 6: návrhy v okolí školy a jaký díl rozpočtu městské části to je")
A(46,"Vlastní návrh nebo petice","Vlastní návrh nebo petice podle zákona o právu petičním a prezentace")
t['aktivity']=[a for a in t['aktivity'] if not a.startswith("Jak se píše petice")]
A(46,"Kluci z Prahy","Kluci z Prahy: rozbor jednoho videa – kdo o nápravě rozhodl a jak se dá rozhodnutí ovlivnit (videa vybrat předem, bývají v nich vulgarismy)")
t['dif3']="Vlastní návrh do participativního rozpočtu (s dospělým), předložení návrhu komisi nebo zastupitelům."
t['pozn']=t['pozn']+(" Petici úřad musí posoudit a do 30 dnů písemně odpovědět – odpověď tedy přijde až po projektu. "
 "Podpisy na petici vyžadují jméno a bydliště a zástupce petičního výboru musí být starší 18 let: školní petice s podpisy dětí jen jako cvičení bez adres, skutečnou podává dospělý.")
t['inspirace'].append({"t":"Zákon č. 85/1990 Sb., o právu petičním (ePravo.cz)","u":"https://www.epravo.cz/top/zakony/sbirka-zakonu/zakon-ze-dne-27-brezna-1990-o-pravu-peticnim-3156.html"})

# 7 – bez prototypu v jádru, férové měření
t=T[7]
A(7,"Měříme tvořivost","Měříme tvořivost: úloha „k čemu všemu je cihla“ (Guilford) na začátku a s jiným předmětem (třeba plechovka) na konci; počítáme množství a pestrost nápadů, originalitu každý jen u sebe, bez žebříčku")
A(7,"Skupina, nebo jednotlivci?","Skupina, nebo jednotlivci? Pokus: kolik nápadů vymyslí skupina a kolik stejný počet dětí, které přemýšlejí každé samo – jejich nápady sečteme bez opakování (podle Diehla a Stroebeho, 1987); mladší jako hra")
pauza=[a for a in t['aktivity'] if a.startswith("Pomáhá pauza")][0]; proto=[a for a in t['aktivity'] if a.startswith("Od nápadu k prototypu")][0]
L=t['aktivity']; L[L.index(proto)]="Pomáhá pauza? Pokus: vymyslíme víc nápadů po přestávce nebo procházce?"; L.remove(pauza); L.append("Od nápadu k prototypu: jeden nápad rozpracujeme a vyzkoušíme")
t['anotace']=t['anotace'].replace("Vyzkoušíme techniky, které pomáhají přijít na nečekané nápady, a jeden nápad dotáhneme až do prototypu.","Vyzkoušíme techniky, které pomáhají přijít na nečekané nápady, a ověříme, jestli tvořivosti pomáhá pauza.")
t['reflexe']="Porovnám své výsledky v úloze na začátku a na konci: v čem jsem se zlepšil a která technika mi pomohla."

# 52 – bez kódu o nabídce a poptávce (patří k tématu 20), popis inspirace
zn_del(52,"CAS-VKO-003-ZV9-015")
for i in T[52]['inspirace']:
    if i['t']=="Novinky.cz": i['t']="Novinky.cz: článek o podnikavosti dětí ve školách"
for f in files: json.dump(D[f],open(f,'w'),ensure_ascii=False,indent=1)
json.dump(Z,open('data/znalosti_v3.json','w'),ensure_ascii=False,indent=1); print('ok')
