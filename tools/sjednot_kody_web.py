import json,glob,re,sys
REPO='/tmp/repo/projekty'
web=json.load(open('/home/claude/cile/web_balicky.json'))
kam=json.load(open(f'{REPO}/data/kameny.json'))
# staré kódy 1. pololetí -> kódy na cile.scio.cz (vydání 2026-11-23-2); mapuje se naráz, ne řetězově
MAP={'4.1.1.6':['4.1.1.5'],'4.1.1.7':['4.1.1.6'],'4.1.1.8':['4.1.1.7'],'4.1.1.1':['4.1.1.8'],'4.1.1.5':['3.1.4.3'],
     '5.1.1.10':['5.1.1.8'],'5.1.1.9':['5.1.1.7'],'5.1.1.8':['5.1.1.6'],'5.1.1.6':['5.1.1.5'],'5.1.1.7':['5.1.1.5'],
     '5.1.1.5':['5.1.1.5','5.1.1.6'],'5.2.3.4':['5.2.3.1'],'8.2.5.2':['8.2.5.1'],'8.2.5.3':['8.2.5.2']}
# SC2: balíčky z dokumentu k připomínkám -> stavební kámen na webu (přiřazení podle obsahu, přibližné)
SC2K={'2.1.1':'2.1.1','2.1.2':'2.1.1','2.2.1':'2.2.1','2.2.3.1':'2.2.2','2.2.2':'2.1.3','2.2.3':'2.1.3',
      '2.3.1':'2.3.1','2.3.2':'2.3.2','2.3.3':'2.1.2','2.3.4':'2.3.3'}
def sc2kamen(c):
    if c in SC2K: return SC2K[c]
    return SC2K.get('.'.join(c.split('.')[:3]))
def joinl(l): return '<br>'.join('• '+x for x in l)
nk={}
for c,v in web.items():
    nk[c]={'n':v['n'],'u1':v['u1'],'u2':v['u2'],'u3':v['u3'],'p':joinl(v['p']),'z':joinl(v['z']),'s':joinl(v['s']),'d':joinl(v['d']),'web':'/balicek/'+c,'akt':v['akt']}
for c,v in kam.items():
    if c.startswith('2.'):
        v=dict(v); k=sc2kamen(c)
        if k: v['web']='/kamen/'+k; v['webkamen']=k
        nk[c]=v
dropped=[c for c in kam if c not in nk]
print('old',len(kam),'new',len(nk),'dropped old codes:',dropped)
chg=[]
def fix(lst,tid):
    out=[]
    for x in lst:
        m=re.match(r'\s*([\d.]+?)\.?\s+(.*)',x); c=m.group(1)
        if c.startswith('2.'): new=[c]; name={c:re.sub(r'\[[a-z]\]','',m.group(2)).strip()}
        else:
            new=MAP.get(c,[c]); name={}
        for n in new:
            if n.startswith('2.'): s=f"{n} {name.get(n, nk.get(n,{}).get('n',''))}"
            else:
                assert n in web,(tid,x,n); s=f"{n} {web[n]['n']}"
            if s!=x: chg.append((tid,x,s))
            if s not in out: out.append(s)
    return out
for f in sorted(glob.glob(f'{REPO}/data/temata_sc*.json')):
    d=json.load(open(f))
    for t in d:
        v=fix(t['vedouci'],t['id']); s=[x for x in fix(t['vedlejsi'],t['id']) if x not in v]
        t['vedouci'],t['vedlejsi']=v,s
    json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
kl=json.load(open(f'{REPO}/data/klice.json'))
for k in kl['klice']:
    if k['kod'] in MAP: k['kod_puvodni']=k['kod']; k['kod']=MAP[k['kod']][0]
json.dump(kl,open(f'{REPO}/data/klice.json','w'),ensure_ascii=False,indent=1)
json.dump(nk,open(f'{REPO}/data/kameny.json','w'),ensure_ascii=False,indent=1)
json.dump(chg,open('/home/claude/cile/zmeny_kodu.json','w'),ensure_ascii=False,indent=1)
print('changed strings',len(chg))
for a in chg:
    if not re.match(r'(\S+) ',a[1]).group(1)==re.match(r'(\S+) ',a[2]).group(1) or True: pass
