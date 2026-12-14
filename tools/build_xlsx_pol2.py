#!/usr/bin/env python3
# Excel přehled témat 2. pololetí (SC3, SC2, SC6, SC7) + pokrytí balíčků. Zdroj pravdy je webový katalog.
import json, re
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
topics=[t for f in ["data/temata_sc3.json","data/temata_sc2.json","data/temata_sc6.json","data/temata_sc7.json"] for t in json.load(open(f,encoding="utf-8")) if t.get("pol")==2]
topics.sort(key=lambda t:t["cislo"])
v3=json.load(open("data/znalosti_v3.json",encoding="utf-8")); K=json.load(open("data/kameny.json",encoding="utf-8"))
VERSION=re.search(r'VERSION = "([^"]+)"',open("tools/build_web.py",encoding="utf-8").read()).group(1)
G={"SC3":"SC3 Vyznám se v sobě","SC2":"SC2 Vybírám si, co si pustím do hlavy","SC6":"SC6 Konám dobro a stavím se zlu","SC7":"SC7 Tvořím budoucnost"}
FILL={"SC3":"E8DAEF","SC2":"D6EAF8","SC6":"FDEBD0","SC7":"D5F5E3"}
A="Arial"; hdr=PatternFill("solid",start_color="1F4E5F"); s=Side(style="thin",color="B0B0B0"); B=Border(left=s,right=s,top=s,bottom=s)
def urov(u):
    t=sorted(x.strip() for x in str(u).split(",") if x.strip())
    return f"jen {t[0]}." if len(t)==1 else ("1.–3." if len(t)==3 else " i ".join(t))
def head(ws,hs,ws_):
    for c,(h,w) in enumerate(zip(hs,ws_),1):
        x=ws.cell(1,c,h); x.font=Font(name=A,bold=True,color="FFFFFF",size=10); x.fill=hdr; x.alignment=Alignment(wrap_text=True,vertical="center")
        ws.column_dimensions[get_column_letter(c)].width=w
wb=Workbook(); ws=wb.active; ws.title="Témata"
H=["Č.","Téma","ScioCíl","Trojročí","Sezóna","Stěžejní balíčky","Vedlejší balíčky","Anotace (pro děti)","Hlavní otázka","Jádro tématu","Další nápady","Co by se dalo sledovat","Tvrdé znalosti","Poznámka pro průvodce","Kdo si téma bere (vyplňte)"]
head(ws,H,[5,28,20,9,12,30,34,60,30,55,45,50,50,50,22]); ws.freeze_panes="C2"; ws.auto_filter.ref=f"A1:{get_column_letter(len(H))}{len(topics)+1}"
for r,t in enumerate(topics,2):
    n=t.get("jadro") or len(t["aktivity"])
    vals=[t["cislo"],t["nazev"],G[t["skupina"]],urov(t["urovne"]),t.get("sezona",""),"\n".join(t["vedouci"]),"\n".join(t["vedlejsi"]),t["anotace"],t.get("otazka",""),
          "\n".join("• "+a for a in t["aktivity"][:n]),"\n".join("• "+a for a in t["aktivity"][n:]) or "—","\n".join(t.get("pokrok",[])),
          "\n".join("• "+re.sub(r"^RVP – ","",z) for z in v3.get(str(t["id"]),{}).get("znalosti",[])),t.get("pozn","") or "—",""]
    for c,v in enumerate(vals,1):
        x=ws.cell(r,c,v); x.font=Font(name=A,size=9); x.alignment=Alignment(wrap_text=True,vertical="top",horizontal="center" if c in (1,4) else None); x.border=B
    ws.cell(r,3).fill=PatternFill("solid",start_color=FILL[t["skupina"]])
ws2=wb.create_sheet("Pokrytí balíčků")
head(ws2,["Kód","Název","ScioCíl","Stěžejní v tématech (č.)","Vedlejší v tématech (č.)","Celkem"],[12,46,9,24,30,10])
lead,side={},{}
for t in topics:
    for k in t["vedouci"]: lead.setdefault(k.split(" ")[0],[]).append(t["cislo"])
    for k in t["vedlejsi"]: side.setdefault(k.split(" ")[0],[]).append(t["cislo"])
codes=sorted([c for c in K if c.split(".")[0] in ("2","3","6","7") and c.count(".")==3],key=lambda k:[int(x) for x in k.split(".")])
for r,c in enumerate(codes,2):
    l,sd=lead.get(c,[]),side.get(c,[])
    for j,v in enumerate([c,K[c]["n"],"SC"+c.split(".")[0],", ".join(map(str,l)) or "—",", ".join(map(str,sd)) or "—",len(l)+len(sd)],1):
        x=ws2.cell(r,j,v); x.font=Font(name=A,size=9); x.alignment=Alignment(wrap_text=True,vertical="top"); x.border=B
        if not (l or sd): x.fill=PatternFill("solid",start_color="F2F2F2")
ws2.freeze_panes="A2"
ws3=wb.create_sheet("Jak s tabulkou pracovat")
for r,(txt,b) in enumerate([(f"Katalog projektových témat – 2. pololetí 2026/27 (verze {VERSION})",True),("",False),
    ("List „Témata“: 52 témat po blocích SC3 (1–13), SC2 (14–26), SC6 (27–39), SC7 (40–52). Jádro = doporučené aktivity, další nápady podle času a zájmu dětí.",False),
    ("Sloupec „Kdo si téma bere“ je k vyplnění – dvojice průvodců a termín bloku.",False),
    ("List „Pokrytí balíčků“: které balíčky ScioCílů 2, 3, 6, 7 témata rozvíjejí; šedé řádky zatím žádné téma nepokrývá.",False),
    ("Zdrojem pravdy je webový katalog https://huancraven.github.io/projekty/; tato tabulka z něj vzniká automaticky.",False)],1):
    x=ws3.cell(r,1,txt); x.font=Font(name=A,size=12 if b else 10,bold=b)
ws3.column_dimensions["A"].width=120
wb.save("vystupy/Projektova_temata_2pololeti.xlsx"); print("OK xlsx 2. pololetí, témat:",len(topics),"balíčků:",len(codes))
