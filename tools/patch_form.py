import sys,os
root=sys.argv[1];f=os.path.join(root,'index.html');t=open(f,encoding='utf-8').read()
def rep(a,b):
    global t
    assert t.count(a)==1,(a[:70],t.count(a));t=t.replace(a,b)
if 'function leadDone' not in t:
    # 1) the form waits for the server before showing "thank you"
    rep("var btn=form.querySelector('button');btn.disabled=true;btn.textContent='שולח';sent=true;track('form_submit');",
        "var btn=form.querySelector('button'),btnTxt=btn.innerHTML;btn.disabled=true;btn.textContent='שולח';sent=true;")
    a=t.index("    fetch(HUB+'leads/webhook?secret='+SECRET,");b=t.index("(window.__SH_NAV||function(u){location.href=u})('/thank-you.html');\n  });",a)
    blk=t[a:b]
    assert blk.count(".catch(function(){});")==2 and blk.count("fetch(")==2
    i=blk.index("    fetch('https://formspree.io")
    hub=blk[:i].rstrip();bk=blk[i:].rstrip()
    assert hub.endswith(".catch(function(){});") and bk.endswith(".catch(function(){});")
    hub="    var hubP="+hub.strip()[:-len(".catch(function(){});")]+".then(function(r){return r.status},function(){return 0});"
    bk="    var bkP="+bk.strip()[:-len(".catch(function(){});")]+".then(function(r){return r.ok},function(){return false});"
    new=('''    /* 28.11: עמוד התודה מוצג רק אחרי שהליד התקבל (ב-CRM או בגיבוי). כישלון מוצג לגולש במקום להיבלע */
    var settled=false;
    function leadDone(){if(settled)return;settled=true;track('form_submit');(window.__SH_NAV||function(u){location.href=u})('/thank-you.html')}
    function leadFail(m){if(settled)return;settled=true;sent=false;btn.disabled=false;btn.innerHTML=btnTxt;fail(m)}
'''+hub+'\n'+bk+'''
    hubP.then(function(st){
      if(st>=200&&st<300)return leadDone();
      if(st===422)return leadFail('מספר הטלפון לא התקבל. כדאי לבדוק אותו ולנסות שוב.');
      bkP.then(function(ok){if(ok)leadDone();else leadFail('השליחה נכשלה. אפשר לנסות שוב, או לכתוב לנו בוואטסאפ.')});
    });
    setTimeout(leadDone,8000); /* רשת איטית: הבקשות ממשיכות ברקע (keepalive), לא משאירים את הגולש תקוע */
''')
    t=t[:a]+new+"  });"+t[b+len("(window.__SH_NAV||function(u){location.href=u})('/thank-you.html');\n  });"):]
    # 2) work section: a clear way to the results book
    rep('  <div class="wrail mono"><div class="wb"><b id="wbar"></b></div></div>\n</section>',
        '  <div class="wrail mono"><div class="wb"><b id="wbar"></b></div></div>\n  <p class="wmore"><a class="svl" href="/results.html">המספרים בספר העבודות</a></p>\n</section>')
    i=t.index('</style>');t=t[:i]+'.wmore{margin-top:clamp(22px,3vw,36px)}\n.work .wmore .svl{color:var(--cream)}\n'+t[i:]
    open(f,'w',encoding='utf-8').write(t);print('ok')
