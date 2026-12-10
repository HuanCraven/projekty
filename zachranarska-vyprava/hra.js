/* Záchranářská výprava – gamebook k projektu První pomoc (4.–6. třída) */
var VERZE = 'v11.0 (10. 12. 2026)';

/* ---------- obrázky (kreslené SVG) ---------- */
var ONDRA = '#ef6c00';
function svg(inner, nebe){
  return '<svg viewBox="0 0 800 380" role="img" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">'+
  '<defs><linearGradient id="n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="'+(nebe||'#9fd3f5')+'"/><stop offset="1" stop-color="#e8f6ff"/></linearGradient></defs>'+
  '<rect width="800" height="380" fill="url(#n)"/>'+inner+'</svg>';
}
function kopce(){return '<path d="M0 270 Q200 190 400 250 T800 230 V380 H0Z" fill="#7cbf6b"/><path d="M0 310 Q250 260 520 300 T800 290 V380 H0Z" fill="#5aa74e"/>';}
function strom(x,y,s){s=s||1;return '<g transform="translate('+x+' '+y+') scale('+s+')"><rect x="-6" y="0" width="12" height="40" fill="#7a4e2d"/><path d="M0 -70 L35 10 H-35Z" fill="#2f7d3b"/><path d="M0 -100 L28 -30 H-28Z" fill="#3c9149"/></g>';}
function slunce(){return '<circle cx="700" cy="70" r="38" fill="#ffd54f"/>';}
function dite(x,y,barva,poza){
  barva=barva||'#1f5fa8';var r='';
  r+='<g transform="translate('+x+' '+y+')">';
  if(poza==='lezi'){
    r+='<ellipse cx="0" cy="18" rx="70" ry="10" fill="rgba(0,0,0,.15)"/><rect x="-55" y="-6" width="70" height="26" rx="12" fill="'+barva+'"/><rect x="15" y="-2" width="55" height="16" rx="8" fill="#37474f"/><circle cx="-72" cy="6" r="18" fill="#f2c7a5"/><path d="M-88 0 q16 -18 32 0" fill="#6d4c41"/>';
  } else {
    r+='<ellipse cx="0" cy="92" rx="30" ry="7" fill="rgba(0,0,0,.15)"/><rect x="-14" y="52" width="10" height="40" rx="4" fill="#37474f"/><rect x="4" y="52" width="10" height="40" rx="4" fill="#37474f"/><rect x="-22" y="0" width="44" height="58" rx="14" fill="'+barva+'"/>';
    if(poza==='ruce'){r+='<rect x="-40" y="4" width="10" height="38" rx="5" transform="rotate(-30 -35 4)" fill="'+barva+'"/><rect x="30" y="4" width="10" height="38" rx="5" transform="rotate(30 35 4)" fill="'+barva+'"/>';}
    else {r+='<rect x="-32" y="6" width="10" height="38" rx="5" fill="'+barva+'"/><rect x="22" y="6" width="10" height="38" rx="5" fill="'+barva+'"/>';}
    r+='<circle cx="0" cy="-16" r="20" fill="#f2c7a5"/><path d="M-20 -22 q20 -26 40 0" fill="#6d4c41"/><circle cx="-7" cy="-16" r="2.5" fill="#222"/><circle cx="7" cy="-16" r="2.5" fill="#222"/><path d="M-6 -6 q6 5 12 0" stroke="#222" stroke-width="2" fill="none"/>';
  }
  return r+'</g>';
}
function bublina(x,y,t){var w=t.length*11+30;return '<g><rect x="'+x+'" y="'+y+'" width="'+w+'" height="40" rx="14" fill="#fff" stroke="#333" stroke-width="2"/><text x="'+(x+15)+'" y="'+(y+26)+'" font-size="20" font-family="Arial" fill="#222">'+t+'</text></g>';}
function foto(k){var F=window.FOTO||{};return F[k]||'';}
function obrazek(k){var F=window.FOTO||{};if(!F[k]&&k==='souhrn')k='konec';return F[k]?'<img src="'+F[k]+'" alt="Ilustrace scény">':(OBR[k]?OBR[k]():'');}
var OBR = {
  start:function(){return svg(slunce()+kopce()+strom(110,250)+strom(170,262,.8)+strom(640,240,1.1)+'<rect x="330" y="170" width="140" height="90" fill="#a1683a"/><path d="M315 175 L400 110 L485 175Z" fill="#8d3b2b"/><rect x="385" y="215" width="30" height="45" fill="#5d3a1f"/>'+dite(250,215,hrac.barva,'ruce')+bublina(520,140,'Jedeme na výpravu!'));},
  batoh:function(){return svg('<rect x="0" y="250" width="800" height="130" fill="#d7b98e"/><rect x="300" y="110" width="200" height="170" rx="30" fill="#c62828"/><rect x="380" y="150" width="40" height="100" fill="#fff"/><rect x="350" y="180" width="100" height="40" fill="#fff"/><rect x="330" y="95" width="140" height="30" rx="12" fill="#8e1c1c"/>'+dite(150,180,hrac.barva));},
  kopec:function(){return svg(slunce()+'<path d="M0 380 L380 120 L800 380Z" fill="#7cbf6b"/>'+strom(80,330)+strom(700,330,.9)+dite(330,140,hrac.barva)+dite(450,190,ONDRA)+bublina(500,90,'Uf, uf… nemůžu popadnout dech'));},
  plice:function(){return svg('<rect width="800" height="380" fill="#fff4e5"/><path d="M400 40 V150" stroke="#90a4ae" stroke-width="18" stroke-linecap="round"/><path d="M400 150 L330 190 M400 150 L470 190" stroke="#90a4ae" stroke-width="12" stroke-linecap="round"/><path d="M330 170 C250 160 230 300 300 330 C350 345 370 300 365 220Z" fill="#f48fb1"/><path d="M470 170 C550 160 570 300 500 330 C450 345 430 300 435 220Z" fill="#f48fb1"/><path d="M400 250 C385 228 360 236 362 258 C364 280 400 300 400 300 C400 300 436 280 438 258 C440 236 415 228 400 250Z" fill="#c62828"/><text x="40" y="60" font-size="26" font-family="Arial" fill="#333">Kudy cestuje kyslík?</text>',null,'#fff4e5');},
  koleno:function(){return svg(kopce()+'<rect x="0" y="300" width="800" height="80" fill="#bdb6a8"/>'+dite(200,200,hrac.barva)+dite(420,280,ONDRA,'lezi')+'<circle cx="440" cy="275" r="9" fill="#d32f2f"/>'+bublina(470,150,'Au! Koleno!'));},
  zanet:function(){return svg('<rect width="800" height="380" fill="#fde7e7"/><ellipse cx="400" cy="210" rx="170" ry="120" fill="#f2c7a5"/><ellipse cx="400" cy="210" rx="80" ry="55" fill="#ef9a9a"/><ellipse cx="400" cy="210" rx="40" ry="25" fill="#e57373"/><text x="40" y="60" font-size="26" font-family="Arial" fill="#333">Koleno druhý den: červené, oteklé, teplé</text>');},
  pes:function(){return svg(slunce()+kopce()+'<g stroke="#8d6e63" stroke-width="10">'+[120,200,280,360,440,520,600,680].map(function(x){return '<line x1="'+x+'" y1="200" x2="'+x+'" y2="310"/>';}).join('')+'<line x1="90" y1="225" x2="710" y2="225"/><line x1="90" y1="285" x2="710" y2="285"/></g><g transform="translate(470 230)"><ellipse cx="0" cy="40" rx="70" ry="35" fill="#4e342e"/><circle cx="70" cy="10" r="32" fill="#4e342e"/><path d="M92 18 l20 6 -20 6" fill="#fff"/></g>'+bublina(520,120,'HAF! HAF!')+dite(180,250,hrac.barva,'ruce'));},
  ohen:function(){return svg('<circle cx="680" cy="70" r="30" fill="#fff9c4"/><rect x="0" y="250" width="800" height="130" fill="#2e4a2e"/><path d="M400 300 C360 260 380 210 400 180 C420 210 440 260 400 300Z" fill="#ff7043"/><path d="M400 300 C385 275 390 245 400 230 C410 245 415 275 400 300Z" fill="#ffd54f"/><rect x="340" y="295" width="120" height="14" rx="6" fill="#6d4c41" transform="rotate(8 400 300)"/>'+dite(560,200,hrac.barva)+dite(250,200,ONDRA,'ruce')+bublina(80,110,'Au, spálil jsem se!'),'#1a237e');},
  klistie:function(){return svg('<rect width="800" height="380" fill="#f2c7a5"/><g transform="translate(400 190)"><ellipse cx="0" cy="0" rx="34" ry="44" fill="#3e2723"/><circle cx="0" cy="-50" r="12" fill="#3e2723"/>'+[-1,1].map(function(s){return [-25,-8,8,25].map(function(y){return '<path d="M'+(s*30)+' '+y+' l'+(s*30)+' '+(y/2)+'" stroke="#3e2723" stroke-width="6"/>';}).join('');}).join('')+'</g><text x="40" y="60" font-size="26" font-family="Arial" fill="#333">Ráno: klíště na noze</text>');},
  puchyr:function(){return svg('<rect width="800" height="380" fill="#e3f2fd"/><path d="M200 300 C200 180 330 150 430 160 L620 170 C680 175 690 230 640 250 L420 300Z" fill="#f2c7a5"/><ellipse cx="300" cy="230" rx="38" ry="26" fill="#fffde7" stroke="#f9a825" stroke-width="4"/><text x="40" y="60" font-size="26" font-family="Arial" fill="#333">Puchýř na patě</text>');},
  kotnik:function(){return svg(slunce()+kopce()+strom(100,260)+dite(420,250,'#6a1b9a','lezi')+'<circle cx="485" cy="250" r="14" fill="#ef9a9a"/>'+bublina(470,140,'Zvrtnul se mi kotník!')+dite(250,190,hrac.barva));},
  chata:function(){return svg('<rect width="800" height="380" fill="#efebe9"/><rect x="0" y="290" width="800" height="90" fill="#a1887f"/><rect x="560" y="80" width="160" height="110" fill="#bbdefb" stroke="#6d4c41" stroke-width="8"/>'+dite(200,190,'#00897b')+bublina(80,100,'Kchá! Kchá!')+dite(400,190,hrac.barva));},
  kamen:function(){return svg(slunce()+kopce()+'<path d="M480 300 C470 210 560 170 650 200 C720 230 710 300 700 300Z" fill="#9e9e9e"/>'+strom(90,260)+dite(380,300,ONDRA,'lezi')+dite(220,220,hrac.barva,'ruce'));},
  telefon:function(){return svg('<rect width="800" height="380" fill="#e8eaf6"/><rect x="320" y="50" width="160" height="290" rx="24" fill="#263238"/><rect x="335" y="80" width="130" height="220" rx="8" fill="#e3f2fd"/><text x="355" y="200" font-size="40" font-family="Arial" font-weight="bold" fill="#c62828">155</text>'+bublina(500,100,'Záchranná služba…'));},
  kpr:function(){return svg(kopce()+dite(420,300,ONDRA,'lezi')+'<g transform="translate(380 220)"><rect x="-22" y="0" width="44" height="58" rx="14" fill="'+hrac.barva+'"/><rect x="-12" y="50" width="24" height="30" rx="6" fill="'+hrac.barva+'"/><rect x="-20" y="40" width="10" height="36" rx="5" fill="#f2c7a5"/><rect x="10" y="40" width="10" height="36" rx="5" fill="#f2c7a5"/><circle cx="0" cy="-16" r="20" fill="#f2c7a5"/><path d="M-20 -22 q20 -26 40 0" fill="#6d4c41"/></g>'+bublina(80,110,'Tlačím: 1, 2, 3, 4…'));},
  nos:function(){return svg(slunce()+kopce()+'<circle cx="560" cy="250" r="22" fill="#e53935"/><path d="M548 238 q12 -10 24 0" stroke="#fff" stroke-width="3" fill="none"/>'+dite(330,200,'#6a1b9a')+'<path d="M330 -2 q4 14 0 20" transform="translate(0 196)" stroke="#d32f2f" stroke-width="5" fill="none"/>'+dite(180,200,hrac.barva)+bublina(400,110,'Au, můj nos!'));},
  leky:function(){return svg('<rect width="800" height="380" fill="#fff3e0"/><rect x="0" y="290" width="800" height="90" fill="#bcaaa4"/>'+dite(250,190,'#6a1b9a')+dite(470,190,'#00897b')+'<g transform="translate(520 210)"><rect x="-26" y="-10" width="52" height="22" rx="11" fill="#fff" stroke="#90a4ae" stroke-width="3"/><rect x="-26" y="-10" width="26" height="22" rx="11" fill="#ef5350"/></g>'+bublina(520,100,'Chceš můj prášek?'));},
  hlava:function(){return svg(slunce()+kopce()+'<line x1="430" y1="60" x2="400" y2="300" stroke="#6d4c41" stroke-width="10"/><line x1="650" y1="60" x2="680" y2="300" stroke="#6d4c41" stroke-width="10"/><line x1="420" y1="62" x2="660" y2="62" stroke="#6d4c41" stroke-width="12"/><line x1="520" y1="62" x2="500" y2="200" stroke="#555" stroke-width="3"/><line x1="580" y1="62" x2="600" y2="200" stroke="#555" stroke-width="3"/><rect x="490" y="198" width="120" height="12" fill="#8d6e63"/>'+dite(330,300,'#00897b','lezi')+dite(180,210,hrac.barva,'ruce')+bublina(80,110,'Je mi špatně…'));},
  konec:function(){return svg(slunce()+kopce()+'<rect x="520" y="200" width="200" height="90" rx="10" fill="#fff"/><rect x="520" y="200" width="200" height="22" fill="#c62828"/><circle cx="560" cy="295" r="18" fill="#333"/><circle cx="680" cy="295" r="18" fill="#333"/><rect x="610" y="235" width="20" height="40" fill="#c62828"/><rect x="600" y="245" width="40" height="20" fill="#c62828"/>'+dite(250,215,hrac.barva,'ruce')+bublina(80,120,'Zvládli jsme to!'));}
};

