import sys,os,glob,json,shutil,re
out=sys.argv[1];root=os.path.join(out,'static')
n=0
for f in glob.glob(os.path.join(root,'**/*.html'),recursive=True):
    t=open(f,encoding='utf-8').read();o=t
    t=t.replace('<a href="/results.html">ספר העבודות</a>','')
    t=t.replace('  <p class="wmore"><a class="svl" href="/results.html">המספרים בספר העבודות</a></p>\n','')
    if t!=o:open(f,'w',encoding='utf-8').write(t);n+=1
print('pages cleaned',n)
for name in ['sitemap.xml','llms.txt']:
    f=os.path.join(root,name);L=open(f,encoding='utf-8').read().split('\n');K=[l for l in L if 'results.html' not in l];print(name,len(L)-len(K),'lines removed');open(f,'w',encoding='utf-8').write('\n'.join(K))
for p in ['results.html']:
    q=os.path.join(root,p)
    if os.path.exists(q):os.remove(q)
shutil.rmtree(os.path.join(root,'img','book'),ignore_errors=True)
cf=os.path.join(out,'config.json');c=json.load(open(cf));R=c['routes']
R=[r for r in R if r.get('src')!='^/results$']
if not any(r.get('src')=='^/results(?:\\.html)?$' for r in R):
    i=next(k for k,r in enumerate(R) if r.get('src')=='^/work$')
    R.insert(i,{"src":"^/results(?:\\.html)?$","headers":{"Location":"/#work"},"status":301})
c['routes']=R;json.dump(c,open(cf,'w'),ensure_ascii=False,indent=2)
left=[f for f in glob.glob(os.path.join(root,'**/*'),recursive=True) if os.path.isfile(f) and re.search(r'\.(html|txt|xml|js)$',f) and ('results.html' in open(f,encoding='utf-8',errors='ignore').read() or 'img/book' in open(f,encoding='utf-8',errors='ignore').read())]
print('remaining references:',left)
