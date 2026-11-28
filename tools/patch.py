import re,sys,os
from PIL import Image
root=sys.argv[1]; src=sys.argv[2]
t=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(a[:60],t.count(a))
    t=t.replace(a,b)

# 1) tap highlight + scroll cues CSS
css='''
/* 28.11: בלי ריבוע אפור בנגיעה במובייל. הפוקוס במקלדת נשאר (:focus-visible) */
html{-webkit-tap-highlight-color:transparent}
/* 28.11: רמזי גלילה במקטע הנקודה ובמקטע הכרטיסים */
.bcue,.mcue{display:flex;align-items:center;gap:10px;font-size:12px;letter-spacing:.04em;pointer-events:none}
.bcue{grid-area:1/1;align-self:end;flex-direction:column;margin-bottom:clamp(40px,7vh,72px);color:var(--ink)}
.bcue i,.mcue i{flex:none;width:12px;height:12px;border-right:2px solid;border-bottom:2px solid;transform:rotate(45deg);animation:cue 1.4s ease-in-out infinite}
@keyframes cue{0%,100%{translate:0 -3px}50%{translate:0 5px}}
.mcue{display:none;justify-content:center;padding:0 var(--gut);margin-top:12px;color:var(--cream)}
.method.pinned .mcue{display:flex}
.run picture{display:contents}
@media (max-width:899px){.bcue{margin-bottom:calc(108px + env(safe-area-inset-bottom,0px))}
  /* בטלפון אין מקום לשורה נוספת מתחת לכרטיסים: הרמז הקיים בפסקה מודגש ומקבל חץ */
  .method.pinned .mcue{display:none}
  .method.pinned .hint{font-weight:800;white-space:nowrap}
  .method.pinned .hint::after{content:"";display:inline-block;width:9px;height:9px;margin-inline-start:9px;border-right:2px solid;border-bottom:2px solid;transform:rotate(45deg);vertical-align:.2em;animation:cue 1.4s ease-in-out infinite}
}
@supports (animation-timeline:view()){
  .bridge.sd .bcue{animation:bcf linear both;animation-timeline:--bt;animation-range:contain 0% contain 100%}
  .method.sd .mcue{animation:mcf linear both;animation-timeline:--mt;animation-range:contain 0% contain 100%}
}
@keyframes bcf{0%,28%{opacity:1}42%,100%{opacity:0}}
@keyframes mcf{0%,70%{opacity:1}90%,100%{opacity:0}}
@media (prefers-reduced-motion:reduce){.bcue,.mcue{display:none!important}}
'''
i=t.index('</style>'); t=t[:i]+css+t[i:]
rep('@keyframes blb{0%{opacity:1;transform:translateY(96px)}12.5%,100%{opacity:0;transform:translateY(96px)}}',
    '@keyframes blb{0%,14%{opacity:1;transform:translateY(96px)}24%,100%{opacity:0;transform:translateY(96px)}}')

# 2) markup
rep('<p class="lbl mono" id="lbl">זאת הנקודה. להמשיך לגלול</p>',
    '<p class="lbl mono" id="lbl">זאת הנקודה. להמשיך לגלול</p>\n  <p class="bcue mono" id="bcue" aria-hidden="true"><span>ממשיכים לגלול</span><i></i></p>')
rep('<div class="rail mono"><span>05</span><div class="rb"><b id="bar"></b></div><span>00</span></div>',
    '<div class="rail mono"><span>05</span><div class="rb"><b id="bar"></b></div><span>00</span></div>\n    <p class="mcue mono" id="mcue" aria-hidden="true"><span>גוללים למטה, הכרטיסים מתקדמים</span><i></i></p>')

# 3) JS fallback path (browsers without scroll-driven animations)
rep("lbl.style.opacity=Math.max(0,1-p*8);",
    "lbl.style.opacity=Math.max(0,Math.min(1,1-(p-0.14)*10));var bc=document.getElementById('bcue');if(bc)bc.style.opacity=Math.max(0,Math.min(1,(0.42-p)/0.14));")
rep("track.style.transform='translate3d('+(p*shift)+'px,0,0)';bar.style.width=(p*100)+'%';",
    "track.style.transform='translate3d('+(p*shift)+'px,0,0)';bar.style.width=(p*100)+'%';var mc=document.getElementById('mcue');if(mc)mc.style.opacity=Math.max(0,Math.min(1,(0.9-p)/0.2));")

