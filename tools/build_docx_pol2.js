// Word katalog témat 2. pololetí (SC3, SC2, SC6, SC7) – jádro a další nápady, otázka, vodítka, poznámka, inspirace.
const fs = require("fs");
const { Document, Packer, Paragraph, TextRun, HeadingLevel, AlignmentType, PageBreak, LevelFormat,
  convertMillimetersToTwip, BorderStyle, ShadingType, ExternalHyperlink } = require("docx");
const files = ["data/temata_sc3.json", "data/temata_sc2.json", "data/temata_sc6.json", "data/temata_sc7.json"];
let topics = [];
for (const f of files) topics = topics.concat(JSON.parse(fs.readFileSync(f, "utf8")).filter(t => t.pol === 2));
topics.sort((a, b) => a.cislo - b.cislo);
const v3 = JSON.parse(fs.readFileSync("data/znalosti_v3.json", "utf8"));
const VERSION = (fs.readFileSync("tools/build_web.py", "utf8").match(/VERSION = "([^"]+)"/) || [])[1] || "";
const GROUPS = [
  { key: "SC3", nazev: "ScioCíl 3: Vyznám se v sobě", color: "7D3C98" },
  { key: "SC2", nazev: "ScioCíl 2: Vybírám si, co si pustím do hlavy", color: "1F618D" },
  { key: "SC6", nazev: "ScioCíl 6: Konám dobro a stavím se zlu", color: "B9770E" },
  { key: "SC7", nazev: "ScioCíl 7: Tvořím budoucnost", color: "1E8449" },
];
const P = (text, o = {}) => new Paragraph({ children: [new TextRun({ text, ...o.run })], spacing: { after: o.after ?? 120 } });
const bullet = (text, bold = false) => new Paragraph({ children: [new TextRun({ text, bold })], numbering: { reference: "bul", level: 0 }, spacing: { after: 40 } });
const label = text => new Paragraph({ children: [new TextRun({ text, bold: true, color: "444444", size: 20 })], spacing: { before: 120, after: 40 } });
const urov = u => { const t = String(u).split(",").map(x => x.trim()).filter(Boolean).sort();
  return t.length === 1 ? `jen ${t[0]}. trojročí` : t.length === 3 ? "1.–3. trojročí" : t.map(x => x + ".").join(" i ") + " trojročí"; };
const stripSrc = z => z.replace(/^RVP – /, "");
const ch = [];
ch.push(new Paragraph({ spacing: { before: 2400 } }),
  new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ text: "PROJEKTY 2026/27", bold: true, size: 64 })], spacing: { after: 200 } }),
  new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ text: "Katalog témat pro 2. pololetí podle ScioCílů", size: 36, color: "555555" })], spacing: { after: 200 } }),
  new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ text: `${topics.length} námětů pro 1.–3. trojročí — ScioCíle 3, 2, 6 a 7`, size: 24, color: "888888" })] }),
  new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ text: `Pracovní verze ${VERSION} – stejný obsah jako webový katalog https://huancraven.github.io/projekty/`, italics: true, size: 20, color: "888888" })], spacing: { before: 200 } }),
  new Paragraph({ children: [new PageBreak()] }),
  new Paragraph({ text: "Jak s katalogem pracovat", heading: HeadingLevel.HEADING_1 }),
  P("Témata jsou doporučení, ne předpis. Každé má jádro (4–5 aktivit, které téma nesou) a další nápady podle času a zájmu dětí. Anotace je psaná pro děti, poznámka pro průvodce. Pracovní verze – projděte si hlavně svá témata, ale bude skvělé, když projdete všechna."),
  P("Pořadí bloků: SC3 (únor) → SC2 (březen–duben) → SC6 (duben–květen) → SC7 (květen–červen). Čísla témat jdou po blocích (SC3 = 1–13, SC2 = 14–26, SC6 = 27–39, SC7 = 40–52). Zdrojem pravdy je webový katalog; tento dokument z něj vzniká automaticky."),
  new Paragraph({ children: [new PageBreak()] }),
  new Paragraph({ text: "Přehled témat", heading: HeadingLevel.HEADING_1 }));