/* ---------- místa na mapě ---------- */
/* Každé místo = skupina scén. Po dokončení místa se otevře mapa. Rozhledna (finále) se otevře po 4 místech. */
var MISTA = {
  kopec:  {cesta:'Paní Lesná ukazuje na kopec: „Nahoře je prý krásný výhled.“ Ondra už vyráží jako první.',nazev:'Strmý kopec',    x:110,y:90,  start:'kopec',  napoveda:'Prudké stoupání. Do kopce se pořádně zadýcháte…'},
  vrchol: {cesta:'Po stoupání se před vámi otevře výhled do kraje. U lavičky stojí dřevěná cedule.',nazev:'Vrchol kopce',   x:255,y:80,  start:'plice',  napoveda:'Výhled do kraje a na sloupku nějaká cedule s hádankou.'},
  cvicna: {nazev:'Ošetřovna',x:415,y:95,cesta:'Paní Lesná svolává všechny do jídelny: „Dnes si zahrajeme na detektivy první pomoci!“',start:'chyby',napoveda:'Paní Lesná tu chystá nějakou hru. Budeš potřebovat bystré oči.'},
  osetrovna:{cesta:'Po obědě se u jídelny hraje vybíjená. Bára chytá jeden míč za druhým.',nazev:'Hřiště u jídelny',x:580,y:90,start:'nos',   napoveda:'Tady se hraje míčová hra. Občas to někoho trefí.'},
  rozhledna:{cesta:'Poslední den. Paní Lesná jde s druhou částí skupiny jinou cestou a vy jdete napřed k rozhledně…',nazev:'Rozhledna',    x:730,y:80,  start:'kamen',  napoveda:'Poslední výlet. Velké kameny pod rozhlednou… Tady to bude vážné.', final:true},
  chatka: {cesta:'V chatce je dusno a polovina pokoje smrká.',nazev:'Chatka',         x:90, y:265, start:'chata',  ukoly:2, napoveda:'Někdo v chatce kašle a smrká.'},
  sterk:  {cesta:'Cesta vede dolů po štěrku. Kamínky pod botami ujíždějí…',nazev:'Štěrková cesta', x:300,y:255, start:'koleno', ukoly:2, napoveda:'Kluzké kamínky. Tady se dá snadno upadnout – a druhý den ráno se uvidí, jak se to hojí.'},
  zahrada:{cesta:'Jdete podél starého statku. Za plotem něco zašustí.',nazev:'Zahrada u statku',x:525,y:255,start:'pes',    ukoly:4, napoveda:'Za plotem je slyšet něco velkého… Čeká tě tu pár krátkých otázek.'},
  ohniste:{cesta:'Stmívá se. Paní Lesná rozdělává oheň a rozdává buřty a klacky.',nazev:'Ohniště',        x:715,y:265, start:'ohen',   napoveda:'Večer se tu opékají buřty. Oheň je horký.'},
  vecer:  {cesta:'Blíží se večerka. V chatce se povídá a někdo si stěžuje, že ho bolí hlava.',nazev:'Večer v chatce', x:95, y:440, start:'leky',   napoveda:'Večer před spaním někoho bolí hlava a kamarádka má nápad…'},
  les:    {cesta:'Lesní cesta je plná kořenů. Chata je daleko a lékárničku neseš ty.',nazev:'Lesní cesta',    x:255,y:440, start:'kotnik', ukoly:2, napoveda:'Kořeny a díry v zemi, daleko od chaty. Pozor, kam šlapeš.'},
  louka:  {cesta:'Zkratka vede vysokou trávou. Tráva šimrá na nohou.',nazev:'Vysoká tráva',   x:415,y:430, start:'klistie_najdi',napoveda:'Tráva až po kolena. Co si z ní můžeš odnést?'},
  pochod: {cesta:'Dnes je celodenní pochod. Někdo má nové boty a po hodině začíná kulhat.',nazev:'Dlouhý pochod',  x:570,y:440, start:'puchyr', napoveda:'Celodenní pochod v nových botách. Co na to řeknou nohy?'},
  hriste: {cesta:'Volno na hřišti. Tadeáš se houpe tak vysoko, až se ostatní dívají.',nazev:'Houpačky',       x:720,y:430, start:'hlava',  napoveda:'Houpačky a prolézačky. Jde se vysoko – a padá se tvrdě.'}
};
var CESTY = [['chatka','kopec'],['kopec','vrchol'],['vrchol','cvicna'],['cvicna','osetrovna'],['cvicna','sterk'],['cvicna','zahrada'],['osetrovna','zahrada'],['kopec','sterk'],['vrchol','sterk'],['sterk','zahrada'],['zahrada','rozhledna'],['zahrada','ohniste'],['ohniste','hriste'],['hriste','pochod'],['pochod','louka'],['louka','les'],['les','vecer'],['vecer','chatka'],['sterk','les'],['sterk','louka'],['zahrada','pochod'],['chatka','sterk']];
var POCET_MIST = Object.keys(MISTA).filter(function(k){return !MISTA[k].final;}).length;
var MIN_MIST = POCET_MIST - 2;
var MAPA_V = 560;
function bezne(){return hrac.mista.filter(function(k){return !MISTA[k].final;}).length;}

/* ---------- příběh ---------- */
/* typy: text | volba | vice (vyber přesně n) | poradi (seřaď) | popis (vlastní slova) | konec
   R = rozhodnutí, které se zapisuje (první volba). Špatná volba vede do vedlejší scény.
   dal:'MAPA' = místo je hotové, otevře se mapa. */