# 4) ticker logos: light versions for phones, low priority
os.makedirs(os.path.join(root,'img'),exist_ok=True)
def logo(m):
    name=m.group(1); w=int(m.group(2)); rest=m.group(3)
    p=os.path.join(root,'img','lg-%s.webp'%name); out=os.path.join(root,'img','lg-%s-s.webp'%name)
    if not os.path.exists(out):
        im=Image.open(p).convert('RGBA'); h=84; im=im.resize((round(im.width*h/im.height),h),Image.LANCZOS); im.save(out,'WEBP',quality=78,alpha_quality=90,method=6)
    return '<picture><source media="(max-width:899px)" srcset="img/lg-%s-s.webp"><img src="img/lg-%s.webp" alt="" width="%d" height="120"%s fetchpriority="low"></picture>'%(name,name,w,rest)
t,n=re.subn(r'<img src="img/lg-([a-z]+)\.webp" alt="" width="(\d+)" height="120"([^>]*)>',logo,t); print('logos',n)
t,n2=re.subn(r'(<img src="img/lg-maxlux\.svg"[^>]*?)>',r'\1 fetchpriority="low">',t); print('svg',n2)

# 5) GSAP only when the steps section is near
rep('<script defer src="/vendor/gsap-3.15.1.min.js"></script>\n<script defer src="/vendor/ScrollTrigger-3.15.1.min.js"></script>\n','')
rep("addEventListener('DOMContentLoaded',function(){\n  if(!window.gsap||!window.ScrollTrigger)return;\n  var list=document.querySelector('#process .steps');if(!list)return;",
    "/* 28.11: GSAP נטען רק כשמתקרבים למקטע הצעדים, לא בטעינת הדף */\nfunction stepsInit(){\n  if(!window.gsap||!window.ScrollTrigger)return;\n  var list=document.querySelector('#process .steps');if(!list)return;")
rep("  addEventListener('load',function(){ScrollTrigger.refresh()});\n});\n</script>",
    "  ScrollTrigger.refresh();\n}\n(function(){\n  var list=document.querySelector('#process .steps'),done=0;if(!list)return;\n  function ld(src,cb){var s=document.createElement('script');s.src=src;s.onload=cb;document.head.appendChild(s)}\n  function go(){if(done)return;done=1;ld('/vendor/gsap-3.15.1.min.js',function(){ld('/vendor/ScrollTrigger-3.15.1.min.js',stepsInit)})}\n  if(window.IntersectionObserver){var io=new IntersectionObserver(function(e){if(e[0].isIntersecting){io.disconnect();go()}},{rootMargin:'1500px 0px'});io.observe(list)}else go();\n})();\n</script>")

# 6) Meta pixel: queue events immediately, load the heavy script on first interaction or 4s after load
a=t.index("  if(LIVE){var px=function(){!function(f,b,e,v,n,t,s)"); b=t.index("\n",t.index("else setTimeout(px,0)}",a))
old=t[a:b]; assert "fbq('init','3078561329005345');fbq('track','PageView')" in old and old.count('\n')==1
new='''  if(LIVE){!function(f){if(f.fbq)return;var n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[]}(window);fbq('init','3078561329005345');fbq('track','PageView');
    /* 28.11: האירועים נרשמים בתור מיד. הסקריפט הכבד עצמו נטען בנגיעה/גלילה ראשונה, או 4 שניות אחרי הטעינה */
    var pxd=0,pxe=['pointerdown','touchstart','keydown','scroll','wheel'];
    function pxl(){var s=document.createElement('script');s.async=!0;s.src='https://connect.facebook.net/en_US/fbevents.js';document.head.appendChild(s)}
    function pxgo(){if(pxd)return;pxd=1;pxe.forEach(function(n){removeEventListener(n,pxgo)});if(window.requestIdleCallback)requestIdleCallback(pxl,{timeout:1500});else setTimeout(pxl,0)}
    pxe.forEach(function(n){addEventListener(n,pxgo,{passive:true})});
    addEventListener('pagehide',pxgo);
    if(document.readyState==='complete')setTimeout(pxgo,4000);else addEventListener('load',function(){setTimeout(pxgo,4000)})}'''
t=t[:a]+new+t[b:]

# 7) intro a little shorter on phones (about 1.5s instead of 2.1s)
rep("var T1=820,TS=640,T2=1750,T3=2100;","var q=W<700?0.72:1,T1=820*q,TS=640*q,T2=1750*q,T3=2100*q; /* 28.11: פתיח קצר יותר בטלפון */")
open(os.path.join(root,'index.html'),'w',encoding='utf-8').write(t)
print('ok',len(t))
