import os,re,sys,itertools,json
d=sys.argv[1]; P={}
for f in os.listdir(d):
    h=f[:-4]
    for chunk in open(os.path.join(d,f)).read().split('#### ')[1:]:
        name,_,body=chunk.partition('\n')
        w=re.findall(r'[a-z]{3,}',body.lower())
        sh=set(zip(w,w[1:],w[2:]))
        if len(sh)>40: P[os.path.basename(name)[:-4]]=sh
names=json.load(open(sys.argv[2])); nm={}
for r in names: nm.setdefault(r['sha'],r['file'])
for a,b in itertools.combinations(sorted(P),2):
    if a[:16]==b[:16]: continue
    j=len(P[a]&P[b])/len(P[a]|P[b])
    if j>0.35: print(f"{j:.2f}  {nm[a[:16]]} p{int(a[17:])}  ==  {nm[b[:16]]} p{int(b[17:])}")
