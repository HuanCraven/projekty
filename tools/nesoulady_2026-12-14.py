# Oprava nesouladů název/anotace × jádro (rozhodnutí Matěje 14. 12. 2026): 1, 15, 17, 28, 40, 37 (10 jen ověřeno)
import json, glob
kom=json.load(open('/home/claude/rvp/kom.json'))
files=sorted(glob.glob('data/temata_sc[2367].json')); D={f:json.load(open(f)) for f in files}
T={t['cislo']:t for f in files for t in D[f] if t.get('pol')==2}
Z=json.load(open('data/znalosti_v3.json'))
def S(c,a,v): T[c]['aktivity']=a+v; T[c]['jadro']=len(a)

# 1: anotace slibovala pět týdnů
T[1]['anotace']=("Zvládneš něco nepříjemného? Během projektu si budeme každý den ověřovat, že to jde, když na to jdeme postupně, a kdo chce, může pokračovat i po něm. "
 "Nejde o to, kdo vydrží víc. Chceme se naučit něco vydržet a udělat si z toho zvyk. Začneme vzduchem a sprchou. Ledová voda přijde až na konci, a jen s někým, kdo otužování rozumí.")

# 15: název slibuje „základy biologie“, jádro je evoluce a dědičnost
T[15]['nazev']="Proč jsme takoví: evoluce a dědičnost"

# 17: těžiště v mikrosvětě
t=T[17]
t['nazev']="Neviditelný svět: od atomu po buňku"
t['anotace']=("Jak malý je atom a jak malá buňka? Budeme zkoumat svět, který okem nevidíme, pozorovat mikroskopem a stavět modely v měřítku. "
 "Zjistíme, jak vědci zkoumají věci, které nejde vidět, a kde se při odhadu velikostí nejvíc pleteme.")
t['otazka']="Jak malé je to nejmenší a jak to víme, když to nevidíme?"
S(17,["Film Powers of Ten a vlastní „mocniny deseti“ z okolí školy",
      "Mikroskop: buňky cibule, slina, voda z louže",
      "Model atomu nebo buňky v měřítku na hřišti",
      "Jak vidíme, co nevidíme: lupa, mikroskop, rentgen, elektronový mikroskop"],
     ["Odhad měřítek: seřadit karty, ověřit v The Scale of the Universe a najít, kde jsme se nejvíc spletli",
      "Mikroskop z mobilu: kapka vody na objektivu (nefunguje na každém telefonu)",
      "Velké měřítko pro srovnání: model sluneční soustavy na hřišti",
      "Kniha nebo plakát „od nejmenšího po největší“"])
t['pozn']="Těžiště je v mikrosvětě, protože vesmír byl v 1. pololetí (Vesmír: výprava za hranice známého); velké měřítko slouží jen ke srovnání."

# 28: název slibuje klima, jádro byl audit školy
t=T[28]
t['anotace']=("Opravdu se u nás otepluje a jak to víme? Z pražského Klementina, kde se teplota měří nepřetržitě od roku 1775, nakreslíme graf a zjistíme, co z něj plyne. "
 "Naučíme se poznat nepravdivé zprávy o klimatu. Pak se podíváme, jak naše škola zachází s energií, odpadem a jídlem, vybereme, co chceme zlepšit, a změnu opravdu uděláme. Projekt končí kolem Dne Země.")
t['otazka']="Jak víme, že se klima mění, a co s tím může udělat naše škola?"
S(28,["Klima v datech: teplotní řada z pražského Klementina (od roku 1775) v grafu – co z něj plyne a co ne",
      "Klimatické dezinformace: jak poznat nepravdivé tvrzení",
      "Ekotým a analýza školy: odpad, energie, voda, jídlo",
      "Měření spotřeby elektřiny nebo vyhozeného jídla před a po jedné úpravě, graf (bez evidence, kdo co nesnědl)",
      "Akce ke Dni Země"],
     ["Výběr jednoho tématu a plán","Rozhovor se školníkem nebo vedoucí jídelny","Eko-ateliér na zámku Troja (GHMP)"])
t['inspirace'].append({"t":"ČHMÚ: Praha-Klementinum – 250letá řada měření teploty (PDF)","u":"https://www.chmi.cz/files/portal/docs/ruzne/Klementinum/01_Klementinum_uvod.pdf"})
code="INF-INF-001-ZV9-001"; assert code in kom
Z['128']['znalosti'].append(f"RVP – {kom[code]['obor']}: získání informací z dat (teplotní řada) [{code}]")

# 40: anotace neříkala, že pouť je mimo projektové dny
T[40]['anotace']=("Naplánujeme si pouť úplně sami: trasu, peníze, nocleh i kdo co dělá. Projektové dny slouží k přípravě, samotná pouť je samostatný výjezd na několik dní a na konci zhodnotíme, co se povedlo. "
 "Na cestě je čas přemýšlet o tom, co je pro nás důležité. Vyber si ho, jen když na pouť chceš a můžeš jet.")

# 37: dvě části (práva u nás a svoboda ve světě) spojit otázkou
T[37]['otazka']="Proč nemají všichni stejná práva a šance – u nás i ve světě – a co se s tím dá dělat?"

for f in files: json.dump(D[f],open(f,'w'),ensure_ascii=False,indent=1)
json.dump(Z,open('data/znalosti_v3.json','w'),ensure_ascii=False,indent=1); print('ok')
# Dodatek: odkaz Klementinum změněn na funkční PDF ČHMÚ (prosinec 2024).
