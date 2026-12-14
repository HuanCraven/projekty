# Tema 49 (id 149): misto skolnich pravidel (dela skolni parlament) ostrov, lovci klicek, dohoda na projekt, tresty a odmeny. Rozhodnuti Mateje 14. 12. 2026.
import json
K=json.load(open('data/kameny.json'))
f='data/temata_sc7.json'; d=json.load(open(f))
t=[x for x in d if x['id']==149][0]
t['nazev']="Ostrov: pravidla, která si napíšeme"
t['anotace']="Pravidla nespadla z nebe. Ztroskotáme na vymyšleném ostrově a budeme muset od nuly vymyslet, jak spolu žít: kdo rozhoduje, jak se dělí jídlo a co s tím, kdo nepracuje. Každý den přinese novou krizi a pravidla budeme měnit. Budeme hledat kličky, jak pravidla obejít, a přemýšlet, k čemu jsou tresty a odměny. Nejlepší pravidla si pak dáme jako dohodu na celý projekt a vyzkoušíme je naostro."
t['otazka']="Podle čeho poznat dobré pravidlo a co dělat, když ho někdo poruší?"
t['aktivity']=[
 "Proč máme pravidla: hra bez pravidel a s pravidly",
 "Ostrov: třída ztroskotá na vymyšleném ostrově; skupiny řeší jídlo, vodu, oheň a kdo rozhoduje a první pravidla vznikají z potřeby",
 "Krize dne: každý den přijde nová situace (někdo nepracuje, bouřka zničí zásoby, připluje nový trosečník, někdo poruší pravidlo) a pravidla se musí změnit; sledujeme, jaké má změna vedlejší účinky",
 "Skuteční trosečníci: příběh šesti tonžských chlapců, kteří v letech 1965–66 přežili 15 měsíců na ostrově ʻAta díky spolupráci; ve 2. trojročí srovnání s vymyšleným příběhem Pána much (převyprávět, nečíst)",
 "Lovci kliček: hledáme, jak pravidlo obejít, aniž ho porušíme, a přepíšeme ho tak, aby klička nefungovala; co dělá pravidlo jasným",
 "Odměny a tresty: k čemu slouží trest (odplata, odstrašení, náprava) a k čemu odměna, a proč odměna může vzít chuť do věci, která nás baví; skupina navrhne, co se stane, když se dohoda poruší, a co, když se daří",
 "Pravidla pro náš projekt: nejlepší pravidla z ostrova děti převedou na dohodu pro skupinu na celé čtyři dny projektu (včetně odměn a nápravy) a podepíšou ji",
 "Jak dohoda funguje: každý den krátká kontrola, úprava dohody hlasováním, na konci vyhodnocení, co fungovalo, co ne a co bychom změnili"]
t['dif1']="Ostrov jako příběh a hra, jednoduchá pravidla kresbou, náprava a odměna místo trestu, dohoda pro skupinu."
t['dif2']="Ostrov s krizemi a vedlejšími účinky pravidel, lovci kliček, k čemu slouží trest a odměna, příběh tonžských trosečníků, dohoda na celý projekt a její vyhodnocení."
t['pozn']="Školní pravidla neměníme, to dělá školní parlament; téma pracuje s vymyšleným ostrovem a s dohodou jen pro skupinu na dobu projektu. Tresty a odměny v dohodě nesmí ponižovat, vylučovat ani brát základní věci (jídlo, přestávku, toaletu) a nesmí jít proti školnímu řádu; průvodce má právo veta."
t['pokrok']=[
 "1. tr.: Řekne, které pravidlo na ostrově mu připadá nespravedlivé, a s pomocí navrhne jednoduché nové.",
 "1. tr.: Všimne si, jestli sám dodržuje dohodu, kterou chce po druhých.",
 "2. tr.: Vysvětlí, co dělá pravidlo jasným, spravedlivým a dodržitelným, a najde v pravidle kličku.",
 "2. tr.: Vysvětlí, k čemu může sloužit trest (odplata, odstrašení, náprava), a navrhne reakci na porušení dohody, která vede k nápravě.",
 "Na konci projektu řekne, co dohoda ve skupině změnila a co by na ní upravil."]
t['reflexe']="Každý den palec nahoru, nebo dolů: Funguje naše dohoda? A dodržuju ji já sám?"
c="6.1.1.5"; assert c in K
if not any(v.startswith(c) for v in t['vedlejsi']): t['vedlejsi'].append(f"{c} {K[c]['n']}")
t['inspirace']=[x for x in t['inspirace'] if 'csicr' not in x['u']]+[
 {"t":"Wikipedie: Tongan castaways – skuteční trosečníci z ostrova ʻAta (anglicky; příběh zpopularizoval R. Bregman v knize Humankind)","u":"https://en.wikipedia.org/wiki/Tongan_castaways"},
 {"t":"Deci, Koestner, Ryan 1999: metaanalýza, hmotné odměny snižují vnitřní motivaci (abstrakt)","u":"https://pubmed.ncbi.nlm.nih.gov/10589297/"},
 {"t":"Cameron a kol.: opačný pohled na odměny a vnitřní motivaci (metaanalýza)","u":"https://pmc.ncbi.nlm.nih.gov/articles/PMC2731358"}]
json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
z=json.load(open('data/znalosti_v3.json'))
z['149']['znalosti']=[s for s in z['149']['znalosti'] if 'CZB-TEV' not in s]+["RVP – Člověk a jeho svět: princip hlasování a jeho význam (2. trojročí) [CJS-CJS-001-ZV5-005]"]
json.dump(z,open('data/znalosti_v3.json','w'),ensure_ascii=False,indent=1)
print('ok')
