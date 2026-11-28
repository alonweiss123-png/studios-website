/* מקור הביקור ומדידה. משותף לכל העמודים: מוטמע בדף הבית ונטען כ-/site.js בשאר. */
(function(){
  if(window.__sh)return;
  var LIVE=/^(www\.)?studios\.ninja$/.test(location.hostname);
  function live(){return LIVE||window.__SH_TEST_LIVE===true}
  var SECRET='84373481945a8a0b8c3'+'18e4c3241f49d709b6bb6fec7ad9680a71f18fb75e8cf',HUB='https://studios-hub.vercel.app/api/';
  var FT='lead_first_touch',FT_MS=90*24*60*60*1000,KEYS=['utm_source','utm_medium','utm_campaign','utm_content','utm_term'];
  function readFT(){try{var f=JSON.parse(localStorage.getItem(FT)||'null');if(f&&Date.now()-f.ts<FT_MS)return f}catch(e){}return null}
  function getUtm(){try{return JSON.parse(sessionStorage.getItem('lead_utm')||'{}')}catch(e){return {}}}
  function leadTags(){var s=getUtm();return Object.keys(s).length?s:(readFT()||{})}
  (function(){var q=new URLSearchParams(location.search),st={},found=false;
    KEYS.forEach(function(k){var v=q.get(k);if(v){st[k]=v;found=true}});
    try{if(found)sessionStorage.setItem('lead_utm',JSON.stringify(st))}catch(e){}
    try{if(readFT())return;var ref='';try{var h=new URL(document.referrer).hostname;if(h&&h!==location.hostname)ref=h}catch(e){}
      if(!found&&!ref)return;var ft={ts:Date.now()};if(found)for(var k in st)ft[k]=st[k];if(ref)ft.ref=ref;localStorage.setItem(FT,JSON.stringify(ft))}catch(e){}
  })();
  function leadSource(u,fbc){var s=String(u.utm_source||'').toLowerCase();
    if(/instagram|^ig\b|ig[_-]?ads/.test(s))return 'ig_ads';if(/facebook|^fb\b|fb[_-]?ads|\bmeta\b/.test(s))return 'fb_ads';
    if(/whatsapp|^wa$/.test(s))return 'whatsapp';if(!s&&fbc)return 'fb_ads';return 'organic'}
  function cookie(n){var m=document.cookie.match(new RegExp('(^| )'+n+'=([^;]+)'));return m?m[2]:null}
  function sid(){try{var s=sessionStorage.getItem('sh_session_id');if(!s){s=(window.crypto&&crypto.randomUUID)?crypto.randomUUID():Date.now().toString(36)+Math.random().toString(36).slice(2);sessionStorage.setItem('sh_session_id',s)}return s}catch(e){return null}}
  function device(){var ua=navigator.userAgent;return /iPad|Tablet/i.test(ua)?'tablet':/Mobi|Android|iPhone|iPod/i.test(ua)?'mobile':'desktop'}
  function track(type,label){if(!live())return;try{var u=getUtm();fetch(HUB+'track?secret='+SECRET,{method:'POST',headers:{'content-type':'application/json'},keepalive:true,body:JSON.stringify({
    event_type:type,label:label!=null?String(label):undefined,session_id:sid(),page_path:location.pathname,referrer:document.referrer||undefined,device:device(),
    utm_source:u.utm_source||undefined,utm_medium:u.utm_medium||undefined,utm_campaign:u.utm_campaign||undefined,utm_content:u.utm_content||undefined,utm_term:u.utm_term||undefined})}).catch(function(){})}catch(e){}}
  function fb(){if(live()&&typeof window.fbq==='function')try{window.fbq.apply(null,arguments)}catch(e){}}
  function pct(){var el=document.documentElement;return Math.min(100,Math.round((el.scrollTop/((el.scrollHeight-el.clientHeight)||1))*100))}
  window.__sh={live:live,track:track,fb:fb,leadTags:leadTags,leadSource:leadSource,cookie:cookie,HUB:HUB,SECRET:SECRET};
  window.__shTrack=track;
  track('page_view');
  (function(){var th=[25,50,75,100],fired={},fbf={};addEventListener('scroll',function(){var p=pct();
    th.forEach(function(x){if(p>=x&&!fired[x]){fired[x]=1;track('scroll_depth',x)}});
    [50,75].forEach(function(x){if(p>=x&&!fbf[x]){fbf[x]=1;fb('trackCustom','ScrollDepth',{depth:x+'%'})}})},{passive:true})})();
  (function(){function q(){return String(Math.min(4,Math.floor(pct()/100*4)+1))}
    function beat(){if(document.visibilityState!=='hidden')track('heartbeat',q())}beat();setInterval(beat,15000)})();
  setTimeout(function(){fb('trackCustom','TimeOnPage',{seconds:30})},30000);
  setTimeout(function(){fb('trackCustom','TimeOnPage',{seconds:60})},60000);
  /* פיקסל מטא: רק בכתובת האמיתית, מיד כשהדף מוכן ובלי לחכות לתמונות */
  if(LIVE){!function(f){if(f.fbq)return;var n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[]}(window);fbq('init','3078561329005345');fbq('track','PageView');
    /* 28.11: האירועים נרשמים בתור מיד. הסקריפט הכבד עצמו נטען בנגיעה/גלילה ראשונה, או 4 שניות אחרי הטעינה */
    var pxd=0,pxe=['pointerdown','touchstart','keydown','scroll','wheel'];
    /* 28.11: Microsoft Clarity (מפות חום והקלטות גלישה). נטען יחד עם הפיקסל: בנגיעה/גלילה ראשונה או 4 שניות אחרי הטעינה */
    window.clarity=window.clarity||function(){(window.clarity.q=window.clarity.q||[]).push(arguments)};
    function pxl(){[ 'https://connect.facebook.net/en_US/fbevents.js','https://www.clarity.ms/tag/zkulsh3o7j' ].forEach(function(u){var s=document.createElement('script');s.async=!0;s.src=u;document.head.appendChild(s)})}
    function pxgo(){if(pxd)return;pxd=1;pxe.forEach(function(n){removeEventListener(n,pxgo)});if(window.requestIdleCallback)requestIdleCallback(pxl,{timeout:1500});else setTimeout(pxl,0)}
    pxe.forEach(function(n){addEventListener(n,pxgo,{passive:true})});
    addEventListener('pagehide',pxgo);
    if(document.readyState==='complete')setTimeout(pxgo,4000);else addEventListener('load',function(){setTimeout(pxgo,4000)})}
  /* וואטסאפ, טלפון ויומן */
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;var h=a.getAttribute('href')||'';
    if(/wa\.me|api\.whatsapp/.test(h))fb('track','Contact',{content_name:'WhatsApp Click',content_category:'contact'});
    else if(/^tel:/.test(h))fb('track','Contact',{content_name:'Phone Click',content_category:'contact'});
    else if(/calendar\.app\.google/.test(h)){track('booking_click',location.pathname);fb('track','Contact',{content_name:'Booking Click',content_category:'contact'})}
  },true);
})();
