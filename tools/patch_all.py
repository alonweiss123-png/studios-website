import re,sys,os,glob
from PIL import Image
root=sys.argv[1]
TAP='html{-webkit-tap-highlight-color:transparent}'
for f in sorted(glob.glob(os.path.join(root,'**/*.html'),recursive=True)):
    t=open(f,encoding='utf-8').read();o=t
    if TAP not in t:
        i=t.index('</style>');t=t[:i]+'\n/* 28.11: בלי ריבוע אפור בנגיעה במובייל */\n'+TAP+'\n'+t[i:]
    if t!=o:open(f,'w',encoding='utf-8').write(t)
# meta descriptions (150-160)
D={'shopify.html':'בניית חנות שופיפיי לעסקים בישראל: קודם מתכננים את הדרך של הקונה לתשלום, ואז מעצבים ובונים. עברית RTL, סליקה ישראלית והדרכה. Shopify Select Partner, 65+ חנויות.',
 'migration.html':'מעבר לשופיפיי לחנות קיימת: החנות הישנה מוכרת עד היום האחרון, כל כתובת מקבלת הפניה קבועה, והדומיין עובר אחרון. מ-WooCommerce, מ-Wix וממערכות ישנות.',
 'index.html':'Studios, סטודיו לחנויות אונליין ו-Shopify Select Partner ממודיעין. בונים את החנות מהרגע שבו הקונה לוחץ לשלם ואחורה: קופה, עגלה, עמוד מוצר, ורק אז דף הבית.'}
for n,d in D.items():
    assert 140<=len(d)<=160,(n,len(d))
    f=os.path.join(root,n);t=open(f,encoding='utf-8').read()
    t,a=re.subn(r'(<meta name="description" content=")[^"]*(")',lambda m:m.group(1)+d+m.group(2),t)
    t,b=re.subn(r'(<meta property="og:description" content=")[^"]*(")',lambda m:m.group(1)+d+m.group(2),t)
    assert a==1 and b==1,(n,a,b);open(f,'w',encoding='utf-8').write(t);print(n,len(d))
# results: image dimensions
f=os.path.join(root,'results.html');t=open(f,encoding='utf-8').read();c=0
def dim(m):
    global c
    if ' width=' in m.group(0):return m.group(0)
    p=os.path.join(root,m.group(1).lstrip('/'));w,h=Image.open(p).size;c+=1
    return m.group(0)[:-1]+f' width="{w}" height="{h}">'
t=re.sub(r'<img src="([^"]+)"[^>]*>',dim,t)
if '.bk img{display:block;max-width:100%;height:auto}' not in t:
    assert t.count('.bk img{display:block;max-width:100%}')==1
    t=t.replace('.bk img{display:block;max-width:100%}','.bk img{display:block;max-width:100%;height:auto}')
open(f,'w',encoding='utf-8').write(t);print('results imgs',c)
# site.js: same pixel deferral as the home page
f=os.path.join(root,'site.js');t=open(f,encoding='utf-8').read()
if 'pxgo' not in t:
    a=t.index("  if(LIVE){var px=function(){!function(f,b,e,v,n,t,s)");b=t.index("\n",t.index("else setTimeout(px,0)}",a))
    home=open(os.path.join(root,'index.html'),encoding='utf-8').read()
    x=home.index("  if(LIVE){!function(f){if(f.fbq)return;");y=home.index("setTimeout(pxgo,4000)})}",x)+len("setTimeout(pxgo,4000)})}")
    t=t[:a]+home[x:y]+t[b:];open(f,'w',encoding='utf-8').write(t);print('site.js pixel ok')