var LEK_DOBRE = ['náplasti','elastické obinadlo','dezinfekce na kůži (Betadine)','rukavice','pinzeta','šátek trojcípý','izotermická fólie','nůžky'];
var LEK_SPATNE = ['máslo','olej','zubní pasta','lak na nehty'];
var SCENY = {
  uvod:{typ:'uvod'},
  postavy:{typ:'postavy'},
  avatar:{typ:'avatar'},
  batoh:{typ:'vice',R:'R0',n:6,obr:'batoh',nadpis:'Balíme lékárničku',
    text:'Zítra vyrážíme na školu v přírodě a ty jsi záchranář skupiny. Do lékárničky se vejde jen <b>6 věcí</b>.',
    otazka:'Vyber 6 věcí, které tam patří.',
    moznosti:['náplasti','máslo','elastické obinadlo','olej','dezinfekce na kůži (Betadine)','zubní pasta','rukavice','pinzeta','lak na nehty','šátek trojcípý','izotermická fólie','nůžky'],
    vyhodnot:function(sel){hrac.lek=sel.slice();return sel.every(function(x){return LEK_DOBRE.indexOf(x)>=0;});},
    dal:'MAPA',spatne:'batoh_x'},
  batoh_x:{typ:'text',vedlejsi:true,obr:'batoh',nadpis:'Paní Lesná kontroluje lékárničku',
    text:function(){var s=hrac.lek.filter(function(x){return LEK_SPATNE.indexOf(x)>=0;});return 'Paní Lesná se zarazí: „Na co je tady <b>'+s.join(', ')+'</b>?“ Tyhle věci do lékárničky nepatří. Vyndá je a přibalí, co chybí.';},
    spravne:'Do lékárničky patří obvazový materiál (náplasti, obinadla, šátek), dezinfekce na kůži, rukavice, pinzeta, nůžky a izotermická fólie. Máslo, olej ani zubní pasta se na rány a popáleniny nedávají.',
    po:function(){hrac.lek=LEK_DOBRE.slice(0,6);},dal:'MAPA'},

  /* --- Strmý kopec --- */
  kopec:{typ:'volba',R:'R1',obr:'kopec',nadpis:'Výšlap do kopce',
    text:'Šlapete do strmého kopce. Kamarád Ondra funí a srdce mu buší jako o závod.',
    otazka:'Proč se mu při výšlapu zrychlil dech a tep?',
    moznosti:[{t:'Svaly při námaze spotřebují víc kyslíku, a tak ho srdce s plícemi musí dodávat rychleji.',ok:true},
      {t:'V kopci se plíce stlačí, vejde se do nich méně vzduchu, a proto se musí dýchat častěji a rychleji.',ok:false},
      {t:'Srdce zrychlí hlavně proto, aby rychleji odvedlo z těla teplo a Ondra se nepřehřál.',ok:false},
      {t:'Při chůzi do kopce se zrychlí trávení a to potřebuje víc vzduchu i víc krve.',ok:false}],
    dal:'MAPA',spatne:'kopec_x'},
  kopec_x:{typ:'text',vedlejsi:true,obr:'kopec',nadpis:'Ondra si sedne na kámen',
    text:'Ondra si musí sednout a vydýchat se. Paní Lesná se usměje: „Zkus to ještě jednou promyslet – kdo v těle při výšlapu nejvíc pracuje?“',
    spravne:'Při námaze <b>svaly spotřebují víc kyslíku</b>. Srdce proto bije rychleji a dýcháme rychleji, aby se kyslík dostal ke svalům.',dal:'MAPA'},
  plice:{typ:'poradi',R:'R2',obr:'plice',nadpis:'Na vrcholu: hádanka',
    text:'Na vrcholu je cedule s hádankou: <i>Kudy putuje kyslík ze vzduchu až k tvým svalům?</i>',
    otazka:'Klikej ve správném pořadí.',
    polozky:['plíce','srdce','průdušnice','krev'],spravne_poradi:['průdušnice','plíce','krev','srdce'],
    dal:'MAPA',spatne:'plice_x'},
  plice_x:{typ:'text',vedlejsi:true,obr:'plice',nadpis:'Kyslík zabloudil!',
    text:'Na ceduli se rozsvítí: „Kyslík zabloudil!“ Chvíli to luštíte s celou skupinou.',
    spravne:'Vzduch jde nosem a <b>průdušnicí</b> do <b>plic</b>, tam kyslík přejde do <b>krve</b> a <b>srdce</b> ji pumpuje do celého těla.',dal:'MAPA'},

  /* --- Štěrková cesta --- */
  koleno:{typ:'poradi',R:'R3',obr:'koleno',nadpis:'Pád na štěrku',
    text:'Ondra uklouzne a odře si koleno. V ráně je písek. Máš lékárničku.',
    otazka:'V jakém pořadí ránu ošetříš? Klikej postupně.',
    polozky:['překrýt náplastí','omýt čistou pitnou vodou z lahve','nasadit rukavice','dezinfikovat Betadinem (když nemá alergii na jód)','nechat zaschnout / osušit'],
    spravne_poradi:['nasadit rukavice','omýt čistou pitnou vodou z lahve','dezinfikovat Betadinem (když nemá alergii na jód)','nechat zaschnout / osušit','překrýt náplastí'],
    spravne_alt:['nasadit rukavice','omýt čistou pitnou vodou z lahve','nechat zaschnout / osušit','dezinfikovat Betadinem (když nemá alergii na jód)','překrýt náplastí'],
    pred:function(){return hrac.lek.indexOf('náplasti')<0||hrac.lek.indexOf('rukavice')<0||hrac.lek.indexOf('dezinfekce na kůži (Betadine)')<0?'<p class="male">V tvé lékárničce něco chybí – půjčíš si to od paní Lesné.</p>':'';},
    vys:'Nejdřív <b>rukavice</b> – chrání tebe i ránu. Pak ránu <b>omýt pitnou vodou</b>, aby v ní nezůstal písek a špína. Potom ránu <b>dezinfikovat</b> a nechat <b>zaschnout</b> (můžeš i obráceně – nejdřív osušit, pak dezinfikovat) a nakonec <b>překrýt</b> náplastí.',
    dal:'zanet_ok',spatne:'koleno_x'},
  koleno_x:{typ:'text',vedlejsi:true,obr:'koleno',nadpis:'Pořadí nesedí',
    text:'Paní Lesná se podívá na koleno: „Takhle by se do rány mohla dostat špína. Pojď, uděláme to znovu ve správném pořadí.“',
    spravne:'<b>1. rukavice</b> (chrání tebe i ránu) → <b>2. omýt pitnou vodou</b> (vyplavit písek) → <b>3. dezinfikovat</b> a <b>4. nechat zaschnout</b> (tyhle dva kroky můžou být i obráceně) → <b>5. překrýt</b> náplastí. Když se špína v ráně nechá, může se rána zanítit.',dal:'zanet'},
  zanet:{typ:'volba',R:'R4',vedlejsi:true,obr:'zanet_o',nadpis:'Druhý den ráno',
    text:'Ošetření se nepovedlo úplně – v ráně zůstala špína. Ráno je Ondrovo koleno <b>červené, oteklé a teplé</b> a bolí.',
    otazka:'Co se s kolenem děje?',moznosti:null,dal:'MAPA',spatne:'zanet_info',vys:'Červená, oteklá, teplá a bolavá rána = <b>zánět</b>. Bílé krvinky v ní bojují s bakteriemi. Když se červená šíří nebo přijde horečka, je potřeba říct dospělému a jít k lékaři.'},
  zanet_ok:{typ:'volba',R:'R4',obr:'zanet',nadpis:'Ráno v jídelně',
    text:'Ondrovo koleno se hojí dobře. Ale Bára z vedlejší chatky si odřeninu neomyla – a ráno má koleno <b>červené, oteklé a teplé</b>.',
    otazka:'Co se s jejím kolenem děje?',moznosti:null,dal:'MAPA',spatne:'zanet_info',vys:'Červená, oteklá, teplá a bolavá rána = <b>zánět</b>. Bílé krvinky v ní bojují s bakteriemi. Když se červená šíří nebo přijde horečka, je potřeba říct dospělému a jít k lékaři.'},
  zanet_info:{typ:'text',obr:'zanet',nadpis:'Co s tím?',
    text:'Paní Lesná ránu ještě jednou vyčistí a překryje.',
    spravne:'Červená, oteklá, teplá a bolavá rána = <b>zánět</b>. Bílé krvinky v ní bojují s bakteriemi. Když se červená šíří nebo přijde horečka, je potřeba říct dospělému a jít k lékaři.',dal:'MAPA'},

  /* --- Zahrada se psem --- */
  pes:{typ:'vice',R:'R5a',n:3,obr:'pes',nadpis:'Velký pes za plotem',
    text:'Jdete kolem zahrady. Najednou k plotu přiletí velký pes a hlasitě štěká. Tvoje tělo zareaguje dřív, než stihneš přemýšlet.',
    otazka:'Jaké jsou tři automatické reakce těla na nebezpečí? Vyber 3.',
    moznosti:['bojovat (útok)','utéct (útěk)','ztuhnout (strnutí)','zívnout','rozplakat se','kýchnout'],
    vyhodnot:function(sel){var d=['bojovat (útok)','utéct (útěk)','ztuhnout (strnutí)'];return sel.every(function(x){return d.indexOf(x)>=0;});},
    spravne_vyber:['bojovat (útok)','utéct (útěk)','ztuhnout (strnutí)'],
    dal:'pes2',spatne:'pes_x'},
  pes_x:{typ:'text',vedlejsi:true,obr:'pes',nadpis:'Paní Lesná vysvětluje',
    text:'„Zívání nebo kýchání tělo nedělá kvůli nebezpečí,“ říká paní Lesná. „Když hrozí nebezpečí, tělo se rychle připraví jednou ze tří reakcí.“',
    spravne:'Tři automatické reakce na nebezpečí: <b>bojovat (útok), utéct (útěk), ztuhnout (strnutí)</b>.',dal:'pes2'},
  pes2:{typ:'volba',R:'R5b',obr:'pes',nadpis:'Co se děje s tebou?',
    text:'Stojíš u plotu. Nohy jako by ti přirostly k zemi, nemůžeš udělat krok ani promluvit. Jen se díváš na psa.',
    otazka:'Kterou automatickou reakci teď zažíváš?',
    moznosti:[{t:'ztuhnutí (strnutí)',ok:true},{t:'útěk',ok:false},{t:'útok (boj)',ok:false},{t:'žádnou, jsem úplně v klidu',ok:false}],
    dal:'pes3',spatne:'pes2_x'},
  pes2_x:{typ:'text',vedlejsi:true,obr:'pes',nadpis:'Podívej se na sebe',
    text:'Neutíkáš ani nebojuješ – stojíš jako socha.',
    spravne:'Když se člověk nemůže pohnout ani promluvit, je to <b>ztuhnutí (strnutí)</b>.',dal:'pes3'},
  pes3:{typ:'popis',R:'R5t',obr:'pes',nadpis:'Popiš to vlastními slovy',
    text:'Představ si, že tam opravdu stojíš.',
    otazka:'Co se teď děje v tvém těle? Napiš aspoň jednu celou větu.',vys:'Při strachu tělo vyplaví <b>adrenalin</b>: srdce buší, dýchá se rychleji, svaly se napnou. Tělo se tak připravuje bojovat, utéct, nebo ztuhnout.',dal:'pes4'},
  pes4:{typ:'volba',R:'R5',obr:'pes',nadpis:'Jak se uklidnit',
    text:'Pes pořád štěká, ale plot je pevný.',
    otazka:'Co ti teď nejvíc pomůže?',
    moznosti:[{t:'Zastavit se, pomalu se zhluboka nadechnout a vydechnout, pak v klidu odejít od plotu.',ok:true},
      {t:'Dívat se psovi zpříma do očí, aby poznal, že se ho nebojíš a že jsi mnohem silnější než on.',ok:false},
      {t:'Rychle utéct, než se pes dostane přes plot, a schovat se za nejbližší strom.',ok:false},
      {t:'Zadržet dech a stát úplně bez hnutí, dokud pes nepřestane štěkat.',ok:false}],
    dal:'MAPA',spatne:'pes4_x'},
  pes4_x:{typ:'text',vedlejsi:true,obr:'pes',nadpis:'Pes se rozběhne podél plotu',
    text:'Pes začne běhat podél plotu a štěká ještě víc. Teprve když se zastavíš a pomalu vydechneš, uklidníš se ty i on.',
    spravne:'Proti poplachu v těle pomáhá <b>pomalé, hluboké dýchání</b>. Pak se dá v klidu odejít.',dal:'MAPA'},

  /* --- Ohniště --- */
  ohen:{typ:'volba',R:'R6',obr:'ohen',nadpis:'Večer u ohně',
    text:'Opékáte buřty. Ondra chytne horký konec klacku a spálí si dlaň. Kůže je červená a pálí.',
    otazka:'Co uděláš?',
    moznosti:[{t:'Asi 20 minut polévat ruku pitnou vodou z lahve nebo kanystru, nebo ji držet pod kohoutkem.',ok:true},
      {t:'Dát ruku na minutu pod studenou vodu a pak ji hned pevně zavázat obinadlem, ať se do ní nedostane špína.',ok:false},
      {t:'Strčit ruku do potoka za tábořištěm a držet ji tam, dokud nepřestane pálit – voda je tam nejstudenější.',ok:false},
      {t:'Namazat ruku krémem nebo máslem z kuchyně, aby kůže nevyschla a nepraskala.',ok:false}],
    dal:'MAPA',spatne:'ohen_x'},
  ohen_x:{typ:'text',vedlejsi:true,obr:'ohen',nadpis:'Pálí to ještě víc',
    text:'Ruka pálí dál a začne se dělat puchýř. Paní Lesná vezme Ondru k nejbližšímu kohoutku a pustí na ruku vodu.',
    spravne:'Popáleninu chladíme <b>tekoucí vodou asi 20 minut</b>. U ohně nemusí být kohoutek – pak ránu stále poléváme <b>pitnou</b> vodou z lahve nebo kanystru. Voda z potoka nebo rybníka není čistá a do popáleniny se může dostat infekce. Minuta je málo, máslo ani krém teplo z kůže nedostanou a led kůži poškodí.',dal:'MAPA'},

  /* --- Vysoká tráva --- */
  chyby:{typ:'chyby',R:'R21',obr:'chyby',nadpis:'Cvičná ošetřovna',
    text:'Paní Lesná připravila hru: „Na obrázku ošetřují tři děti samy sebe – a každé dělá chybu. Najdete všechny tři?“',
    otazka:'Klikni na tři chyby v ošetření.',
    popisky:['<b>Vlevo:</b> holce teče krev z nosu. Zaklonila hlavu a dívá se do stropu.','<b>Uprostřed:</b> kluk si zvrtl kotník a drží na noze kostku ledu přímo na holé kůži.','<b>Vpravo:</b> kluk se spálil o horký hrnec – dlaň má červenou – a maže si ji máslem.'],
    cile:[{x:16,y:31,r:12,t:'<b>Krev z nosu:</b> hlavu nezakláníme! Předklonit se a mačkat měkkou část nosu asi 10 minut.'},{x:57,y:58,r:11,t:'<b>Led přímo na kůži</b> může kůži poškodit. Zabalit ho do vlhké utěrky, přikládat 15–20 minut.'},{x:85,y:57,r:11,t:'<b>Máslo na popáleninu</b> nepatří – drží teplo v kůži. Chladit tekoucí vodou asi 20 minut.'}],
    vys:'Tři chyby: <b>zakloněná hlava</b> při krvácení z nosu, <b>led přímo na kůži</b> a <b>máslo na popálenině</b>.',
    dal:'MAPA',spatne:'chyby_x'},
  chyby_x:{typ:'text',vedlejsi:true,obr:'chyby',nadpis:'Paní Lesná ukazuje',
    text:'Paní Lesná ukáže na chyby, které vám utekly.',
    spravne:'Krev z nosu: <b>předklon</b> a mačkat nos, ne záklon. Led: <b>nikdy přímo na kůži</b>, zabalit do utěrky. Popálenina: <b>žádné máslo</b>, chladit vodou asi 20 minut.',dal:'MAPA'},
  klistie_najdi:{typ:'najdi',obr:'klistie',nadpis:'Něco na noze',
    text:'Ráno si při převlékání všimneš, že tě na noze něco svědí. Najdi na obrázku klíště a klikni na něj.',
    cil:[64,80],r:9,dal:'klistie'},
  klistie:{typ:'volba',R:'R7',obr:'klistie',nadpis:'Ráno po pochodu',
    text:'Ráno si při převlékání všimneš na noze malého černého klíštěte.',
    otazka:'Jak ho správně odstraníš?',
    moznosti:[{t:'Pinzetou ho chytit těsně u kůže, plynule vytáhnout a místo vydezinfikovat.',ok:true},
      {t:'Pinzetou ho chytit za tělíčko a prudce vytrhnout, dezinfekce není potřeba.',ok:false},
      {t:'Nakapat na něj olej, počkat, až se pustí, a pak ho smést.',ok:false},
      {t:'Chytit ho pinzetou a vykroutit kroucením proti směru hodinových ručiček, jinak hlavička zůstane v kůži.',ok:false}],
    pred:function(){var c=[];if(hrac.lek.indexOf('pinzeta')<0)c.push('pinzetu');if(hrac.lek.indexOf('dezinfekce na kůži (Betadine)')<0)c.push('dezinfekci');return c.length?'<p class="male">'+c.join(' a ').replace(/^./,function(x){return x.toUpperCase();})+' v lékárničce nemáš – půjčíš si od paní Lesné.</p>':'';},
    dal:'MAPA',spatne:'klistie_x'},
  klistie_x:{typ:'text',vedlejsi:true,obr:'klistie',nadpis:'Klíště se nepustí',
    text:'Klíště se nepustí a čas běží. Paní Lesná vezme pinzetu a klíště opatrně vytáhne.',
    spravne:'Klíště co nejdřív <b>vytáhnout pinzetou těsně u kůže</b>, místo vydezinfikovat, říct dospělému a pak místo pár týdnů hlídat. Olej se nepoužívá. Na směru kroucení nezáleží – klíště nemá žádný „závit“; důležité je chytit ho těsně u kůže a vytáhnout (nebo opatrně vyviklat) celé.',dal:'MAPA'},
  puchyr:{typ:'volba',R:'R8',obr:'puchyr',nadpis:'Puchýř z bot',
    text:'Po dlouhém pochodu máš na patě puchýř. Je plný tekutiny a tlačí.',
    otazka:'Co s ním?',
    moznosti:[{t:'Nechat ho celý, překrýt náplastí a chránit před otlakem.',ok:true},
      {t:'Propíchnout ho vydezinfikovanou jehlou a nechat tekutinu vytéct.',ok:false},
      {t:'Strhnout z něj kůži a ránu nechat na vzduchu, ať rychle zaschne.',ok:false},
      {t:'Namazat ho krémem a nic na něj nedávat.',ok:false}],
    pred:function(){return hrac.lek.indexOf('náplasti')<0?'<p class="male">Náplasti v lékárničce nemáš – půjčíš si je od paní Lesné.</p>':'';},
    dal:'MAPA',spatne:'puchyr_x'},
  puchyr_x:{typ:'text',vedlejsi:true,obr:'puchyr',nadpis:'Hrozí zánět',
    text:'Paní Lesná tě zastaví: „Otevřený puchýř je rána – může se do ní dostat špína a bakterie.“',
    spravne:'Puchýř <b>nepropichujeme</b>, kůže ho chrání. Překryjeme ho náplastí a chráníme před třením.',dal:'MAPA'},

  /* --- Lesní cesta --- */
  kotnik:{typ:'volba',R:'R9',obr:'kotnik',nadpis:'Zvrtnutý kotník',
    text:'Na lesní cestě daleko od chaty šlápne Bára do díry a zvrtne si kotník. Bolí ji a kotník otéká. Led tu nemáte – jen lékárničku a lahve s vodou.',
    otazka:'Co uděláš?',
    moznosti:[{t:'Posadit ji, nohu podložit výš, chladit šátkem namočeným ve studené vodě a obvázat pevně, ale ne škrtivě.',ok:true},
      {t:'Obinadlo utáhnout co nejvíc, ať kotník pořádně drží, a pak opatrně pokračovat po svých dál až na chatu k ostatním.',ok:false},
      {t:'Kotník rozhýbat krouživými pohyby, ať neztuhne, a pak hned pokračovat v chůzi na chatu.',ok:false},
      {t:'Kotník zahřát – zabalit ho do izotermické fólie a mikiny, aby se krev rozproudila a rychleji se zahojil.',ok:false}],
    pred:function(){var c=[];if(hrac.lek.indexOf('elastické obinadlo')<0)c.push('obinadlo');if(hrac.lek.indexOf('šátek trojcípý')<0)c.push('šátek');return c.length?'<p class="male">'+c.join(' a ').replace(/^./,function(x){return x.toUpperCase();})+' v lékárničce nemáš – půjčíš si od paní Lesné.</p>':'';},
    dal:'kotnik_obvaz',spatne:'kotnik_x'},
  kotnik_x:{typ:'text',vedlejsi:true,obr:'kotnik',nadpis:'Kotník oteče ještě víc',
    text:'Kotník oteče a bolí víc. Paní Lesná Báru posadí, nohu jí podloží batohem, namočí šátek do studené vody a obinadlo povolí.',
    spravne:'U zvrtnutého kotníku: <b>klid, chladit, nohu zvednout</b>, obvázat pevně, ale ne škrtivě – prsty nesmí modrat. V lese bez ledu chladíme tím, co máme: <b>šátek nebo obvaz namočený ve studené vodě</b>. <b>Kdybychom měli led</b> (na chatě z mrazáku, i mraženou zeleninu): zabalit ho do vlhké utěrky, přikládat asi 15–20 minut a nikdy ne přímo na kůži. Teplo a rozhýbávání otok zhorší. Když nemůže došlápnout, nesmí jít po svých – říct dospělému a k lékaři.',dal:'kotnik_obvaz'},
  kotnik_obvaz:{typ:'poradi',R:'R9b',obr:'kotnik',nadpis:'Obvaž kotník',
    text:'Kotník je potřeba zpevnit elastickým obinadlem – stejně jako jste to zkoušeli v bloku.',
    otazka:'Seřaď kroky obvazu ve správném pořadí. Klikej postupně.',
    polozky:['chodidlo drž v pravém úhlu','začni u prstů – obtoč přední část chodidla','veď obinadlo šikmo přes nárt kolem kotníku do osmičky','osmičky opakuj a posouvej nahoru, jen lehce napínej','skonči nad kotníkem a konec zajisti','zkontroluj prsty – nesmí modrat ani brnět'],
    spravne_poradi:['chodidlo drž v pravém úhlu','začni u prstů – obtoč přední část chodidla','veď obinadlo šikmo přes nárt kolem kotníku do osmičky','osmičky opakuj a posouvej nahoru, jen lehce napínej','skonči nad kotníkem a konec zajisti','zkontroluj prsty – nesmí modrat ani brnět'],
    spravne_alt:['chodidlo drž v pravém úhlu','začni u prstů – obtoč přední část chodidla','veď obinadlo šikmo přes nárt kolem kotníku do osmičky','osmičky opakuj a posouvej nahoru, jen lehce napínej','zkontroluj prsty – nesmí modrat ani brnět','skonči nad kotníkem a konec zajisti'],
    ikony:true,
    vys:'Obvaz začínáme <b>u prstů</b> a vedeme ho <b>do osmičky</b> přes nárt a kolem kotníku směrem nahoru. Obinadlo jen lehce napínáme a na konci <b>zkontrolujeme prsty</b> – když modrají, brní nebo studí, je obvaz moc utažený a povolíme ho.',
    dal:'MAPA',spatne:'kotnik_obvaz_x'},
  kotnik_obvaz_x:{typ:'text',vedlejsi:true,obr:'kotnik',nadpis:'Obvaz se sesouvá',
    text:'Obvaz drží špatně a Báru tlačí. Paní Lesná ho sundá a ukáže vám to znovu krok za krokem.',
    spravne:'Správné pořadí: chodidlo v pravém úhlu → začít u prstů → osmičky přes nárt a kolem kotníku → osmičky posouvat nahoru, lehce napínat → skončit nad kotníkem a zajistit → zkontrolovat prsty (prsty můžeš zkontrolovat i před zajištěním konce).',dal:'MAPA'},

  /* --- Chatka --- */
  chata:{typ:'vice',R:'R10',n:3,obr:'chata',nadpis:'V chatce se kašle',
    text:'Polovina chatky kašle a smrká. Ty nechceš onemocnět.',
    otazka:'Vyber 3 věci, které pomáhají tělu být odolné.',
    moznosti:['dost spánku','léky na zásobu','pohyb venku','teplý čaj se spoustou cukru','mýt si ruce','vitamínové bonbóny místo jídla'],
    vyhodnot:function(sel){var d=['dost spánku','pohyb venku','mýt si ruce'];return sel.every(function(x){return d.indexOf(x)>=0;});},
    spravne_vyber:['dost spánku','pohyb venku','mýt si ruce'],
    dal:'ockovani',spatne:'chata_x'},
  chata_x:{typ:'text',vedlejsi:true,obr:'chata',nadpis:'Druhý den kýcháš i ty',
    text:'Ráno se probudíš ucpaný. Paní Lesná říká: „Léky tělo léčí, až když už jsi nemocný. Odolnost si buduješ jinak.“',
    spravne:'Odolnosti pomáhá <b>spánek, pohyb, pestré jídlo, mytí rukou, méně stresu a očkování</b>.',dal:'ockovani'},
  ockovani:{typ:'volba',R:'R10b',obr:'chata',nadpis:'Otázka u večeře',
    text:'U večeře se Ondra ptá: „K čemu je vlastně očkování?“',
    otazka:'Co mu odpovíš?',
    moznosti:[{t:'Tělo se seznámí s oslabenou nebo neškodnou částí původce nemoci a vyrobí si protilátky.',ok:true},
      {t:'Do těla se dostanou hotové léky, které nemoc zničí, kdyby někdy v budoucnu přišla, a vydrží tam celý život.',ok:false},
      {t:'Očkování dodá bílým krvinkám vitamíny, takže pak zvládnou každou nemoc.',ok:false},
      {t:'Očkování zabije v těle všechny bakterie, i ty užitečné.',ok:false}],
    dal:'MAPA',spatne:'ockovani_x'},
  ockovani_x:{typ:'text',vedlejsi:true,obr:'chata',nadpis:'Ondra se diví',
    text:'„To se mi nezdá,“ říká Ondra. Paní Lesná vám to vysvětlí.',
    spravne:'Očkování tělu ukáže <b>oslabenou nebo neškodnou podobu původce nemoci</b>. Tělo si vyrobí <b>protilátky</b> a příště se ubrání rychleji.',dal:'MAPA'},

  /* --- Rozhledna (finále) --- */
  kamen:{typ:'telefon',R:'R11',obr:'kamen',nadpis:'Pád z kamene',
    text:'V lese pod rozhlednou Ondra leze po velkém kameni, uklouzne a spadne. Leží, krvácí z hlavy a <b>nereaguje</b>. Paní Lesná je s druhou částí skupiny daleko.',
    otazka:'Vytoč na telefonu číslo, na které zavoláš, a stiskni Volat.',
    cisla:['155','112'],
    dal:'operator',spatne:'kamen_x'},
  kamen_x:{typ:'text',vedlejsi:true,obr:'telefon',nadpis:'Přepojují tě',
    text:'Dovoláš se jinam, než potřebuješ, a musí tě přepojit. Ztratili jste cenné minuty.',
    spravne:'Při vážném úrazu voláme <b>155</b> (záchranná služba) nebo <b>112</b> (jednotné evropské číslo). 150 jsou hasiči, 158 policie.',dal:'operator'},
  operator:{typ:'chat',R:'R12',obr:'telefon',nadpis:'Hovor s operátorem',
    text:'Dovolal ses na záchrannou službu. Operátor se bude ptát – odpovídej tak, aby vás záchranka co nejrychleji našla a věděla, co se děje.',
    kroky:[
      {o:'Záchranná služba. Kde přesně jste?',m:[{t:'V lese pod rozhlednou, u velkého kamene vedle cesty.',ok:true},{t:'Jmenuju se Míša, volám ze školy v přírodě – jsme v lese pod rozhlednou u velkého kamene.',ok:true},{t:'Jsme na výletě se školou, celá třída, a už jdeme strašně dlouho lesem, ani nevím, kterým směrem.',r:'Kde je ten výlet? Potřebuju místo – podívej se kolem sebe, co vidíš?'},{t:'Nevím, někde v lese.',r:'Rozhlédni se. Vidíš něco, podle čeho vás najdeme – cestu, ceduli, rozhlednu?'}]},
      {o:'Dobře, posílám pomoc. Co se stalo? Kdo je zraněný?',m:[{t:'Kamarád, je mu 11 let. Spadl z kamene, krvácí z hlavy a nereaguje.',ok:true},{t:'Stala se nehoda, je to hrozně vážné, přijeďte prosím co nejrychleji, hned teď!',r:'Už jedeme. Ale potřebuju vědět: kdo je zraněný, kolik mu je a jak na tom je?'},{t:'Kamarád je zraněný.',r:'Kolik je mu let? A jak je zraněný – reaguje na tebe, když na něj mluvíš?'}]},
      {o:'Je tam s vámi někdo dospělý?',m:[{t:'Ne, paní učitelka je s druhou skupinou daleko. Jsem tu s kamarády.',ok:true},{t:'To je jedno, hlavně přijeďte!',r:'Není to jedno – potřebuju vědět, kdo mi bude pomáhat. Je tam dospělý?'},{t:'Počkejte, zavěsím a nejdřív zavolám paní učitelce, ona bude vědět, co dělat.',r:'Nezavěšuj! Zůstaň se mnou na telefonu, já ti budu radit. Učitelce může zavolat někdo jiný.'}]}],
    vys:'Nejdůležitější je <b>místo</b> – kde přesně jste, aby vás záchranka našla. Pak <b>kdo je zraněný</b> (kolik mu je let) a <b>v jakém je stavu</b> (reaguje? dýchá? krvácí?). Představit se můžeš, ale není to nutné. Hovor neukončuj – operátor tě povede.',
    dal:'dycha',spatne:'operator_x'},
  operator_x:{typ:'text',vedlejsi:true,obr:'telefon',nadpis:'Operátor se musí doptávat',
    text:'„Kde přesně jste? Co se mu stalo? Je tam někdo dospělý?“ Operátor se musí doptávat a záchranka čeká.',
    spravne:'Operátorovi řekni nejdřív <b>kde přesně jste</b>, pak <b>kdo je zraněný (věk) a v jakém je stavu</b> a <b>kdo je s tebou</b>. Představit se můžeš, ale hlavní je místo.',dal:'dycha'},
  dycha:{typ:'dych',R:'R13',obr:'kamen',nadpis:'Dýchá?',
    text:'Operátor: „Dejte mu ruku na čelo, zakloňte hlavu a 10 sekund se dívejte, poslouchejte a cíťte, jestli dýchá. Sledujte hrudník.“',
    otazka:'Dýchá Ondra normálně?',
    moznosti:[{t:'Ne, nedýchá normálně.',ok:true},{t:'Ano, dýchá – viděl(a) jsem nádech.',ok:false}],
    dal:'kpr',spatne:'dycha_x'},
  dycha_x:{typ:'text',vedlejsi:true,obr:'telefon',nadpis:'Operátor tě opraví',
    text:'„Pozor! Jeden lapavý nádech za dlouhou chvíli není normální dýchání,“ řekne operátor.',
    spravne:'Když člověk <b>nedýchá normálně</b> (jen lapavě nebo vůbec), jedná se, jako by nedýchal.',dal:'kpr'},
  kpr:{typ:'volba',R:'R14',obr:'kpr',nadpis:'Co teď?',
    text:'Operátor je na telefonu (máš ho na hlasitém odposlechu).',
    otazka:'Co uděláš?',
    moznosti:[{t:'Začnu stlačovat hrudník podle pokynů operátora.',ok:true},
      {t:'Otočím ho do stabilizované polohy a budu čekat na záchranku.',ok:false},
      {t:'Posadím ho a podepřu mu záda, aby se mu lépe dýchalo.',ok:false},
      {t:'Dám mu napít vody, aby se probral.',ok:false}],
    dal:'kpr2',spatne:'kpr_x'},
  kpr_x:{typ:'text',vedlejsi:true,obr:'telefon',nadpis:'Operátor zasáhne',
    text:'„Ne! Nechte ho ležet na zádech na zemi a začněte stlačovat hrudník. Já vám budu říkat jak.“',
    spravne:'Kdo <b>nedýchá normálně</b>, potřebuje hned <b>stlačování hrudníku</b>. Stabilizovaná poloha je jen pro toho, kdo normálně dýchá.',dal:'kpr2'},
  kpr2:{typ:'volba',R:'R15',obr:'kpr',nadpis:'Jak tlačit',
    text:'Klečíš vedle Ondry.',
    otazka:'Kam dáš ruce a jak rychle tlačíš?',
    moznosti:[{t:'Doprostřed hrudníku, 100–120krát za minutu, dokud nepřijede záchranka.',ok:true},
      {t:'Doprostřed hrudníku, 60krát za minutu, s pauzou na odpočinek každou minutu.',ok:false},
      {t:'Na levou stranu hrudníku nad srdce, 100–120krát za minutu, asi 2 minuty.',ok:false},
      {t:'Na břicho pod žebry, 100krát za minutu, dokud se neprobere.',ok:false}],
    dal:'kpr_rytmus',spatne:'kpr2_x'},
  kpr2_x:{typ:'text',vedlejsi:true,obr:'kpr',nadpis:'Operátor počítá s tebou',
    text:'Operátor začne nahlas počítat: „Raz, dva, tři, čtyři…“ a pomůže ti najít správné místo.',
    spravne:'Ruce <b>doprostřed hrudníku</b>, tlačit <b>rychle: 100–120krát za minutu</b> a nepřestávat, <b>dokud nepřijede záchranka</b>.',dal:'kpr_rytmus'},
  kpr_rytmus:{typ:'rytmus',R:'R20',obr:'kpr',nadpis:'Tlač v rytmu',
    text:'Operátor: „Tlačte rychle a pravidelně, asi dvakrát za sekundu. Já začnu počítat a vy pokračujte sami.“',
    otazka:'Ťukej na červené tlačítko (nebo mezerník) v rytmu stlačování. Zelené pole na ukazateli = správné tempo.',
    vys:'Hrudník stlačujeme <b>100–120krát za minutu</b> – to je zhruba <b>dvakrát za sekundu</b>, pořád stejně rychle a bez přestávek, dokud nepřijede záchranka nebo dokud ti operátor neřekne jinak.',
    dal:'zaver_hovor',spatne:'kpr_rytmus_x'},
  kpr_rytmus_x:{typ:'text',vedlejsi:true,obr:'kpr',nadpis:'Operátor tě vede',
    text:'Operátor počítá s tebou: „Raz, dva, tři, čtyři… trochu rychleji / trochu pomaleji.“ Po chvíli to máš.',
    spravne:'Hrudník stlačujeme <b>100–120krát za minutu</b> – zhruba <b>dvakrát za sekundu</b>. Pomalé tlačení krev neposune dost rychle, příliš rychlé je zase moc mělké.',dal:'zaver_hovor'},
  zaver_hovor:{typ:'volba',R:'R16',obr:'konec',nadpis:'Záchranka přijíždí',
    text:'Slyšíš sirénu. Záchranáři přebírají Ondru. Telefon máš pořád u ucha.',
    otazka:'Kdo ukončí telefonát?',
    moznosti:[{t:'Operátor.',ok:true},{t:'Já, jakmile řeknu, kde jsme.',ok:false},{t:'Já, jakmile uvidím záchranku.',ok:false}],
    dal:'konec',spatne:'zaver_x'},
  zaver_x:{typ:'text',vedlejsi:true,obr:'telefon',nadpis:'Málem jsi zavěsil',
    text:'Kdyby ses odpojil dřív, operátor by ti nemohl radit, co dělat.',
    spravne:'Hovor <b>ukončuje operátor</b>. Do té doby tě vede a radí.',dal:'konec'},
  /* --- Hřiště u jídelny --- */
  nos:{typ:'volba',R:'R17',obr:'nos',nadpis:'Krev z nosu',
    text:'Při vybíjené dostane Bára míčem do obličeje a z nosu jí začne téct krev.',
    otazka:'Co jí poradíš?',
    moznosti:[{t:'Sednout si, předklonit hlavu a asi 10 minut pevně mačkat měkkou část nosu.',ok:true},
      {t:'Zaklonit hlavu, aby krev netekla ven, a chvíli tak počkat, než se krvácení samo zastaví.',ok:false},
      {t:'Lehnout si na záda a dát si na čelo mokrý šátek.',ok:false},
      {t:'Pořádně se vysmrkat, dokud krev nepřestane téct.',ok:false}],
    dal:'MAPA',spatne:'nos_x'},
  nos_x:{typ:'text',vedlejsi:true,obr:'nos',nadpis:'Krev teče do krku',
    text:'Báře teče krev do krku, kašle a je jí špatně. Paní Lesná ji posadí a předkloní.',
    spravne:'Při krvácení z nosu <b>sedíme s hlavou v předklonu</b> a <b>mačkáme měkkou část nosu asi 10 minut</b>. Hlavu nezakláníme – krev by tekla do krku. Když krvácení ani po 10–15 minutách mačkání nepřestane, je potřeba k lékaři.',dal:'MAPA'},
  leky:{typ:'volba',R:'R18',obr:'leky',nadpis:'Prášek od kamarádky',
    text:'Večer Báru bolí hlava. Kamarádka jí nabídne svůj prášek, který si vozí z domova.',
    otazka:'Co by Bára měla udělat?',
    moznosti:[{t:'Prášek si nevzít a o bolesti hlavy říct paní Lesné.',ok:true},
      {t:'Vzít si jen půlku, to přece nemůže uškodit.',ok:false},
      {t:'Vzít si ho, když ho kamarádka bere často a pomáhá jí.',ok:false},
      {t:'Zapít ho sladkým čajem, aby zabral rychleji.',ok:false}],
    dal:'MAPA',spatne:'leky_x'},
  leky_x:{typ:'text',vedlejsi:true,obr:'leky',nadpis:'Paní Lesná zpozorní',
    text:'Paní Lesná si prášek prohlédne: „Tenhle lék není pro tebe. Nevíme, jestli ti nemůže ublížit.“',
    spravne:'Léky od kamarádů si <b>nebereme</b> – lék, který pomáhá jednomu, může druhému ublížit. O bolesti řekneme <b>dospělému</b>.',dal:'MAPA'},

  /* --- Houpačky --- */
  hlava:{typ:'volba',R:'R19',obr:'hlava',nadpis:'Pád z houpačky',
    text:'Tadeáš spadne z houpačky a uhodí se do hlavy. Za chvíli říká, že je mu špatně, jednou zvrací a je divně ospalý.',
    otazka:'Co uděláš?',
    moznosti:[{t:'Hned to řeknu dospělému – po úderu do hlavy je zvracení a ospalost důvod jít k lékaři.',ok:true},
      {t:'Necháme ho jít spát, ráno to bude lepší.',ok:false},
      {t:'Dáme mu napít a za chvíli může zase na houpačku.',ok:false},
      {t:'Dáme mu na hlavu studený obklad a necháme ho chvíli ležet, ale dospělým nic neřekneme, ať nemá průšvih.',ok:false}],
    dal:'MAPA',spatne:'hlava_x'},
  hlava_x:{typ:'text',vedlejsi:true,obr:'hlava',nadpis:'Tadeášovi je hůř',
    text:'Tadeáš je čím dál ospalejší. Když to konečně zjistí paní Lesná, hned volá lékaře.',
    spravne:'Po úderu do hlavy hlídáme varovné znaky: <b>zvracení, silnou bolest hlavy, ospalost, zmatenost</b>. Když se objeví, musí to hned vědět <b>dospělý</b> a zajistit lékaře (případně volat 155).',dal:'MAPA'},
  konec:{typ:'konec',obr:'konec'}
};
var MOZ_ZANET = [{t:'Zánět – bílé krvinky v ráně bojují s bakteriemi.',ok:true},
  {t:'Strup – krevní destičky ránu uzavírají, a proto je teplá.',ok:false},
  {t:'Alergie – kůže reaguje na náplast.',ok:false},
  {t:'Modřina – pod kůží se rozlila krev.',ok:false}];
