import re,sys,os,glob
root=sys.argv[1]
PRE=['notosanshebrew-latin','cousine-hebrew-400','ibmplexmono-latin-400']
for f in sorted(glob.glob(os.path.join(root,'**/*.html'),recursive=True)):
    t=open(f,encoding='utf-8').read();o=t
    base='<link rel="preload" href="/fonts/notosanshebrew-hebrew.woff2" as="font" type="font/woff2" crossorigin>'
    if base in t:
        add=''.join('\n<link rel="preload" href="/fonts/%s.woff2" as="font" type="font/woff2" crossorigin>'%n for n in PRE if ('/fonts/%s.woff2'%n) in t and ('href="/fonts/%s.woff2" as="font"'%n) not in t)
        t=t.replace(base,base+add,1)
    if t!=o:open(f,'w',encoding='utf-8').write(t);print('preload',os.path.relpath(f,root))
# thank-you contrast
f=os.path.join(root,'thank-you.html');t=open(f,encoding='utf-8').read()
if '.rw .n{opacity:.55}' in t:t=t.replace('.rw .n{opacity:.55}','.rw .n{opacity:.72}');open(f,'w',encoding='utf-8').write(t);print('thank-you contrast')
# results: contrast, alt, labels, lightbox
f=os.path.join(root,'results.html');t=open(f,encoding='utf-8').read()
if 'id="lb"' not in t:
    a='.bk .an{font-weight:900;font-size:clamp(70px,13vw,210px);line-height:.78;letter-spacing:-.03em;color:var(--blue)}'
    assert t.count(a)==1;t=t.replace(a,a.replace('color:var(--blue)','color:#4548FF'))
    n=0
    def fig(m):
        global n
        cap=re.sub(r'<[^>]+>','',m.group(2)).strip();cap=cap.replace('"','&quot;');n+=1
        body=m.group(3).replace('<a href=','<a class="zm" aria-label="הגדלת הצילום: %s" href='%cap,1).replace(' alt=""',' alt="צילום מסך: %s"'%cap,1)
        return m.group(1)+m.group(2)+body
    t=re.sub(r'(<figure class="win[^"]*"><div class="bar">)(<span>.*?</span>)(.*?</figure>)',fig,t,flags=re.S);print('figures',n,'zoom links',t.count('class="zm"'))
    css='''
/* 28.11: הגדלת צילום בתוך הדף, סביב הנקודה שנלחצה */
.bk .win a.zm{cursor:zoom-in;position:relative}
.lb{position:fixed;inset:0;z-index:300;display:none;direction:ltr;background:rgba(14,14,14,.95);overflow:auto;-webkit-overflow-scrolling:touch;overscroll-behavior:contain;cursor:zoom-out}
.lb.on{display:block}
.lb img{display:block;max-width:none;height:auto;margin:0 auto;animation:lbin .2s ease-out}
@keyframes lbin{from{opacity:0;transform:scale(.9)}to{opacity:1;transform:none}}
.lb-x{position:fixed;top:calc(12px + env(safe-area-inset-top,0px));left:12px;z-index:301;width:48px;height:48px;border:2px solid #F2EEE6;border-radius:50%;background:#0E0E0E;color:#F2EEE6;font:700 22px/1 system-ui,sans-serif;cursor:pointer;display:none}
.lb.on + .lb-x{display:block}
.lb-x:focus-visible{outline:3px solid #F2EEE6;outline-offset:3px}
@media (prefers-reduced-motion:reduce){.lb img{animation:none}}
'''
    i=t.rindex('</style>');t=t[:i]+css+t[i:]
    js='''
<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="צילום מוגדל" tabindex="-1"><img alt=""></div><button class="lb-x" id="lbx" type="button" aria-label="סגירת הצילום המוגדל">×</button>
<script>
/* 28.11: לחיצה על צילום פותחת אותו מוגדל בתוך הדף, ממורכז על הנקודה שנלחצה. בלי JS הקישור עדיין פותח את הקובץ */
(function(){
  var lb=document.getElementById('lb'),im=lb.querySelector('img'),x=document.getElementById('lbx'),from=null;
  function close(){if(!lb.classList.contains('on'))return;lb.classList.remove('on');document.documentElement.style.overflow='';if(from)from.focus({preventScroll:true});from=null}
  function open(a,e){
    var th=a.querySelector('img'),r=th.getBoundingClientRect(),key=!e||(e.clientX===0&&e.clientY===0);
    var rx=key?0.5:Math.min(1,Math.max(0,(e.clientX-r.left)/r.width)),ry=key?0:Math.min(1,Math.max(0,(e.clientY-r.top)/r.height));
    var nw=+th.getAttribute('width')||th.naturalWidth,nh=+th.getAttribute('height')||th.naturalHeight,vw=document.documentElement.clientWidth,vh=innerHeight;
    var w=Math.min(nw,Math.max(vw*2.2,900)),h=w*nh/nw;
    im.src=a.getAttribute('href');im.alt=th.alt;im.style.width=w+'px';im.style.marginTop=h<vh?((vh-h)/2)+'px':'0';
    from=a;lb.classList.add('on');document.documentElement.style.overflow='hidden';
    lb.scrollLeft=Math.max(0,rx*w-vw/2);lb.scrollTop=Math.max(0,ry*h-vh/2);x.focus({preventScroll:true});
  }
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a.zm');if(!a||e.metaKey||e.ctrlKey||e.shiftKey)return;e.preventDefault();open(a,e)});
  lb.addEventListener('click',close);x.addEventListener('click',close);
  document.addEventListener('keydown',function(e){if(!lb.classList.contains('on'))return;if(e.key==='Escape')close();else if(e.key==='Tab'){e.preventDefault();x.focus()}});
})();
</script>
'''
    i=t.rindex('</body>');t=t[:i]+js+t[i:]
    open(f,'w',encoding='utf-8').write(t);print('results ok')
