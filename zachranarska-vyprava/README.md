# Záchranářská výprava (v11.0)

Klikací hra o první pomoci pro 4.–6. třídu (projekt Doktor v nás / První pomoc, ScioŠkola Dejvice).

- **Hra pro děti:** https://huancraven.github.io/projekty/zachranarska-vyprava/
- **Stránka průvodce:** https://huancraven.github.io/projekty/zachranarska-vyprava/pruvodce.html

## Jak to funguje
- Nic se neukládá na server. Hra je statická stránka (GitHub Pages).
- Dítě zadá jméno (křestní + písmeno příjmení) a hraje. Rozehraná i dohraná hra se ukládá jen do prohlížeče dítěte (`localStorage`, klíče `zv_rozehrano`, `zv_vysledky`).
- Na konci hra ukáže **QR kód a odkaz** na `pruvodce.html#r=KÓD`. Kód je JSON s odpověďmi, zkomprimovaný (deflate-raw) a v base64url. Část za `#` prohlížeč neposílá na server.
- Stránka průvodce kód načte (kamerou přes jsQR, vložením odkazu, nebo otevřením odkazu) a uloží ho jen do prohlížeče průvodce (`zv_pruvodce_data`). Odtud export do CSV / kopírování do Google Tabulek a smazání.
- Hodnocení: první odpověď z prvního pokusu; úkoly chybějící v prvním pokusu se doplní z dalšího.

## Úpravy
- Texty úkolů jsou v `hra.js` (objekt `SCENY`). Odpovědi se v kódu ukládají jako **pořadové číslo textu** v `SCENY` (funkce `slovnik()`).
  Když se texty změní, staré kódy se pořád načtou (body a chyby sedí), jen text odpovědi může být jiný – stránka průvodce na to upozorní.
  Při změně proto zvyš `VERZE` v `hra.js`.
- Obrázky jsou v `obrazky.js` (webp v base64).
- Knihovny: `lib/qrcode.js` (qrcode-generator 2.0.4, MIT), `lib/jsQR.js` (jsQR 1.4.0, Apache-2.0).

## Historie
- v1–v10.3 (prosinec 2026): verze na Google Apps Scriptu (výsledky do Google Tabulky).
- v11.0 (10. 12. 2026): samostatná statická verze – jméno dítěte, výsledek jako QR/odkaz, stránka průvodce se sloučením pokusů, podkladem pro hodnocení a exportem.