SCENY.zanet.moznosti = MOZ_ZANET; SCENY.zanet_ok.moznosti = MOZ_ZANET;
var FINALE = ['R11','R12','R13','R14','R15','R20','R16'];
SCENY.pes3.vys='Při strachu tělo spustí poplach: buší srdce, zrychlí se dech, ztuhnou svaly nebo se třesou ruce. Je to normální reakce těla na nebezpečí.';
var POSTAVY = [
  {k:'p_ondra',jm:'Ondra',t:'Kamarád ze třídy v oranžové bundě. Odvážný, všude leze první – někdy až moc.'},
  {k:'p_bara',jm:'Bára',t:'Kamarádka ve fialové mikině. Ráda hraje vybíjenou a nebojí se pomoct.'},
  {k:'p_tadeas',jm:'Tadeáš',t:'Kluk v tyrkysové bundě. Klidný, ale na houpačkách se houpe nejvýš ze všech.'},
  {k:'lesna',jm:'paní Lesná',t:'Vaše průvodkyně na škole v přírodě. Umí první pomoc a pomůže, když je poblíž. Někdy ale bude daleko – a pak záleží na tobě.'}];
var AVATARY = [{k:'av_cerveny',jm:'Červený záchranář',barva:'#c62828'},{k:'av_zluty',jm:'Žlutá záchranářka',barva:'#f9a825'},{k:'av_zeleny',jm:'Zelená záchranářka',barva:'#2e7d32'},{k:'av_modry',jm:'Modrý záchranář',barva:'#1f5fa8'}];
var NALEPKY = {kopec:['🥾','Vytrvalec'],cvicna:['🕵️','Detektiv chyb'],vrchol:['🧭','Luštitel'],osetrovna:['🏐','Míčový hrdina'],sterk:['🩹','Ošetřovatel'],zahrada:['🐕','Klidná hlava'],ohniste:['🔥','Chladič popálenin'],vecer:['💊','Opatrný'],les:['🌲','Lesní záchranář'],louka:['🔍','Lovec klíšťat'],pochod:['👟','Strážce nohou'],hriste:['🧠','Strážce hlavy'],chatka:['🧼','Odolný'],rozhledna:['❤️','Zachránce']};
var PORADI_R = ['R0','R1','R2','R3','R4','R5a','R5b','R5t','R5','R6','R7','R8','R9','R9b','R10','R10b','R17','R18','R19','R21','R11','R12','R13','R14','R15','R20','R16'];
var NHS_RANY=['NHS: Cuts and grazes','https://www.nhs.uk/conditions/cuts-and-grazes/'], STRES=[['Harvard Health: Fight, Flight, or Freeze','https://www.health.harvard.edu/mindscape/for-young-people/brain-body-connection/fight-flight-or-freeze'],['Kids Helpline: Why do I freak out?','https://kidshelpline.com.au/teens/issues/why-do-i-freak-out']], KPR=['Resuscitation Council UK: Adult basic life support (ERC 2025)','https://www.resus.org.uk/professional-library/2025-resuscitation-guidelines/adult-basic-life-support-guidelines'], HZS=['HZS ČR: Tísňová linka 112 – kdy a jakou pomoc přivolat','https://hzscr.gov.cz/soubor/tisnova-linka-112-kdy-a-jakou-pomoc-privolat-pdf.aspx'];
var ZDROJE = {
  R0:[['Vyhláška č. 106/2001 Sb., příloha 4 (lékárnička zotavovací akce)','https://www.zakonyprolidi.cz/cs/2001-106']],
  R1:[['KidsHealth: Heart & Circulatory System','https://kidshealth.org/en/kids/heart.html']],
  R2:[['KidsHealth: Lungs & Respiratory System','https://kidshealth.org/en/kids/lungs.html']],
  R3:[NHS_RANY], R4:[NHS_RANY],
  R5a:STRES, R5b:STRES, R5t:STRES, R5:STRES,
  R6:[['NHS: Burns and scalds – treatment','https://www.nhs.uk/conditions/burns-and-scalds/treatment/'],['Cleveland Clinic: How to treat a burn','https://health.clevelandclinic.org/how-to-treat-a-burn']],
  R7:[['SZÚ: Nebezpečná klíšťata','https://szu.cz/wp-content/uploads/2023/10/Kratke-intervence_Nebezpecna-klistata-8A_8B-16_18.pdf']],
  R8:[['NHS: Blisters','https://www.nhs.uk/conditions/blisters/']],
  R9:[['NHS: Sprains and strains','https://www.nhs.uk/conditions/sprains-and-strains/']],
  R9b:[['HealthLinkBC: How to apply a compression wrap for a sprained ankle','https://healthlinkbc.ca/node/8028']],
  R21:[['NHS: Nosebleed','https://www.nhs.uk/conditions/nosebleed/'],['NHS: Sprains and strains','https://www.nhs.uk/conditions/sprains-and-strains/'],['NHS: Burns and scalds – treatment','https://www.nhs.uk/conditions/burns-and-scalds/treatment/']],
  R10:[['CDC: Hygiene and respiratory viruses prevention','https://www.cdc.gov/respiratory-viruses/prevention/hygiene.html']],
  R10b:[['WHO: What is vaccination?','https://www.who.int/news-room/questions-and-answers/item/vaccines-and-immunization-what-is-vaccination']],
  R11:[['Portál občana: Tísňové volání','https://portal.gov.cz/sluzby-vs/tisnove-volani-S2824']],
  R12:[HZS], R13:[KPR], R14:[KPR], R15:[KPR], R20:[KPR], R16:[HZS],
  R17:[['NHS: Nosebleed','https://www.nhs.uk/conditions/nosebleed/']],
  R18:[['MedlinePlus: Medicine safety and children','https://medlineplus.gov/ency/patientinstructions/000619.htm']],
  R19:[['NHS: Head injury and concussion','https://www.nhs.uk/conditions/head-injury-and-concussion/']]
};
function scenaR(R){var p=hrac.prvni[R];if(p&&p.sid&&SCENY[p.sid])return p.sid;for(var k in SCENY){if(SCENY[k].R===R&&!SCENY[k].vedlejsi)return k;}for(var k2 in SCENY){if(SCENY[k2].R===R)return k2;}}
function spravnaOdpoved(s){
  if(s.typ==='telefon') return s.cisla.join(' nebo ');
  if(s.typ==='chat') return s.kroky.map(function(k){return '„'+esc(k.m.filter(function(x){return x.ok;})[0].t)+'“';}).join(' → ');
  if(s.typ==='chyby') return 'zakloněná hlava při krvácení z nosu, led přímo na kůži, máslo na popálenině';
  if(s.typ==='dych') return 'Ne, nedýchá normálně (jen jeden lapavý nádech za 10 sekund).';
  if(s.typ==='rytmus') return '100–120 stlačení za minutu, pravidelně (zhruba dvakrát za sekundu)';
  if(s.typ==='volba') return s.moznosti.filter(function(o){return o.ok;}).map(function(o){return esc(o.t);}).join(' nebo ');
  if(s.typ==='poradi') return s.spravne_poradi.map(esc).join(' → ')+(s.spravne_alt?' (nebo: '+s.spravne_alt.map(esc).join(' → ')+')':'');
  if(s.typ==='vice') return s.R==='R0'?'Kterékoli 6 z: '+LEK_DOBRE.map(esc).join(', '):s.spravne_vyber.map(esc).join(', ');
  return 'Tady není správná ani špatná odpověď – šlo o tvůj vlastní popis.';
}
function vysvetleni(s){var x=s.vys||(s.spatne&&SCENY[s.spatne]&&SCENY[s.spatne].spravne)||'';return typeof x==='function'?x():x;}
function souhrn(){
  var hrane=[], nehrane=[];
  PORADI_R.forEach(function(R){(hrac.prvni[R]?hrane:nehrane).push(R);});
  function polozka(R){
    var s=SCENY[scenaR(R)], p=hrac.prvni[R];
    var znak=!p?'○':p.ok===true?'✓':p.ok===false?'✗':'✎', body=!p?'nehráno':p.ok===true?'1 bod':p.ok===false?'0 bodů':'bez bodů';
    return '<details class="sh'+(p&&p.ok===false?' sh-chyba':'')+'"><summary><span class="znak">'+znak+'</span> '+esc(NAZVY_R[R])+' <span class="male">· '+body+'</span></summary>'+
      '<p><b>Otázka:</b> '+(typeof s.text==='function'?'':s.text+' ')+(s.otazka||'')+'</p>'+
      (p?'<p><b>Tvoje první odpověď:</b> '+esc(p.volba)+'</p>':'')+
      '<p><b>Správně:</b> '+spravnaOdpoved(s)+'</p>'+
      (vysvetleni(s)?'<p><b>Proč:</b> '+vysvetleni(s)+'</p>':'')+
      '<p class="male"><b>Zdroje:</b> '+(ZDROJE[R]||[]).map(function(z){return '<a href="'+z[1]+'" target="_blank" rel="noopener">'+esc(z[0])+'</a>';}).join(' · ')+'</p></details>';
  }
  return '<h2>Shrnutí výpravy</h2>'+
    '<details class="sh"><summary><span class="znak">ℹ</span> Jak se počítají body a zdraví</summary><ul>'+
    '<li><b>Body:</b> 1 bod za každé rozhodnutí, které máš správně <b>napoprvé</b>. Popis vlastními slovy (✎) se nepočítá.</li>'+
    '<li><b>Zdraví skupiny:</b> za správnou odpověď +2 %, za chybu −8 %, ve finále u rozhledny −13 %. Nikdy neklesne pod 5 %.</li>'+
    '<li><b>Odznak:</b> zlatý = aspoň 90 % odpovědí správně a zdraví aspoň 75 %, stříbrný = aspoň 70 % a zdraví aspoň 45 %, jinak bronzový.</li></ul></details>'+
    '<p class="male">Rozklikni rozhodnutí a podívej se na správnou odpověď. ✓ správně · ✗ chyba · ✎ vlastní popis · ○ sem jsi nešel</p>'+
    hrane.map(polozka).join('')+
    (nehrane.length?'<h3>Místa, kam jsi nešel</h3>'+nehrane.map(polozka).join(''):'');
}
var NAZVY_R = {R0:'lékárnička',R1:'dech při výšlapu',R2:'cesta kyslíku',R3:'ošetření rány',R4:'zánět',R5a:'tři reakce na nebezpečí',R5b:'kterou reakci zažívá',R5t:'popis vlastními slovy',R5:'jak se uklidnit',R6:'popálenina',R7:'klíště',R8:'puchýř',R9:'kotník',R10:'odolnost',R10b:'očkování',R11:'číslo 155/112',R12:'co říct operátorovi',R13:'dýchá normálně?',R14:'co udělat',R15:'stlačování hrudníku',R16:'kdo ukončí hovor',R17:'krev z nosu',R18:'cizí léky',R19:'úraz hlavy',R20:'rytmus stlačování',R9b:'obvaz kotníku',R21:'najdi 3 chyby'};

