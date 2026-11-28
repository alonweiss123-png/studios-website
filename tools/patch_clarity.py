import sys,os,re
root=sys.argv[1];CID='zkulsh3o7j'
OLD="function pxl(){var s=document.createElement('script');s.async=!0;s.src='https://connect.facebook.net/en_US/fbevents.js';document.head.appendChild(s)}"
NEW=("/* 28.11: Microsoft Clarity (מפות חום והקלטות גלישה). נטען יחד עם הפיקסל: בנגיעה/גלילה ראשונה או 4 שניות אחרי הטעינה */\n"
"    window.clarity=window.clarity||function(){(window.clarity.q=window.clarity.q||[]).push(arguments)};\n"
"    function pxl(){[ 'https://connect.facebook.net/en_US/fbevents.js','https://www.clarity.ms/tag/"+CID+"' ].forEach(function(u){var s=document.createElement('script');s.async=!0;s.src=u;document.head.appendChild(s)})}")
for n in ['index.html','site.js']:
    f=os.path.join(root,n);t=open(f,encoding='utf-8').read()
    if 'clarity.ms' not in t:
        assert t.count(OLD)==1,n;t=t.replace(OLD,NEW)
    if n=='index.html' and "track('form_submit')" not in t:
        a="btn.textContent='שולח';sent=true;";assert t.count(a)==1;t=t.replace(a,a+"track('form_submit');")
    open(f,'w',encoding='utf-8').write(t)
# questionnaire: own loader (the page does not use site.js)
f=os.path.join(root,'questionnaire-v2.html');t=open(f,encoding='utf-8').read()
if 'clarity.ms' not in t:
    a='<!-- End Facebook Pixel Code -->';assert t.count(a)==1
    js='''<!-- 28.11: Microsoft Clarity. רק בכתובת האמיתית, נטען בנגיעה ראשונה או 4 שניות אחרי הטעינה. שדות טופס ממוסכים כברירת מחדל -->
    <script>
      (function(){
        if(!/^(www\\.)?studios\\.ninja$/.test(location.hostname))return;
        window.clarity=window.clarity||function(){(window.clarity.q=window.clarity.q||[]).push(arguments)};
        var d=0,ev=['pointerdown','touchstart','keydown','scroll','wheel'];
        function go(){if(d)return;d=1;ev.forEach(function(n){removeEventListener(n,go)});var s=document.createElement('script');s.async=!0;s.src='https://www.clarity.ms/tag/%s';document.head.appendChild(s)}
        ev.forEach(function(n){addEventListener(n,go,{passive:true})});
        if(document.readyState==='complete')setTimeout(go,4000);else addEventListener('load',function(){setTimeout(go,4000)});
      })();
    </script>'''%CID
    t=t.replace(a,a+'\n    '+js);open(f,'w',encoding='utf-8').write(t)
# privacy policy
f=os.path.join(root,'privacy.html');t=open(f,encoding='utf-8').read()
if 'Clarity' not in t:
    a='<li><strong>Meta (Facebook / Instagram / WhatsApp)</strong>';assert t.count(a)==1
    t=t.replace(a,'<li><strong>Microsoft Clarity</strong>: מדידת שימוש באתר: מפות חום והקלטות גלישה אנונימיות (תנועות, לחיצות וגלילה). תוכן שמוקלד בשדות טופס ממוסך ואינו נשמר בהקלטה.</li>\n            '+a)
    a='<p>באתר פועלים <strong>פיקסל פייסבוק (Meta Pixel)</strong> ועוגיות תפקוד.';assert t.count(a)==1
    t=t.replace(a,'<p>באתר פועלים <strong>פיקסל פייסבוק (Meta Pixel)</strong>, <strong>Microsoft Clarity</strong> (מפות חום והקלטות גלישה, לשיפור האתר) ועוגיות תפקוד.')
    open(f,'w',encoding='utf-8').write(t)
# results: 44px tap targets in the section nav
f=os.path.join(root,'results.html');t=open(f,encoding='utf-8').read()
if 'bnav-44' not in t:
    i=t.rindex('</style>');t=t[:i]+'\n/* 28.11 bnav-44: יעדי נגיעה של 44 פיקסלים בניווט האזורים */\n.bk .bnav .links a,.bk .bnav .bbtn.sm{min-height:44px;display:inline-flex;align-items:center}\n'+t[i:]
    open(f,'w',encoding='utf-8').write(t)
print('ok')
