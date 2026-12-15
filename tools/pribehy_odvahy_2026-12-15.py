# Opakované „příběhy lidí, kteří se postavili“ (30, 31, 35, 37, 38) – rozhodnutí Matěje 15. 12. 2026:
# POZOR: základ spouštět jen jednou (přidává inspirace); doplnek() už proveden.
# příběhy zůstanou v 35 a 38; 31 → data z kamer (Philpot 2019); 37 → časová osa práv; 30 → bez skutečného příběhu.
import json, glob
files=sorted(glob.glob('data/temata_sc[2367].json')); D={f:json.load(open(f)) for f in files}
T={t['cislo']:t for f in files for t in D[f] if t.get('pol')==2}
def nahrad(c,stare,nove):
    a=T[c]['aktivity']; i=a.index(stare); a[i]=nove
# 30
T[30]['aktivity'].remove("Skutečný příběh člověka, který se zastal druhého")
# 31
nahrad(31,"Příběhy lidí, kteří se zastali druhých",
 "Pomáhají lidé, nebo jen přihlížejí? Porovnáme pokusy z učebnic s výzkumem záznamů z bezpečnostních kamer, kde ve skutečných konfliktech někdo zasáhl v 9 z 10 případů, a zjistíme, čím se to liší")
T[31]['anotace']=("Pomůže někdo, když se kolem děje něco špatného? Učebnice tvrdí, že čím víc lidí přihlíží, tím menší je šance na pomoc, ale záznamy z kamer ze skutečných ulic ukazují něco jiného. "
 "Zjistíme, co lidem pomáhá zasáhnout, a v divadle si bezpečně vyzkoušíme různé způsoby, jak se zastat druhého.")
T[31]['pozn']=(T[31].get('pozn','')+" Philpot a kol. (2019) prošli 219 záznamů kamer z Amsterdamu, Kapského Města a Lancasteru: aspoň jeden přihlížející zasáhl zhruba v 9 z 10 konfliktů a s počtem přihlížejících šance na zásah rostla. Efekt přihlížejícího platí pro jednotlivce, ne pro skupinu jako celek.").strip()
T[31]['inspirace'].append({"t":"Philpot a kol. (2019): Would I be helped? (American Psychologist, anglicky)","u":"https://eprints.lancs.ac.uk/id/eprint/134891"})
# 37
nahrad(37,"Příběhy lidí, kteří bojovali za rovná práva",
 "Časová osa rovných práv: kdy a jakým zákonem či úmluvou je kdo získal (např. volební právo žen v Československu od roku 1920 a jinde mnohem později, Úmluva o právech dítěte) a kde rovnost platí jen na papíře")
T[37]['anotace']=("Mají všichni stejná práva? Na časové ose zjistíme, kdy a jak se rovná práva prosazovala, a budeme hledat, kde je nerovnost kolem nás. Můžeme zjistit, jak se po škole pohybuje člověk na vozíku, a navrhnout zlepšení. "
 "Podíváme se i do světa: kde lidé žijí ve svobodě a kde ne, jak se to pozná a jak se tam žije dětem i dospělým.")
T[37]['inspirace'].append({"t":"ČT24: Od prvních voleb v Československu uběhlo sto let. Volit mohly poprvé také ženy","u":"https://ct24.ceskatelevize.cz/clanek/domaci/od-prvnich-voleb-v-ceskoslovensku-ubehlo-sto-let-volit-mohly-poprve-take-zeny-51680"})
for f in files: json.dump(D[f],open(f,'w'),ensure_ascii=False,indent=1)
print('ok')

# doplněk: soulad jádra a vodítka u 31 (spuštěno zvlášť)
def doplnek():
    D2={f:json.load(open(f)) for f in files}
    T2={t['cislo']:t for f in files for t in D2[f] if t.get('pol')==2}
    a=T2[31]['aktivity']; a[a.index("Efekt přihlížejícího: proč nikdo nepomůže")]="Efekt přihlížejícího: co ukázaly pokusy a proč jeden člověk často čeká na ostatní"
    T2[31]['pokrok'][1]="3. tr.: Vysvětlí efekt přihlížejícího a konformitu, porovná je s tím, co ukazují záznamy z kamer, a řekne, kdy by zapojil dospělého nebo odbornou pomoc."
    for f in files: json.dump(D2[f],open(f,'w'),ensure_ascii=False,indent=1)