/* ---------- stav ---------- */
var hrac = {avatar:'',vMiste:'',mistoOk:{},mistoR:{},zdraviMisto:{},nalepky:[],novaNalepka:null,zdraviPred:100,posledni:null,barva:'#1f5fa8',lek:[],prvni:{},body:0,odpovezeno:0,zdravi:100,mista:[],kde:'chatka',sezeni:'',start:''};
var fronta = [], odesila = false, uloz_ok = true;
var jeServer = true; /* v11: bez serveru – výsledek se předává průvodci QR kódem nebo odkazem (prouzek „Ukázka“ se nezobrazuje) */

function el(id){return document.getElementById(id);}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function zamichat(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=a[i];a[i]=a[j];a[j]=t;}return a;}

function zapis(R, volba, ok){
  if(hrac.prvni[R]) return;            /* platí jen první volba */
  hrac.prvni[R] = {volba:volba, ok:ok, sid:hrac.scena};
  var pred=hrac.zdravi;
  if(ok===true){hrac.body++;hrac.zdravi=Math.min(100,hrac.zdravi+2);}
  if(ok!==null) hrac.odpovezeno++;
  if(ok===false && hrac.vMiste) hrac.mistoOk[hrac.vMiste]=false;
  if(hrac.vMiste && ok!==null){(hrac.mistoR[hrac.vMiste]=hrac.mistoR[hrac.vMiste]||[]).push(R);}
  if(ok===false){hrac.zdravi=Math.max(5,hrac.zdravi-(FINALE.indexOf(R)>=0?13:8));}
  hrac.posledni={R:R,ok:ok,zmena:hrac.zdravi-pred};
  ulozPrubeh();
}
function odeslat(){}
function stavUlozeni(){}


