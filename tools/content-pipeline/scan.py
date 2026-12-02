import sys, os, hashlib, json, fitz, docx
root=sys.argv[1]; out=sys.argv[2]
rows=[]
for f in sorted(os.listdir(root)):
    p=os.path.join(root,f)
    if not os.path.isfile(p) or f.startswith('.'): continue
    h=hashlib.sha256(open(p,'rb').read()).hexdigest()[:16]
    r={'file':f,'size_kb':os.path.getsize(p)//1024,'sha':h}
    ext=f.lower().rsplit('.',1)[-1]
    try:
        if ext=='pdf':
            d=fitz.open(p); r['pages']=d.page_count
            txt=[pg.get_text() for pg in d]
            r['chars']=sum(len(t.strip()) for t in txt)
            r['text_pages']=sum(1 for t in txt if len(t.strip())>80)
            r['images']=sum(len(pg.get_images()) for pg in d)
            open(os.path.join(out,h+'.txt'),'w').write('\n\n=====PAGE=====\n'.join(txt))
        elif ext=='docx':
            d=docx.Document(p); t='\n'.join(x.text for x in d.paragraphs)
            r['chars']=len(t); r['pages']=None
            open(os.path.join(out,h+'.txt'),'w').write(t)
        else: r['note']='non-document'
    except Exception as e: r['error']=str(e)
    rows.append(r)
json.dump(rows,open(os.path.join(out,'scan.json'),'w'),indent=1)
