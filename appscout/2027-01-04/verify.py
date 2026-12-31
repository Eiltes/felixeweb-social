import json,sys
d=json.load(open(sys.argv[1]))['data']['leads']
mine={l['email'].lower():l for l in json.load(open('leads_final.json'))}
got=[x for x in d if x.get('batch_date')=='2027-01-04']
print('arrived',len(got))
for x in got:
    m=mine.get(x.get('email','').lower())
    if not m: print('UNKNOWN',x.get('email')); continue
    for k in ('subject','body','business'):
        if k in x and x[k]!=m[k]: print('MISMATCH',k,x['email'],repr(x[k])[:120])
    for k in ('preview_file','full_file','preview_url','full_url','images'):
        pass
print('missing',[e for e in mine if e not in {x.get('email','').lower() for x in got}][:100])
