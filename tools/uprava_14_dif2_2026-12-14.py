# 14: bez upozornění na dotaz o menstruaci (rozhodnutí Matěje)
import json
f='data/temata_sc2.json'
import glob
for f in glob.glob('data/temata_sc[2367].json'):
    d=json.load(open(f)); ch=False
    for t in d:
        if t['id']==114:
            old="; nikdy se neptat, kdo už menstruuje."
            assert old in t['dif2']; t['dif2']=t['dif2'].replace(old,"."); ch=True
    if ch: json.dump(d,open(f,'w'),ensure_ascii=False,indent=1); print('ok',f)