for (const g of GROUPS) {
  ch.push(new Paragraph({ children: [new TextRun({ text: g.nazev, bold: true, color: g.color, size: 24 })], spacing: { before: 160, after: 60 } }));
  for (const t of topics.filter(x => x.skupina === g.key))
    ch.push(new Paragraph({ children: [new TextRun({ text: `${t.cislo}. ${t.nazev}`, size: 21 }),
      new TextRun({ text: `  (${urov(t.urovne)})`, italics: true, color: "888888", size: 19 })], indent: { left: 300 }, spacing: { after: 30 } }));
}
for (const g of GROUPS) {
  ch.push(new Paragraph({ text: g.nazev, heading: HeadingLevel.HEADING_1, pageBreakBefore: true }));
  for (const t of topics.filter(x => x.skupina === g.key)) {
    ch.push(new Paragraph({ text: `${t.cislo}. ${t.nazev}`, heading: HeadingLevel.HEADING_2 }));
    ch.push(new Paragraph({ children: [new TextRun({ text: urov(t.urovne) + (t.sezona && t.sezona !== "—" ? ` · sezóna: ${t.sezona}` : ""), bold: true, size: 20, color: g.color })],
      shading: { type: ShadingType.CLEAR, fill: "F4F4F4" }, spacing: { after: 120 } }));
    ch.push(P(t.anotace));
    if (t.otazka) ch.push(P("Hlavní otázka: " + t.otazka, { run: { italics: true } }));
    ch.push(label("Stěžejní balíčky")); for (const k of t.vedouci) ch.push(bullet(k, true));
    ch.push(label("Vedlejší balíčky")); for (const k of t.vedlejsi) ch.push(bullet(k));
    const n = t.jadro || t.aktivity.length;
    ch.push(label("Jádro tématu (doporučení)")); for (const a of t.aktivity.slice(0, n)) ch.push(bullet(a));
    if (t.aktivity.length > n) { ch.push(label("Další nápady – podle času a zájmu dětí")); for (const a of t.aktivity.slice(n)) ch.push(bullet(a)); }
    if (t.pokrok && t.pokrok.length) { ch.push(label("Co by se dalo sledovat (návrh)")); for (const p of t.pokrok) ch.push(bullet(p)); }
    if (t.reflexe) ch.push(P("Reflexe: " + t.reflexe));
    const ext = v3[String(t.id)] || {};
    if (ext.znalosti && ext.znalosti.length) { ch.push(label("Tvrdé znalosti — příklady učiva")); for (const z of ext.znalosti) ch.push(bullet(stripSrc(z))); }
    ch.push(label("Diferenciace"));
    for (const [k, l] of [["dif1", "1. trojročí"], ["dif2", "2. trojročí"], ["dif3", "3. trojročí"]]) if (t[k] && t[k] !== "—") ch.push(bullet(`${l}: ${t[k]}`));
    if (t.pozn) { ch.push(label("Poznámka pro průvodce")); ch.push(P(t.pozn, { run: { color: "555555" } })); }
    if (t.inspirace && t.inspirace.length) { ch.push(label("Inspirace"));
      for (const i of t.inspirace) ch.push(new Paragraph({ numbering: { reference: "bul", level: 0 }, spacing: { after: 40 },
        children: [new ExternalHyperlink({ link: i.u, children: [new TextRun({ text: i.t, style: "Hyperlink" })] })] })); }
    ch.push(new Paragraph({ border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: "CCCCCC" } }, spacing: { after: 240 } }));
  }
}
const doc = new Document({
  styles: { default: { document: { run: { font: "Arial", size: 21 }, paragraph: { spacing: { line: 276 } } },
    heading1: { run: { font: "Arial", size: 32, bold: true, color: "1F4E5F" }, paragraph: { spacing: { before: 240, after: 160 } } },
    heading2: { run: { font: "Arial", size: 26, bold: true, color: "222222" }, paragraph: { spacing: { before: 280, after: 100 } } } } },
  numbering: { config: [{ reference: "bul", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT,
    style: { paragraph: { indent: { left: 360, hanging: 200 } } } }] }] },
  sections: [{ properties: { page: { margin: { top: convertMillimetersToTwip(20), bottom: convertMillimetersToTwip(20),
    left: convertMillimetersToTwip(22), right: convertMillimetersToTwip(20) } } }, children: ch }],
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync("vystupy/Katalog_projektovych_temat_2pololeti.docx", b); console.log("OK docx 2. pololetí, témat:", topics.length); });
