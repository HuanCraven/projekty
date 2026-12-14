# 54: zapracování nezávislé kontroly
import json
f='data/temata_sc7.json'; d=json.load(open(f))
t=[x for x in d if x['id']==154][0]
t['otazka']="Jak připravit velkou akci tak, aby se povedla, i když něco nepůjde podle plánu?"
t['aktivity']=[
 "Nápad a program slavnosti",
 "Plán, rozpočet, rozdělení úkolů: ke každému úkolu si předem stanovíme, podle čeho poznáme, že je hotový (kritéria)",
 "Kontrolní bod na konci každého projektového dne: podle předem stanovených kritérií zjistíme, co je splněno, co se zpozdilo, co upravíme a kdo za to odpovídá",
 "Co se může pokazit: déšť, nemoc, zpoždění. U každého rizika odhadneme, jak je pravděpodobné a vážné, a připravíme záložní plán",
 "Rozpočet: tabulka plánovaných příjmů a výdajů; při kontrolních bodech ji porovnáme se skutečností",
 "Pozvánky a propagace",
 "Stanoviště pro mladší děti (po domluvě s jejich průvodci): každá skupina připraví jedno stanoviště s hrou nebo dílnou",
 "Zkouška nanečisto: v posledním projektovém dni skupiny vyzkouší program a stanoviště na spolužácích; skupina sama porovná výsledek se svými kritérii a plánem a opraví, co nefunguje. Spolužáci jen oceňují, co je bavilo, a popíšou, co se při hře dělo",
]
t['dif3']="Děti řídí přípravu akce, rozpočet a tým a samy průběžně kontrolují plán podle kontrolních bodů."
t['pokrok']=[
 "2. tr.: Na kontrolním bodu sám řekne, jak daleko je se svým úkolem, všimne si, když nestíhá, a navrhne úpravu plánu; předem vymyslí, co se může u jeho úkolu pokazit.",
 "3. tr.: Sleduje stav přípravy podle milníků a kontrolních bodů, u rizik odhadne pravděpodobnost a vážnost a připraví záložní řešení; když se něco nepovede (např. při zkoušce nanečisto), upraví plán a zdůvodní změnu."]
t['pozn']=("Slavnost je projekt dětí, ne služba škole: děti nenahrazují organizační práci dospělých a rozsah volí podle toho, co se na něm naučí. "
 "Projektové dny slouží k přípravě; slavnost proběhne na konci roku mimo projektové dny, kdy už je uzavřené vysvědčení, a do hodnocení se nepočítá. "
 "Hodnocení proto dělá průvodce průběžně během přípravy (kontrolní body, zkouška nanečisto); jak přesně, je na něm. "
 "Kdo a kdy dokončí úkoly mezi projektovými dny a slavností, určí plán. Po slavnosti může třída udělat nepovinné krátké ohlédnutí (co se povedlo, co příště jinak) a skupina s dospělým vyúčtování. "
 "Bezpečnost: u jídla označit alergeny, s horkou vodou pracuje dospělý, u stanovišť pro mladší děti je dozor dospělého. Pokud má akce vstupné nebo prodej, peníze vybírají děti jen pod dohledem a hotovost přebírá a uschovává dospělý. Akci odsouhlasí vedení školy. "
 "Fotky a jména dětí na pozvánkách, v propagaci a z průběhu slavnosti jen se souhlasem zákonných zástupců se zveřejněním; na sítě jen přes účet školy. U projektu Kdo jiný? ověřit, zda běží aktuální ročník.")
json.dump(d,open(f,'w'),ensure_ascii=False,indent=1); print('ok',len(t['aktivity']))

# Rozhodnutí Matěje: vedoucí cíl 7.3.2.2, 7.3.2.3 a 7.3.2.4 vedlejší
K=json.load(open('data/kameny.json'))
d=json.load(open(f)); t=[x for x in d if x['id']==154][0]
nm=lambda c:f"{c} {K[c]['n']}"
t['vedouci']=[nm('7.3.2.2')]
t['vedlejsi']=[nm('7.3.2.3'),nm('7.3.2.4')]+[v for v in t['vedlejsi'] if v.split()[0] not in ('7.3.2.2','7.3.2.3','7.3.2.4')]
t['anotace']="Naplánujeme slavnost na konci školního roku: vybereme z více nápadů program, sestavíme plán s termíny a odpovědnostmi, rozpočet a záložní řešení a všechno vyzkoušíme nanečisto. Projektové dny slouží k přípravě, samotná slavnost proběhne až na konci roku. Během přípravy si sami hlídáme, jestli se držíme plánu, a když něco nefunguje, plán upravíme."
t['otazka']="Jak naplánovat velkou akci tak, aby se povedla, i když něco nepůjde podle plánu?"
t['aktivity'][0]="Nápad a program slavnosti: sesbíráme víc nápadů a vybereme ten, který přinese nejvíc radosti za rozumnou práci a peníze"
t['aktivity'][1]="Plán s kroky, termíny a odpovědnostmi: ke každému úkolu si předem stanovíme, podle čeho poznáme, že je hotový (kritéria), a odhadneme, kolik času a věcí potřebuje"
t['pokrok']=[
 "2. tr.: Vybere z více nápadů ten, který přinese nejvíc za rozumnou práci, sestaví pro svůj úkol jednoduchý plán s kroky a termíny a na kontrolním bodu si všimne, když mu něco trvá déle, než čekal.",
 "3. tr.: Doplní plán o priority, milníky a odpovědnosti, odhadne potřebné zdroje a sestaví rozpočet; u rizik zváží pravděpodobnost a vážnost a připraví záložní řešení."]
json.dump(d,open(f,'w'),ensure_ascii=False,indent=1); print('swap ok')

# Druhá kontrola
d=json.load(open(f)); t=[x for x in d if x['id']==154][0]
t['aktivity'][1]="Plán s kroky, termíny, prioritami, milníky a odpovědnostmi: ke každému úkolu si předem stanovíme, podle čeho poznáme, že je hotový (kritéria), a odhadneme, kolik času, věcí a peněz potřebuje"
t['dif3']="Děti samy sestaví plán s prioritami, milníky a rozpočtem, rozdělí úkoly v týmu a průběžně ho kontrolují podle kontrolních bodů."
t['pokrok'][1]="3. tr.: Posoudí, zda se zvolené řešení vyplatí, a zváží jeho rizika; doplní plán o priority, milníky a odpovědnosti, odhadne potřebné zdroje a sestaví jednoduchý rozpočet."
json.dump(d,open(f,'w'),ensure_ascii=False,indent=1); print('kontrola2 ok')
