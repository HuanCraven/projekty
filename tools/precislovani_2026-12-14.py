# Přečíslování témat 2. pololetí 1–52 po blocích ScioCílů (rozhodnutí Matěje 14. 12. 2026)
# SC3 = 1–13, SC2 = 14–26, SC6 = 27–39, SC7 = 40–52; uvnitř bloku pořadí podle dosavadního čísla.
# id = 100 + nové číslo; původní číslo zůstává v poli cislo_puvodni.
import json, glob, re
files = sorted(glob.glob('data/temata_sc[2367].json')); D = {f: json.load(open(f)) for f in files}
T = [t for f in files for t in D[f] if t.get('pol') == 2]
assert not any('cislo_puvodni' in t for t in T), 'už přečíslováno'
M = {}; start = {'SC3': 1, 'SC2': 14, 'SC6': 27, 'SC7': 40}
for sc in ('SC3', 'SC2', 'SC6', 'SC7'):
    for i, t in enumerate(sorted([t for t in T if t['skupina'] == sc], key=lambda t: t['cislo'])):
        M[t['cislo']] = start[sc] + i
assert sorted(M.values()) == list(range(1, 53))
# odkazy na čísla témat v textech (jen tyto, ostatní čísla jsou kódy ScioCílů, roky apod.)
REF = {5: [("Jak funguje mysl (5)", None), ("tématu 16 Mozek", None)],
       16: [("Jak funguje mysl (5)", None), ("Propaganda a cenzura (56)", None)],
       24: [("tématu 52 Město", None)], 52: [("tématu 24 Svět", None)],
       46: [("z tématu 2.", None)], 48: [("Komu patří ulice? (29)", None)]}
def fix(s):
    s = re.sub(r"Jak funguje mysl \((\d+)\)", lambda m: f"Jak funguje mysl ({M[int(m[1])]})", s)
    s = re.sub(r"Propaganda a cenzura \((\d+)\)", lambda m: f"Propaganda a cenzura ({M[int(m[1])]})", s)
    s = re.sub(r"Komu patří ulice\? \((\d+)\)", lambda m: f"Komu patří ulice? ({M[int(m[1])]})", s)
    s = re.sub(r"tématu (\d+) (Mozek|Město|Svět)", lambda m: f"tématu {M[int(m[1])]} {m[2]}", s)
    s = re.sub(r"z tématu (\d+)\.", lambda m: f"z tématu {M[int(m[1])]}.", s)
    return s
Z = json.load(open('data/znalosti_v3.json')); Z2 = {k: v for k, v in Z.items() if not (100 < int(k) < 200)}
for t in T:
    old = t['cislo']; new = M[old]
    Z2[str(100 + new)] = Z[str(t['id'])]
    t['cislo_puvodni'] = old; t['cislo'] = new; t['id'] = 100 + new
    t['pozn'] = fix(t.get('pozn', ''))
for f in files:
    D[f].sort(key=lambda t: (t.get('pol', 1), t.get('cislo', t['id'])))
    json.dump(D[f], open(f, 'w'), ensure_ascii=False, indent=1)
json.dump(dict(sorted(Z2.items(), key=lambda kv: int(kv[0]))), open('data/znalosti_v3.json', 'w'), ensure_ascii=False, indent=1)
json.dump({str(k): v for k, v in sorted(M.items())}, open('podklady/precislovani_2026-12-14.json', 'w'), ensure_ascii=False, indent=1)
for k, v in sorted(M.items()): print(f"{k}→{v}", end="  ")
print()
# Dodatek (spuštěn zvlášť): „patří do N.“ v poznámkách 22 a 49 přepsáno podle tabulky M.