/* ---------- v11: výsledek bez serveru (QR kód / odkaz) ---------- */
var KLIC_AKT='zv_rozehrano', KLIC_HOT='zv_vysledky';
function ls(k,v){try{if(v===undefined)return JSON.parse(localStorage.getItem(k)||'null');if(v===null)localStorage.removeItem(k);else localStorage.setItem(k,JSON.stringify(v));}catch(e){return null;}}
var DICT=null;
function slovnik(){ /* všechny texty scén v pevném pořadí – odpověď se kóduje číslem textu */
  if(DICT)return DICT; var idx=new Map(),list=[];
  (function walk(o){ if(typeof o==='string'){if(!idx.has(o)){idx.set(o,list.length);list.push(o);}return;}
    if(Array.isArray(o)){o.forEach(walk);return;} if(o&&typeof o==='object')Object.keys(o).forEach(function(k){walk(o[k]);}); })(SCENY);
  DICT={list:list,idx:idx}; return DICT;
}
function vysledek(){
  var k=[];
  Object.keys(hrac.prvni).forEach(function(R){var p=hrac.prvni[R],v=String(p.volba),sep=v.indexOf(' → ')>=0?'>':'|';
    var t=v.split(sep==='>'?' → ':' | ').map(function(x){var i=slovnik().idx.get(x);return i===undefined?x.slice(0,300):i;});
    k.push([R,p.ok===true?1:p.ok===false?0:2,sep,t]);});
  return {f:1,v:VERZE,j:hrac.jmeno||'?',t:hrac.start||new Date().toISOString(),h:hrac.konec?1:0,b:hrac.body,m:hrac.odpovezeno,z:hrac.zdravi,o:hrac.odznak||'',n:bezne(),k:k};
}
function ulozPrubeh(){ if(hrac.sezeni&&!hrac.konec) ls(KLIC_AKT,vysledek()); }
function ulozHotovo(){ var v=vysledek(),l=ls(KLIC_HOT)||[]; l=l.filter(function(x){return x.t!==v.t;}); l.push(v); ls(KLIC_HOT,l.slice(-5)); ls(KLIC_AKT,null); }
function b64u(a){var s='';for(var i=0;i<a.length;i++)s+=String.fromCharCode(a[i]);return btoa(s).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'');}
function zb64u(s){s=s.replace(/-/g,'+').replace(/_/g,'/');while(s.length%4)s+='=';var b=atob(s),a=new Uint8Array(b.length);for(var i=0;i<b.length;i++)a[i]=b.charCodeAt(i);return a;}
function zakoduj(obj){
  var txt=new TextEncoder().encode(JSON.stringify(obj));
  if(typeof CompressionStream==='undefined') return Promise.resolve('0'+b64u(txt));
  return new Response(new Blob([txt]).stream().pipeThrough(new CompressionStream('deflate-raw'))).arrayBuffer().then(function(ab){return '1'+b64u(new Uint8Array(ab));});
}
function dekoduj(kod){
  kod=String(kod).trim(); var m=kod.match(/[#&?]r=([01][A-Za-z0-9_-]+)/); if(m)kod=m[1];
  if(!/^[01][A-Za-z0-9_-]{10,}$/.test(kod)) return Promise.reject(new Error('Tohle není kód výsledku ze Záchranářské výpravy.'));
  var a; try{a=zb64u(kod.slice(1));}catch(e){return Promise.reject(new Error('Kód je poškozený (chybí část?).'));}
  var p=kod[0]==='0'?Promise.resolve(a):(typeof DecompressionStream==='undefined'?Promise.reject(new Error('Tento prohlížeč neumí kód rozbalit – otevři stránku v Chrome nebo Edge.')):
    new Response(new Blob([a]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer().then(function(ab){return new Uint8Array(ab);}));
  return p.then(function(u){var o=JSON.parse(new TextDecoder().decode(u));if(!o||o.f!==1||!Array.isArray(o.k))throw new Error('Kód nemá správný obsah.');return o;})
    .catch(function(e){throw (e&&/Kód|prohlížeč/.test(e.message))?e:new Error('Kód je poškozený (chybí část?).');});
}
function volbaText(t,sep){var d=slovnik().list;return t.map(function(x){return typeof x==='number'?(d[x]!==undefined?d[x]:'?'):x;}).join(sep==='>'?' → ':' | ');}
function adresaPruvodce(){return new URL('pruvodce.html',location.href.split('#')[0]).href;}
function kopiruj(t,btn){
  var hotovo=function(){if(btn){var p=btn.textContent;btn.textContent='✔ Zkopírováno';setTimeout(function(){btn.textContent=p;},2000);}};
  if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(t).then(hotovo,function(){nouzove();});}else nouzove();
  function nouzove(){var a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();try{document.execCommand('copy');hotovo();}catch(e){}a.remove();}
}
function ukazKod(data,cil,konec){
  zakoduj(data).then(function(kod){
    var url=adresaPruvodce()+'#r='+kod, qr=qrcode(0,'L'); qr.addData(url); qr.make();
    window._posledniOdkaz=url;
    el(cil).innerHTML='<h2>📨 Pošli výsledek průvodci</h2><p>'+(konec?'Hotovo! ':'')+'Ukaž průvodci tento QR kód, nebo zkopíruj odkaz a pošli mu ho (např. do chatu nebo e-mailem).</p>'+
      '<div class="qr" role="img" aria-label="QR kód s výsledkem">'+qr.createSvgTag({cellSize:4,margin:4,scalable:true})+'</div>'+
      '<p class="stred"><b>'+esc(data.j)+'</b> · '+(data.h?'dohraná hra':'nedohraná hra')+' · '+data.k.length+' úkolů</p>'+
      '<p class="stred"><button class="v" onclick="kopiruj(window._posledniOdkaz,this)">📋 Zkopírovat odkaz</button></p>'+
      '<details><summary>Odkaz jako text</summary><textarea class="kodtext" readonly rows="4" onclick="this.select()">'+esc(url)+'</textarea></details>'+
      (konec?'<p class="male">Výsledek zůstane uložený i v tomto prohlížeči – na úvodní obrazovce ho najdeš pod „Moje výsledky“.</p><p class="stred"><button class="v" onclick="location.reload()">🔁 Hrát znovu</button></p>':'');
  }).catch(function(){el(cil).innerHTML='<p class="chyba">Kód se nepodařilo vytvořit. Zavolej průvodce.</p>';});
}
function ulozeneVysledky(){
  var akt=ls(KLIC_AKT), hot=ls(KLIC_HOT)||[]; if(!akt&&!hot.length) return '';
  var pol=[]; if(akt)pol.push(['akt',akt,'nedohraná hra']); hot.slice().reverse().forEach(function(v,i){pol.push([String(hot.length-1-i),v,'dohraná hra']);});
  return '<details class="moje"><summary>Moje výsledky z tohoto zařízení</summary><p class="male">Když se hra zavřela dřív, než jsi poslal(a) výsledek, najdeš ho tady.</p>'+
    pol.map(function(p){var d=new Date(p[1].t);return '<p><button class="v" onclick="ukazUlozeny(\''+p[0]+'\')">'+esc(p[1].j)+' – '+p[2]+' ('+d.toLocaleDateString('cs-CZ')+' '+d.toLocaleTimeString('cs-CZ',{hour:'2-digit',minute:'2-digit'})+')</button></p>';}).join('')+'<div id="moje_kod"></div></details>';
}
function ukazUlozeny(k){var v=k==='akt'?ls(KLIC_AKT):(ls(KLIC_HOT)||[])[+k];if(v)ukazKod(v,'moje_kod',false);}

/* ---------- zdraví skupiny ---------- */
function stavZdravi(){var z=hrac.zdravi;return z>=70?['dobré','#2e7d32']:z>=40?['unavená skupina','#f9a825']:['skupina potřebuje odpočinek','#c62828'];}
function zdraviHtml(){
  var s=stavZdravi();
  return '<div class="zdravi"><span>Zdraví skupiny</span><div class="hp" role="meter" aria-valuemin="0" aria-valuemax="100" aria-valuenow="'+hrac.zdravi+'" aria-label="Zdraví skupiny"><i data-w="'+hrac.zdravi+'" style="width:'+hrac.zdraviPred+'%;background:'+s[1]+'"></i></div><b>'+hrac.zdravi+' %</b><span class="male">'+s[0]+'</span></div>';
}

/* ---------- vykreslení ---------- */
var poradi_vyber=[], vice_vyber=[];
function lista(){
  return '<div class="lista">'+zdraviHtml()+'</div>';
}
function zmenaText(){var p=hrac.posledni;if(!p)return '';return p.zmena>0?' (+'+p.zmena+' %)':p.zmena<0?' ('+p.zmena+' %)':'';}
function hlavicka(s){
  var t = typeof s.text==='function'? s.text(): (s.text||'');
  var ban='';
  if(s.vedlejsi && hrac.posledni && hrac.posledni.ok===false && !hrac.posledni.ukazano){hrac.posledni.ukazano=true;ban='<div class="hodnoceni spatne" role="status"><b>✗ Tohle nebylo správně.</b> Zdraví skupiny: '+hrac.zdravi+' %'+zmenaText()+'. Podívej se, co se stalo.</div>';}
  return (jeServer?'':'<div class="prouzek">Ukázka pro průvodce – výsledky se neukládají.</div>')+ban+
    (s.obr?'<div class="obr">'+obrazek(s.obr)+'</div>':'')+
    '<div class="'+(s.vedlejsi?'vedlejsi':'')+'"><h2>'+s.nadpis+'</h2><p>'+t+'</p>'+(s.pred?s.pred():'')+'</div>';
}
function vykresli(h){el('hra').innerHTML=h;requestAnimationFrame(function(){requestAnimationFrame(function(){document.querySelectorAll('.hp>i').forEach(function(i){i.style.width=i.getAttribute('data-w')+'%';});hrac.zdraviPred=hrac.zdravi;});});}
function hodnoceni(id){
  var s=SCENY[id], vys=s.vys||(SCENY[s.spatne]&&SCENY[s.spatne].spravne)||'';
  var popis = s.typ==='popis';
  var h = lista()+'<div class="karta">'+(jeServer?'':'<div class="prouzek">Ukázka pro průvodce – výsledky se neukládají.</div>')+
    (s.obr?'<div class="obr">'+obrazek(s.obr)+'</div>':'')+
    (popis?'<div class="hodnoceni dobre" role="status"><b>✎ Díky, tvůj popis je zapsaný.</b></div>':'<div class="hodnoceni dobre" role="status"><b>✓ Správně!</b> Zdraví skupiny: '+hrac.zdravi+' %'+zmenaText()+'.</div>')+
    '<div class="spravne"><b>'+(popis?'Co se v těle děje:':'Proč je to tak:')+'</b> '+vys+'</div>'+
    '<button class="dal" onclick="jdi(\''+s.dal+'\')">'+(s.dal==='MAPA'?'Na mapu 🗺':'Pokračovat ▶')+'</button></div>';
  window.scrollTo(0,0); vykresli(h);
}
function jdi(id){
  if(id==='MAPA'){return hrac.vMiste&&!MISTA[hrac.vMiste].final?mistoHotovo():mapa();}
  var s = SCENY[id]; window.scrollTo(0,0); if(s.R) hrac.scena=id;
  var h = lista()+'<div class="karta">';
  if(s.typ==='uvod'){
    h += '<div class="obr">'+obrazek('start')+'</div><p class="vitej">Vítej, záchranáři!</p><h1>Záchranářská výprava</h1>'+
      '<p>Jedeš se třídou na školu v přírodě. Budeš <b>záchranář skupiny</b>: kamarádům se budou dít různé nehody a ty rozhodneš, co udělat. Ukaž, co ses v projektu naučil(a)!</p>'+
      '<h2>Jak se hraje</h2><ul class="pravidla">'+
      '<li><span class="ik-p">🗺️</span><div><b>Mapa.</b> Po každém místě si vybereš, kam půjdete dál. Projdi aspoň '+MIN_MIST+' z '+POCET_MIST+' míst – pak se otevře <b>rozhledna s finále</b>.</div></li>'+
      '<li><span class="ik-p">☝️</span><div><b>Počítá se první odpověď.</b> Nejdřív si v klidu přečti, rozmysli se a teprve pak klikni. Po každé odpovědi uvidíš vysvětlení.</div></li>'+
      '<li><span class="ik-p">❤️</span><div><b>Zdraví skupiny.</b> Správná odpověď přidá 2 %, chyba ubere 8 % (ve finále 13 %).</div></li>'+
      '<li><span class="ik-p">⭐</span><div><b>Nálepky.</b> Za každé místo, kde všechno vyřešíš napoprvé správně, dostaneš nálepku do alba.</div></li>'+
      '<li><span class="ik-p">🥇</span><div><b>Odznak.</b> Na konci podle odpovědí a zdraví skupiny získáš zlatého, stříbrného nebo bronzového záchranáře a uvidíš shrnutí všech úkolů.</div></li></ul>'+
      '<h2>Kdo hraje?</h2><label class="otazka" for="jmeno">Napiš své křestní jméno a první písmeno příjmení (např. Ema K.)</label>'+'<input id="jmeno" class="jmeno" maxlength="40" autocomplete="off" value="'+esc(hrac.jmeno||'')+'" oninput="el(\'start\').disabled=this.value.trim().length<2" onkeydown="if(event.key===\'Enter\'&&!el(\'start\').disabled)el(\'start\').click()">'+'<button class="dal" id="start" '+((hrac.jmeno||'').length<2?'disabled ':'')+'onclick="hrac.jmeno=el(\'jmeno\').value.trim().replace(/\\s+/g,\' \');jdi(\'postavy\')">Jdu do toho ▶</button>'+ulozeneVysledky();
  } else if(s.typ==='postavy'){
    h += (jeServer?'':'<div class="prouzek">Ukázka pro průvodce – výsledky se neukládají.</div>')+'<h2>Kdo jede s tebou</h2><p>Na škole v přírodě budeš <b>záchranář skupiny</b>. Tihle lidé tě budou provázet celou výpravou:</p><div class="postavy">'+
      POSTAVY.map(function(p){return '<div class="postava">'+(foto(p.k)?'<img src="'+foto(p.k)+'" alt="">':'')+'<div><b>'+p.jm+'</b><p>'+p.t+'</p></div></div>';}).join('')+'</div>'+
      '<button class="dal" onclick="jdi(\'avatar\')">Dál ▶</button>';
  } else if(s.typ==='avatar'){
    h += (jeServer?'':'<div class="prouzek">Ukázka pro průvodce – výsledky se neukládají.</div>')+'<h2>Vyber si svého záchranáře</h2><p>Takhle budeš vypadat na mapě.</p><div class="avatary">'+
      AVATARY.map(function(a){return '<button class="avatar" aria-pressed="'+(hrac.avatar===a.k)+'" onclick="hrac.avatar=\''+a.k+'\';hrac.barva=\''+a.barva+'\';jdi(\'avatar\')">'+(foto(a.k)?'<img src="'+foto(a.k)+'" alt="">':'<span style="width:110px;height:110px;border-radius:50%;background:'+a.barva+'"></span>')+'<span>'+a.jm+'</span></button>';}).join('')+'</div>'+
      '<button class="dal" '+(hrac.avatar?'':'disabled ')+'onclick="zacni()">Začít výpravu ▶</button>';
  } else if(s.typ==='najdi'){
    h += hlavicka(s).replace('<div class="obr">'+obrazek(s.obr)+'</div>','')+'<div class="obr hledej" id="hledej" onclick="hledej(event,\''+id+'\')">'+obrazek(s.obr)+'</div><p class="male" id="hledej_info" role="status">Klikni přímo na klíště.</p>';
  } else if(s.typ==='telefon'){
    tel_cislo='';
    h += hlavicka(s)+'<p class="otazka">'+s.otazka+'</p><div class="displej" id="displej" aria-live="polite">&nbsp;</div><div class="klavesnice">'+
      ['1','2','3','4','5','6','7','8','9','⌫','0','📞'].map(function(c){return c==='📞'?'<button aria-label="Volat" style="background:var(--zelena);color:#fff" onclick="volej(\''+id+'\')">📞</button>':c==='⌫'?'<button aria-label="smazat" onclick="tel(\'x\')">⌫</button>':'<button onclick="tel(\''+c+'\')">'+c+'</button>';}).join('')+'</div>';
  } else if(s.typ==='rytmus'){
    ryt={casy:[],hotovo:false,id:id};
    h += hlavicka(s)+'<p class="otazka">'+s.otazka+'</p><div class="rytmus"><div style="display:flex;gap:8px" aria-hidden="true">'+[0,1,2,3].map(function(i){return '<span class="pulz" id="pz'+i+'"></span>';}).join('')+'</div>'+
      '<p class="male" id="ryt_stav" role="status">Až budeš připravený(á), stiskni Start. Operátor napočítá do čtyř a pak ťukáš ty.</p>'+
      '<button class="dal" id="ryt_start" onclick="rytmusStart()">▶ Start</button>'+
      '<button class="tlac" id="tlac" disabled onpointerdown="tukni(event)">TLAČ</button>'+
      '<div class="tempo" aria-hidden="true"><div class="pasmo" style="left:'+((100-60)/120*100)+'%;width:'+(20/120*100)+'%"></div><div class="ruc" id="ruc" style="left:0"></div></div>'+
      '<p class="male" style="display:flex;justify-content:space-between;width:100%;max-width:420px;margin:0"><span>pomalu</span><span>správně</span><span>rychle</span></p>'+
      '<p id="ryt_pocet">Stlačení: 0 / 30</p></div>';
  } else if(s.typ==='chat'){
    chat={krok:0,chyba:false,prvni:[],id:id};
    h += hlavicka(s)+'<div class="chat" id="chat" aria-live="polite"></div><div class="volby" id="chat_volby"></div>';
    setTimeout(chatKrok,300);
  } else if(s.typ==='dych'){
    h += hlavicka(s).replace('<div class="obr">'+obrazek(s.obr)+'</div>','')+'<div class="dych" aria-hidden="true">'+dychSvg()+'</div>'+
      '<div class="tempo" style="max-width:none;height:14px"><div class="pasmo" id="dych_cas" style="left:0;width:0;background:var(--modra)"></div></div>'+
      '<p class="male" id="dych_stav" role="status">👀 Sleduj Ondrův hrudník a pusu… 10 sekund</p><div id="dych_volby"></div>';
    setTimeout(function(){dychStart(id);},300);
  } else if(s.typ==='chyby'){
    chyby={nalez:[],vedle:0,id:id};
    h += hlavicka(s).replace('<div class="obr">'+obrazek(s.obr)+'</div>','')+'<p class="otazka">'+s.otazka+' <span class="male" id="chyby_pocet">(nalezeno 0 ze 3)</span></p><div class="obr hledej" id="hledej" onclick="hledejChybu(event)">'+obrazek(s.obr)+'</div><div class="popisky">'+s.popisky.map(function(p){return '<p>'+p+'</p>';}).join('')+'</div><div id="chyby_info" role="status"></div>';
  } else if(s.typ==='volba'){
    var m = zamichat(s.moznosti.map(function(o,i){return {t:o.t,ok:o.ok,i:i};}));
    h += hlavicka(s)+'<p class="otazka">'+s.otazka+'</p><div class="volby">'+m.map(function(o){return '<button class="v" onclick="volba(\''+id+'\','+o.i+')">'+esc(o.t)+'</button>';}).join('')+'</div>';
  } else if(s.typ==='vice'){
    vice_vyber=[]; s._mix = zamichat(s.moznosti);
    h += hlavicka(s)+'<p class="otazka">'+s.otazka+' <span class="male" id="pocet">(vybráno 0 z '+s.n+')</span></p><div class="volby dva">'+s._mix.map(function(o,i){return '<button class="v" id="m'+i+'" aria-pressed="false" onclick="prepni(\''+id+'\','+i+')">'+esc(o)+'</button>';}).join('')+'</div><button class="dal" id="potvrd" disabled onclick="potvrdVice(\''+id+'\')">Hotovo ✔</button>';
  } else if(s.typ==='poradi'){
    poradi_vyber=[]; s._mix = zamichat(s.polozky);
    h += hlavicka(s)+'<p class="otazka">'+s.otazka+'</p><div class="rada'+(s.ikony?' rada-ik':'')+'" id="rada" aria-label="tvoje pořadí"><span class="male" style="background:none;color:inherit">sem se řadí tvoje kroky…</span></div><p class="male" style="margin:4px 0 0">Klikni na krok dole a přesune se do rámečku. Když se spleteš, klikni na krok v rámečku a vrátí se zpět.</p><div class="volby">'+s._mix.map(function(o,i){return '<button class="v'+(s.ikony?' v-ik':'')+'" id="p'+i+'" onclick="pridej(\''+id+'\','+i+')">'+(s.ikony?obvazIkona(s.polozky.indexOf(o)):'')+'<span>'+esc(o)+'</span></button>';}).join('')+'</div><button class="v" style="margin-top:8px" onclick="jdi(\''+id+'\')">↺ Začít znovu</button> <button class="dal" id="potvrd" disabled onclick="potvrdPoradi(\''+id+'\')">Hotovo ✔</button>';
  } else if(s.typ==='popis'){
    h += hlavicka(s)+'<label class="otazka" for="popis">'+s.otazka+'</label><textarea id="popis" rows="4" maxlength="400" oninput="el(\'potvrd\').disabled=this.value.trim().length<15"></textarea><p class="male">Tady není správná ani špatná odpověď.</p><button class="dal" id="potvrd" disabled onclick="potvrdPopis(\''+id+'\')">Hotovo ✔</button>';
  } else if(s.typ==='text'){
    if(s.po) s.po();
    h += hlavicka(s)+(s.spravne?'<div class="spravne"><b>Jak je to správně:</b> '+s.spravne+'</div>':'')+'<button class="dal" onclick="jdi(\''+s.dal+'\')">'+(s.dal==='MAPA'?'Na mapu 🗺':'Pokračovat ▶')+'</button>';
  } else if(s.typ==='konec'){
    var zpravaK=vyhodnotMisto();
    var max = hrac.odpovezeno||1, b = hrac.body, pct = b/max, z = hrac.zdravi;
    var odz = (pct>=0.9&&z>=75)?['🥇','Zlatý záchranář']:(pct>=0.7&&z>=45)?['🥈','Stříbrný záchranář']:['🥉','Bronzový záchranář'];
    h += '<div class="obr">'+obrazek('souhrn')+'</div><div class="odznak" aria-hidden="true">'+odz[0]+'</div><h1 style="text-align:center">'+odz[1]+'</h1>'+
      '<p style="text-align:center">Napoprvé správně: <b>'+b+' z '+max+'</b> rozhodnutí · zdraví skupiny <b>'+z+' %</b> · prošlá místa: <b>'+bezne()+'</b></p>'+
      '<p>'+(z>=70?'Ondra je v péči záchranářů a celá skupina se vrací v pořádku. Výborná práce!':z>=40?'Ondra je v péči záchranářů. Skupina je unavená a pár lidí má obvaz, ale všichni to zvládli.':'Ondra je v péči záchranářů. Výprava byla náročná – několik dětí potřebovalo ošetřit znovu. Příště to půjde líp.')+'</p>'+
      '<div class="vysledek-kod" id="ulozeni"></div>'+zpravaK+'<h2>Album nálepek: '+hrac.nalepky.length+' z '+Object.keys(NALEPKY).length+'</h2>'+albumHtml()+souhrn();
    if(!hrac.konec){hrac.konec=true;hrac.odznak=odz[1];ulozHotovo();}
  }
  h += '</div>';
  vykresli(h);
  if(s.typ==='konec') ukazKod(vysledek(),'ulozeni',true);
}

/* ---------- mapa ---------- */
var mapa_vyber = null;
function mapaSvg(){
  var r='<svg viewBox="0 0 800 '+MAPA_V+'" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><rect width="800" height="'+MAPA_V+'" fill="#cfe7b8"/>'+
    '<path d="M0 535 Q200 515 420 535 T800 525 V560 H0Z" fill="#9fd3f5" opacity=".7"/>'+
    '<g fill="#3c9149">'+[[30,170],[195,215],[420,170],[625,175],[775,175],[175,345],[455,350],[485,330],[640,350],[780,350]].map(function(p){return '<path d="M'+p[0]+' '+(p[1]-26)+' l16 34 h-32Z"/>';}).join('')+'</g>';
  CESTY.forEach(function(c){var a=MISTA[c[0]],b=MISTA[c[1]];r+='<line x1="'+a.x+'" y1="'+a.y+'" x2="'+b.x+'" y2="'+b.y+'" stroke="#8d6e63" stroke-width="7" stroke-dasharray="14 10" stroke-linecap="round"/>';});
  Object.keys(MISTA).forEach(function(k){
    var m=MISTA[k], hotovo=hrac.mista.indexOf(k)>=0, zam=m.final && bezne()<MIN_MIST, tady=hrac.kde===k;
    var bar = hotovo?'#9e9e9e':zam?'#bdbdbd':(m.final?'#c62828':'#1f5fa8');
    r+='<g><circle cx="'+m.x+'" cy="'+m.y+'" r="'+(mapa_vyber===k?34:28)+'" fill="'+bar+'" stroke="#fff" stroke-width="5"/>'+
      '<text x="'+m.x+'" y="'+(m.y+9)+'" font-size="26" text-anchor="middle" fill="#fff" font-family="Arial" font-weight="bold">'+(hotovo?'✓':zam?'🔒':(m.final?'!':'?'))+'</text>'+
      '<text x="'+m.x+'" y="'+(m.y+52)+'" font-size="21" text-anchor="middle" fill="#1d2a22" font-family="Arial" font-weight="bold" paint-order="stroke" stroke="#cfe7b8" stroke-width="5">'+m.nazev+'</text></g>';
    if(tady) r+= foto(hrac.avatar)?'<g><clipPath id="avc"><circle cx="'+(m.x+44)+'" cy="'+(m.y-40)+'" r="30"/></clipPath><circle cx="'+(m.x+44)+'" cy="'+(m.y-40)+'" r="33" fill="#fff"/><image href="'+foto(hrac.avatar)+'" x="'+(m.x+14)+'" y="'+(m.y-70)+'" width="60" height="60" clip-path="url(#avc)"/></g>':'<g transform="translate('+(m.x+30)+' '+(m.y-40)+') scale(.55)">'+dite(0,0,hrac.barva)+'</g>';
  });
  return r+'</svg>';
}
function albumHtml(){return '<div class="album" aria-label="album nálepek">'+Object.keys(NALEPKY).map(function(k){var m=hrac.nalepky.indexOf(k)>=0;return '<span class="nalepka'+(m?' ma':'')+'" title="'+(m?NALEPKY[k][1]:'zatím nemáš')+'" aria-label="'+(m?'nálepka '+NALEPKY[k][1]:'prázdné místo')+'">'+(m?NALEPKY[k][0]:'?')+'</span>';}).join('')+'</div>';}
function mistoHotovo(){
  window.scrollTo(0,0);
  var k=hrac.vMiste, R=hrac.mistoR[k]||[], ok=hrac.mistoOk[k], chyb=R.filter(function(r){return hrac.prvni[r].ok===false;}).length;
  hrac.vMiste=''; if(ok) hrac.nalepky.push(k);
  var hlava = ok ?
    '<div class="hotovo hotovo-ok"><div class="nalepka-velka" aria-hidden="true">'+NALEPKY[k][0]+'</div><h2>Místo splněno!</h2><p class="velke">Získáváš nálepku <b>'+NALEPKY[k][1]+'</b> 🎉</p><p>Všechno na místě '+esc(MISTA[k].nazev)+' máš napoprvé správně.</p></div>' :
    '<div class="hotovo hotovo-ne"><div class="nalepka-velka seda" aria-hidden="true">'+NALEPKY[k][0]+'</div><h2>Místo dokončeno</h2><p class="velke">Nálepku <b>'+NALEPKY[k][1]+'</b> tentokrát nemáš.</p><p>'+(chyb===1?'Jednou':'Celkem '+chyb+'×')+' jsi napoprvé neodpověděl(a) správně. Na dalších místech máš novou šanci!</p></div>';
  var seznam = R.length ? '<ul class="vysledky-mista">'+R.map(function(r){var o=hrac.prvni[r].ok;return '<li class="'+(o===false?'chyba':'ok')+'"><span aria-hidden="true">'+(o===false?'✗':'✓')+'</span> '+esc(NAZVY_R[r])+(o===false?' – chyba':' – správně')+'</li>';}).join('')+'</ul>' : '';
  var z0=hrac.zdraviMisto[k], z1=hrac.zdravi, dz=z1-z0;
  vykresli('<div class="karta">'+(jeServer?'':'<div class="prouzek">Ukázka pro průvodce – výsledky se neukládají.</div>')+hlava+seznam+
    '<p>Zdraví skupiny: '+z0+' % → <b>'+z1+' %</b> ('+(dz>=0?'+':'')+dz+' %)</p>'+
    '<p class="male">Album: '+hrac.nalepky.length+' / '+Object.keys(NALEPKY).length+' nálepek</p>'+albumHtml()+
    '<button class="dal" onclick="mapa()">Na mapu 🗺</button></div>');
}
function vyhodnotMisto(){
  var k=hrac.vMiste; if(!k) return ''; hrac.vMiste='';
  if(hrac.mistoOk[k]){hrac.nalepky.push(k);return '<div class="novinka" role="status"><b>'+NALEPKY[k][0]+' Nová nálepka: '+NALEPKY[k][1]+'!</b> Všechno na místě '+esc(MISTA[k].nazev)+' jsi měl(a) napoprvé správně.</div>';}
  return '<p class="male" role="status">Nálepku za místo '+esc(MISTA[k].nazev)+' tentokrát nemáš – zkus to na dalších místech.</p>';
}
function mapa(){
  window.scrollTo(0,0); var zprava=vyhodnotMisto();
  var volna = Object.keys(MISTA).filter(function(k){return hrac.mista.indexOf(k)<0 && !(MISTA[k].final && bezne()<MIN_MIST);});
  var h = '<div class="karta">'+(jeServer?'':'<div class="prouzek">Ukázka pro průvodce – výsledky se neukládají.</div>')+
    '<h2>Mapa výpravy</h2><p>Kam vyrazíte dál? Klikni na místo na mapě (na mobilu na něj ťukni) a uvidíš, co tě tam asi čeká.</p>'+
    zprava+zdraviHtml()+(hrac.zdravi<40?'<p class="chyba">Skupina je unavená a pár lidí je ošetřených. Paní Lesná doporučuje zamířit k rozhledně.</p>':'')+
    '<div class="mapa" id="mapa">'+mapaSvg()+Object.keys(MISTA).map(function(k){var m=MISTA[k],hot=hrac.mista.indexOf(k)>=0,zam=m.final&&bezne()<MIN_MIST;
      return '<button class="misto" style="left:'+(m.x/8)+'%;top:'+(m.y/MAPA_V*100)+'%" aria-label="'+m.nazev+(hot?' – hotovo':zam?' – zatím zamčeno':'')+'" onclick="ukaz(\''+k+'\')"></button>';}).join('')+'</div>'+
    '<div class="info" id="info"><p class="male">Prošlá místa: '+bezne()+' / '+POCET_MIST+'. Rozhledna (finále) se otevře po '+MIN_MIST+' místech.</p></div>'+
    '<p class="otazka" style="margin-bottom:0">Album nálepek ('+hrac.nalepky.length+' / '+Object.keys(NALEPKY).length+')</p>'+albumHtml()+
    '</div>';
  vykresli(h);
  if(!volna.length){ukaz('rozhledna');}
}
function ukaz(k){
  mapa_vyber=k;var m=MISTA[k], hot=hrac.mista.indexOf(k)>=0, zam=m.final&&bezne()<MIN_MIST;
  var svgEl=el('mapa'); if(svgEl){var old=svgEl.querySelector('svg');old.outerHTML=mapaSvg();}
  var i='<h3>'+m.nazev+'</h3><p>'+m.napoveda+'</p>'+(m.ukoly?'<p class="male">Úkolů na tomto místě: '+m.ukoly+'</p>':'');
  if(hot) i+='<p class="male">Tady už jste byli.</p>';
  else if(zam){var zb=MIN_MIST-bezne();i+='<p class="male">Zatím zamčeno – projděte ještě '+zb+' '+(zb===1?'místo':zb<5?'místa':'míst')+'.</p>';}
  else i+='<button class="dal" onclick="vyraz(\''+k+'\')">'+(m.final?'Vyrazit na finále ▶':'Vyrazit sem ▶')+'</button>'+(m.final?'<p class="male">Po rozhledně výprava končí.</p>':'');
  i+='<p class="male">Prošlá místa: '+bezne()+' / '+POCET_MIST+'.</p>';
  el('info').innerHTML=i;
}
function vyraz(k){
  var odkud=MISTA[hrac.kde]?MISTA[hrac.kde].nazev:'Chatka';
  hrac.kde=k;hrac.mista.push(k);mapa_vyber=null;hrac.vMiste=k;hrac.mistoOk[k]=true;hrac.zdraviMisto[k]=hrac.zdravi;
  var klid = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  vykresli('<div class="karta cesta"><p class="male">'+esc(odkud)+' → '+esc(MISTA[k].nazev)+'</p><h2>Jdete na místo: '+esc(MISTA[k].nazev)+'…</h2>'+(MISTA[k].cesta?'<p class="cesta-text">'+MISTA[k].cesta+'</p>':'')+
    '<div class="stezka" aria-hidden="true"><svg viewBox="0 0 800 140"><path d="M0 110 Q200 70 400 105 T800 95 V140 H0Z" fill="#7cbf6b"/><path d="M20 112 Q200 80 400 108 T780 100" stroke="#8d6e63" stroke-width="8" stroke-dasharray="16 12" fill="none"/>'+strom(140,70,.6)+strom(560,60,.7)+'<g class="chodec"><g transform="translate(0 42) scale(.68)">'+dite(0,0,hrac.barva)+'</g></g></svg></div><button class="dal" id="cesta_dal">Pokračovat ▶</button></div>');
  var hotovo=false, dal=function(){if(hotovo)return;hotovo=true;jdi(MISTA[k].start);};
  el('cesta_dal').onclick=dal; setTimeout(dal, klid?4000:3500);
}

function zacni(){
  hrac.sezeni = 'S'+Date.now().toString(36)+Math.random().toString(36).slice(2,7);
  hrac.start = new Date().toISOString();
  jdi('batoh');
}
function volba(id,i){
  var s=SCENY[id], o=s.moznosti[i];
  zapis(s.R, o.t, !!o.ok);
  if(o.ok) hodnoceni(id); else jdi(s.spatne);
}
function prepni(id,i){
  var s=SCENY[id], t=s._mix[i], k=vice_vyber.indexOf(t), b=el('m'+i);
  if(k>=0){vice_vyber.splice(k,1);b.classList.remove('zvol');b.setAttribute('aria-pressed','false');}
  else if(vice_vyber.length<s.n){vice_vyber.push(t);b.classList.add('zvol');b.setAttribute('aria-pressed','true');}
  el('pocet').textContent='(vybráno '+vice_vyber.length+' z '+s.n+')';
  el('potvrd').disabled = vice_vyber.length!==s.n;
}
function potvrdVice(id){
  var s=SCENY[id], ok=!!s.vyhodnot(vice_vyber);
  zapis(s.R, vice_vyber.join(' | '), ok);
  if(ok) hodnoceni(id); else jdi(s.spatne);
}
function pridej(id,i){
  var s=SCENY[id], t=s._mix[i]; if(poradi_vyber.indexOf(t)>=0) return;
  poradi_vyber.push(t); prekresliRadu(id);
}
function odeber(id,n){ poradi_vyber.splice(n,1); prekresliRadu(id); }
function prekresliRadu(id){
  var s=SCENY[id];
  s._mix.forEach(function(o,i){var b=el('p'+i),pouz=poradi_vyber.indexOf(o)>=0;b.classList.toggle('pouzite',pouz);b.disabled=pouz;});
  el('rada').innerHTML = poradi_vyber.length ? poradi_vyber.map(function(x,n){return '<button class="krok" onclick="odeber(\''+id+'\','+n+')" aria-label="Vrátit krok '+(n+1)+' zpět: '+esc(x)+'">'+(n+1)+'. '+esc(x)+' <span aria-hidden="true">✕</span></button>';}).join('') : '<span class="male" style="background:none;color:inherit">sem se řadí tvoje kroky…</span>';
  el('potvrd').disabled = poradi_vyber.length!==s.polozky.length;
}
function potvrdPoradi(id){
  var s=SCENY[id], ok = poradi_vyber.join('|')===s.spravne_poradi.join('|') || !!(s.spravne_alt && poradi_vyber.join('|')===s.spravne_alt.join('|'));
  zapis(s.R, poradi_vyber.join(' → '), ok);
  if(ok) hodnoceni(id); else jdi(s.spatne);
}
function potvrdPopis(id){
  var s=SCENY[id], t=el('popis').value.trim().slice(0,400);
  zapis(s.R, t, null);
  hodnoceni(id);
}
var chat={},chyby={};
function chatKrok(){
  var s=SCENY[chat.id],c=el('chat'),k=s.kroky[chat.krok];
  if(!c) return;
  if(!k){ var ok=!chat.chyba; zapis(s.R,chat.prvni.join(' | '),ok); setTimeout(function(){if(ok)hodnoceni(chat.id);else jdi(s.spatne);},900); el('chat_volby').innerHTML=''; return; }
  c.insertAdjacentHTML('beforeend','<div class="bub op"><b>📞 Operátor:</b> '+esc(k.o)+'</div>');
  chatVolby(k);
}
function chatVolby(k){
  var mix=zamichat(k.m.map(function(x,i){return i;}));
  el('chat_volby').innerHTML=mix.map(function(i){return '<button class="v" onclick="chatOdpoved('+i+')">'+esc(k.m[i].t)+'</button>';}).join('');
}
function chatOdpoved(i){
  var s=SCENY[chat.id],k=s.kroky[chat.krok],o=k.m[i],c=el('chat');
  if(chat.prvni.length===chat.krok) chat.prvni.push(o.t);
  c.insertAdjacentHTML('beforeend','<div class="bub ja"><b>Ty:</b> '+esc(o.t)+'</div>');
  if(o.ok){chat.krok++;el('chat_volby').innerHTML='';setTimeout(chatKrok,600);}
  else{chat.chyba=true;c.insertAdjacentHTML('beforeend','<div class="bub op"><b>📞 Operátor:</b> '+esc(o.r)+'</div>');chatVolby(k);}
}
function dychSvg(){
  return '<svg viewBox="0 0 800 300" xmlns="http://www.w3.org/2000/svg"><rect width="800" height="300" fill="#cfe7b8"/><rect y="238" width="800" height="62" fill="#a5d48a"/>'+
    '<ellipse cx="450" cy="242" rx="330" ry="10" fill="#8fbf74"/>'+
    '<rect x="480" y="206" width="220" height="32" rx="14" fill="#3b6ea8"/><rect x="480" y="190" width="215" height="22" rx="11" fill="#33557f"/>'+
    '<path d="M700 186 q22 -4 26 18 q2 20 -24 22 z" fill="#fff" stroke="#bbb" stroke-width="2"/><path d="M702 208 q22 -4 26 16 q2 16 -24 16 z" fill="#fff" stroke="#bbb" stroke-width="2"/>'+
    '<g id="hrudnik"><path d="M232 238 L232 200 Q240 168 300 164 L430 170 Q480 176 488 205 L488 238 Z" fill="#ef6c00"/>'+
    '<path d="M300 166 L300 238" stroke="#c45500" stroke-width="4"/><path d="M250 214 L470 216" stroke="#d65f00" stroke-width="16" stroke-linecap="round"/></g>'+
    '<circle cx="474" cy="217" r="10" fill="#f6c3a0"/>'+
    '<rect x="205" y="200" width="36" height="22" rx="8" fill="#f6c3a0"/>'+
    '<circle cx="178" cy="200" r="40" fill="#f6c3a0"/>'+
    '<path d="M140 210 Q132 172 160 160 Q178 154 186 162 Q160 168 152 192 Q150 214 162 234 Q146 232 140 210Z" fill="#7a4a2a"/>'+
    '<path d="M176 168 q4 -10 10 -1" fill="#f6c3a0" stroke="#d99a7a" stroke-width="2"/>'+
    '<path d="M160 178 q7 -4 14 0" stroke="#333" stroke-width="3" fill="none"/>'+
    '<ellipse id="pusa" cx="200" cy="176" rx="6" ry="1.5" fill="#7a2e2e"/>'+
    '<text x="400" y="40" text-anchor="middle" font-family="Arial" font-size="20" fill="#4a5a50">Ondra leží na zádech</text></svg>';
}
function dychStart(id){
  var t0=performance.now(),T=10000,gasp=false,h=el('hrudnik'),p=el('pusa');
  function f(){var e=performance.now()-t0; if(!el('dych_cas'))return; el('dych_cas').style.width=Math.min(100,e/T*100)+'%';
    var a=(e-6200)/900, y=0; if(a>0&&a<1){y=Math.sin(a*Math.PI)*14; if(!gasp){gasp=true;}}
    if(h)h.setAttribute('transform','translate(0 238) scale(1 '+(1+y/70)+') translate(0 -238)'); if(p)p.setAttribute('ry',a>0&&a<1?2+y*0.7:2);
    if(e<T) requestAnimationFrame(f); else dychKonec(id);}
  requestAnimationFrame(f);
}
function dychZnovu(id){el('dych_volby').innerHTML='';el('dych_stav').textContent='👀 Sleduj Ondrův hrudník a pusu… 10 sekund';dychStart(id);}
function dychKonec(id){
  var s=SCENY[id]; el('dych_stav').textContent='10 sekund uběhlo. Co jsi viděl(a)?';
  var m=zamichat(s.moznosti.map(function(o,i){return i;}));
  el('dych_volby').innerHTML='<div class="volby">'+m.map(function(i){return '<button class="v" onclick="volba(\''+id+'\','+i+')">'+esc(s.moznosti[i].t)+'</button>';}).join('')+'</div><button class="v" style="margin-top:8px" onclick="dychZnovu(\''+id+'\')">↺ Podívat se na dýchání znovu (10 s)</button>';
}
function hledejChybu(e){
  var s=SCENY[chyby.id],b=el('hledej').getBoundingClientRect(),x=(e.clientX-b.left)/b.width*100,y=(e.clientY-b.top)/b.height*100,hit=-1;
  s.cile.forEach(function(c,i){var d=Math.sqrt(Math.pow(x-c.x,2)+Math.pow((y-c.y)*b.height/b.width,2));if(d<=c.r&&chyby.nalez.indexOf(i)<0&&hit<0)hit=i;});
  if(hit<0){chyby.vedle++;el('chyby_info').innerHTML='<p class="male">Tady chyba není. (vedle: '+chyby.vedle+')</p>';return;}
  chyby.nalez.push(hit); var c=s.cile[hit];
  el('hledej').insertAdjacentHTML('beforeend','<span class="znacka" style="left:'+c.x+'%;top:'+c.y+'%"></span>');
  el('chyby_pocet').textContent='(nalezeno '+chyby.nalez.length+' ze 3)';
  el('chyby_info').innerHTML='<div class="spravne">'+c.t+'</div>';
  if(chyby.nalez.length===s.cile.length){el('hledej').onclick=null;var ok=chyby.vedle<=2;
    zapis(s.R,'nalezeno 3 ze 3, kliknutí vedle: '+chyby.vedle,ok);
    el('chyby_info').insertAdjacentHTML('beforeend','<button class="dal" onclick="'+(ok?'hodnoceni(\''+chyby.id+'\')':'jdi(\''+s.spatne+'\')')+'">Pokračovat ▶</button>');}
}
function obvazIkona(n){
  var noha='<path d="M10 8 L22 8 L24 34 Q26 42 40 44 L54 46 Q58 50 54 54 L14 54 Q8 54 8 46 Z" fill="#f6c3a0" stroke="#8a5a3a" stroke-width="2"/>';
  var b='#5d8fd6',pruhy=[
    '<path d="M24 20 A14 14 0 0 1 38 34" stroke="#2e7d32" stroke-width="3" fill="none"/><path d="M34 33 l5 2 l-1 -5" stroke="#2e7d32" stroke-width="3" fill="none"/>',
    '<rect x="40" y="44" width="8" height="11" fill="'+b+'"/>',
    '<rect x="40" y="44" width="8" height="11" fill="'+b+'"/><path d="M42 44 L22 30 M24 44 L44 30" stroke="'+b+'" stroke-width="5"/>',
    '<rect x="40" y="44" width="8" height="11" fill="'+b+'"/><path d="M42 44 L22 30 M24 44 L44 30 M40 34 L20 20 M22 34 L40 22" stroke="'+b+'" stroke-width="5"/>',
    '<rect x="40" y="44" width="8" height="11" fill="'+b+'"/><path d="M42 44 L22 30 M24 44 L44 30 M40 34 L20 20 M22 34 L40 22" stroke="'+b+'" stroke-width="5"/><rect x="9" y="12" width="14" height="7" fill="'+b+'"/><circle cx="16" cy="15" r="2" fill="#fff"/>',
    '<rect x="40" y="44" width="8" height="11" fill="'+b+'"/><path d="M42 44 L22 30 M24 44 L44 30 M40 34 L20 20 M22 34 L40 22" stroke="'+b+'" stroke-width="5"/><rect x="9" y="12" width="14" height="7" fill="'+b+'"/><circle cx="56" cy="50" r="7" fill="none" stroke="#c62828" stroke-width="3"/>'];
  return '<svg class="ik" viewBox="0 0 64 64" aria-hidden="true">'+noha+pruhy[n]+'</svg>';
}
var tel_cislo='';
function tel(c){if(c==='x')tel_cislo=tel_cislo.slice(0,-1);else if(tel_cislo.length<9)tel_cislo+=c;el('displej').innerHTML=tel_cislo?esc(tel_cislo):'&nbsp;';}
function volej(id){var s=SCENY[id];if(!tel_cislo){el('displej').textContent='?';return;}var ok=s.cisla.indexOf(tel_cislo)>=0;zapis(s.R,tel_cislo,ok);if(ok)hodnoceni(id);else jdi(s.spatne);}
function hledej(e,id){
  var s=SCENY[id],b=el('hledej').getBoundingClientRect(),x=(e.clientX-b.left)/b.width*100,y=(e.clientY-b.top)/b.height*100;
  var d=Math.sqrt(Math.pow(x-s.cil[0],2)+Math.pow((y-s.cil[1])*b.height/b.width,2));
  if(d<=s.r){el('hledej').insertAdjacentHTML('beforeend','<span class="znacka" style="left:'+s.cil[0]+'%;top:'+s.cil[1]+'%"></span>');el('hledej').onclick=null;
    el('hledej_info').outerHTML='<p class="hodnoceni dobre" role="status"><b>Našel jsi ho!</b> Klíště je malé a tmavé – po pobytu v trávě se vždycky pořádně prohlédni.</p><button class="dal" onclick="jdi(\''+s.dal+'\')">Co s ním? ▶</button>';}
  else el('hledej_info').textContent='Tady není. Hledej dál – klíště je malé a tmavé.';
}
var ryt={casy:[],hotovo:false};
function rytmusStart(){var sb=el('ryt_start');if(sb)sb.remove();el('tlac').disabled=false;ryt.spusteno=true;el('ryt_stav').textContent='Operátor počítá: raz, dva, tři, čtyři…';var i=0;var t=setInterval(function(){if(!el('pz0')){clearInterval(t);return;}[0,1,2,3].forEach(function(j){var p=el('pz'+j);if(p)p.classList.toggle('on',j===i);});i++;if(i>4){clearInterval(t);[0,1,2,3].forEach(function(j){var p=el('pz'+j);if(p)p.classList.remove('on');});var st=el('ryt_stav');if(st&&!ryt.casy.length)st.textContent='Teď ty! Ťukej dál ve stejném rytmu.';}},545);}
function tukni(e){
  if(e)e.preventDefault(); if(ryt.hotovo||!el('tlac')||!ryt.spusteno)return;
  var b=el('tlac');b.classList.add('stisk');setTimeout(function(){b.classList.remove('stisk');},80);
  ryt.casy.push(performance.now()); var n=ryt.casy.length; el('ryt_pocet').textContent='Stlačení: '+n+' / 30';
  if(n>=3){var a=ryt.casy.slice(-4),iv=(a[a.length-1]-a[0])/(a.length-1),bpm=Math.round(60000/iv);
    el('ruc').style.left=Math.max(0,Math.min(100,(bpm-60)/120*100))+'%';
    el('ryt_stav').textContent=bpm<95?'Rychleji! (asi '+bpm+' za minutu)':bpm>125?'Pomaleji! (asi '+bpm+' za minutu)':'Přesně tak! (asi '+bpm+' za minutu)';}
  if(n>=30){ryt.hotovo=true;var iv2=[];for(var i=3;i<n;i++)iv2.push(60000/(ryt.casy[i]-ryt.casy[i-1]));
    var vpas=iv2.filter(function(v){return v>=95&&v<=125;}).length/iv2.length,prum=Math.round(60000/((ryt.casy[n-1]-ryt.casy[2])/(n-3)));
    var ok=vpas>=0.6&&prum>=100&&prum<=120, s=SCENY[ryt.id];
    zapis(s.R,'průměr '+prum+' za minutu, ve správném tempu '+Math.round(vpas*100)+' % stlačení',ok);
    setTimeout(function(){if(ok)hodnoceni(ryt.id);else jdi(s.spatne);},500);}
}
document.addEventListener('keydown',function(e){if((e.code==='Space'||e.key===' ')&&el('tlac')&&!ryt.hotovo){tukni(e);}});
window.addEventListener('beforeunload',function(e){if(hrac.sezeni && !hrac.konec){e.preventDefault();e.returnValue='';}});
if(el('hra')) jdi('uvod');
