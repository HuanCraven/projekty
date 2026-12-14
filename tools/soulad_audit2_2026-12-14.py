# Soulad anotace / vodítek s jádrem podle 2. obsahového auditu (pravidlo 14; rozhodnutí Matěje „oprav“)
import json, glob
files=sorted(glob.glob('data/temata_sc[2367].json')); D={f:json.load(open(f)) for f in files}
T={t['cislo']:t for f in files for t in D[f] if t.get('pol')==2}
Z=json.load(open('data/znalosti_v3.json'))
def A(c,old,new):
    L=T[c]['aktivity']; i=[k for k,a in enumerate(L) if a.startswith(old)]; assert i,(c,old); L[i[0]]=new
def R(c,f,old,new): assert old in T[c][f],(c,old); T[c][f]=T[c][f].replace(old,new)
def tojadro(c,prefix):
    t=T[c]; L=t['aktivity']; i=[k for k,a in enumerate(L) if a.startswith(prefix)][0]; a=L.pop(i); L.insert(t['jadro'],a); t['jadro']+=1; assert t['jadro']<=5,c

R(4,'anotace',"Jak naše mysl vnímá, čemu věnuje pozornost","Čemu naše mysl věnuje pozornost")
T[6]['aktivity'].insert(T[6]['jadro'],"Moje strategie proti „ještě jednomu videu“: vybrat ji, během projektu zkoušet a na konci vyhodnotit"); T[6]['jadro']+=1
T[9]['pokrok'][0]="2. tr.: Na hodnotové aukci ukáže, jak se hodnoty projevují v rozhodování; vlastní žebříček ukazovat nemusí."
T[10]['pokrok']=["1. tr.: Řekne, jak by sám odpověděl na jednu velkou otázku, a vyslechne jinou odpověď.",
                 "2. tr.: Porovná, jak na stejnou velkou otázku odpovídají dva mýty nebo náboženství, a ukáže to na jednom svátku.",
                 "3. tr.: Vysvětlí, proč lidé hledají odpovědi na velké otázky v mýtech, víře i vědě, a jak se to projevuje v tom, co slaví."]
R(15,'anotace',"Proč máme oči, proč se bojíme, proč si jsou sourozenci podobní? Poznáme evoluci a dědičnost a zjistíme, jak k tomu vědci došli.",
  "Proč mají ptáci tak různé zobáky a proč si jsou sourozenci podobní? Zahrajeme si na přírodní výběr – s barevnými „brouky“ a zobáky z kolíčků a lžic – a uvidíme evoluci na vlastní oči. Poznáme dědičnost a zjistíme, jak k tomu vědci došli.")
T[15]['pokrok'][0]="2. tr.: Na hře Maskování nebo Zobáky vysvětlí, proč víc potomků zanechají jedinci lépe přizpůsobení prostředí, a uvede znak, který se dědí."
tojadro(17,"Odhad měřítek")
A(21,"Hra na vyjednávání","Hra na vyjednávání států o zdroji: proč nad státy nestojí žádný rozhodčí")
A(24,"Upravené fotky a videa","Upravené fotky a videa: jak se nenechat oklamat")
T[24]['pokrok'][1]="2. tr.: Předvede klam, vysvětlí, jakou zkratkou si mozek ulehčuje práci, a řekne, jak ověří, jestli ho oko neklame."
A(25,"Propaganda dnes","Propaganda dnes: kdo mluví, komu, jakou emoci vyvolává, co zamlčí a kdo rozhoduje o dosahu (redakce, algoritmus)")
A(26,"Upravená fotka","Upravená fotka a vytržený citát: jak to poznat")
T[28]['pokrok'][1]="2. tr.: Z grafu teplot z Klementina řekne, jak se měnila teplota, a najde ve svém životním stylu jednu příležitost ke zlepšení."
A(30,"Dramatizace kapitoly","Dramatizace kapitoly: hrdina zkouší různé způsoby, jak se zastat (říct to nahlas, odvést kamaráda, přivolat dospělého), publikum hlasuje, jak dál")
A(33,"Náprava v praxi","Náprava v praxi: malá skutečná náprava, kterou si každý vybere sám (nehodnotí se, vodítka se sledují ve scénkách)")
T[37]['pokrok'][1]="3. tr.: Navrhne konkrétní zlepšení rovných práv (např. přístupnosti školy) a na příkladu jedné země vysvětlí, jak nesvoboda omezuje práva lidí."
tojadro(40,"Deník poutníka"); A(40,"Deník poutníka","Deník poutníka: na čem mi záleží a co mi cesta dává")
A(42,"Hledání příležitostí","Hledání příležitostí: dotazník mezi spolužáky a procházka školou – co chybí nebo nefunguje")
A(42,"Realizace vítězného","Realizace vítězného návrhu, pokud to vedení a rozpočet dovolí, a vyhodnocení")
T[42]['aktivity']=[a for a in T[42]['aktivity'] if not a.startswith("Vyhodnocení: co se povedlo")]
T[42]['pokrok'][2]="3. tr.: Při zjišťování potřeb počítá se zkreslením odpovědí a vybere příležitost, kterou tým opravdu zvládne."
T[43]['pokrok'][1]="3. tr.: Zvolí formu a kanál podle publika a z testu dvou verzí vysvětlí, co zabralo a proč."
T[49]['pokrok'][1]="2. tr.: Nakreslí plánek místa v měřítku, postaví podle něj model a řekne, co by ve čtvrti za 30 let změnil a proč."
R(52,'anotace',"Jak vzniká firma a jak poznat, jestli by si od tebe někdo něco opravdu koupil?","Jak poznat, jestli by si od tebe někdo něco opravdu koupil?")
# 36: duplicitní kód RVP
L=Z['136']['znalosti']; Z['136']['znalosti']=[s for k,s in enumerate(L) if not (s.endswith('[CAS-VKO-002-ZV9-005]') and k!=[i for i,x in enumerate(L) if x.endswith('[CAS-VKO-002-ZV9-005]')][0])]
for f in files: json.dump(D[f],open(f,'w'),ensure_ascii=False,indent=1)
json.dump(Z,open('data/znalosti_v3.json','w'),ensure_ascii=False,indent=1); print('ok')
