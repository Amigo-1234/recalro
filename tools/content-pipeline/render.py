import sys, os, json, fitz
root, out = sys.argv[1], sys.argv[2]
rows=json.load(open(sys.argv[3])); seen=set(); jobs=[]
for r in rows:
    if not r['file'].lower().endswith('.pdf') or r['sha'] in seen: continue
    seen.add(r['sha'])
    if r.get('text_pages',0) and r['text_pages']>=r['pages']-1: continue
    d=fitz.open(os.path.join(root,r['file']))
    if d.needs_pass and not d.authenticate(''): print('LOCKED',r['file']); continue
    n=d.page_count; pages=range(n) if n<=30 else range(4)
    for i in pages:
        pg=d[i]; z=min(2.5, 2600/max(pg.rect.width,pg.rect.height))
        fn=os.path.join(out,f"{r['sha']}_{i+1:03d}.png")
        if not os.path.exists(fn): pg.get_pixmap(matrix=fitz.Matrix(z,z)).save(fn)
        jobs.append(fn)
print(len(jobs),'pages rendered')
