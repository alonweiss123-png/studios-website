import sys,os
root=sys.argv[1]
F=[
('blog/mechir-chanut-shopify.html','מול המסלול שאתם על, כי','מול המסלול שבחרתם, כי'),
('blog/rtl-shopify.html','לאיזה כיוון זז קרוסלה','לאיזה כיוון זזה קרוסלה'),
('blog/shopify-vs-woocommerce.html','הודאות שווה יותר','הוודאות שווה יותר'),
('blog/shopify-vs-woocommerce.html','הפער הזה הוא הסיבה מספר אחת לחנויות ווקומרס שנשארות שנתיים בלי עדכון ואז נפרצות.','הפער הזה הוא הדרך שבה חנויות ווקומרס נשארות שנתיים בלי עדכון ואז נפרצות.'),
('blog/lamah-hachanut-lo-mamira.html','זו הסיבה מספר אחת לנטישת עגלה בכל שוק.','זו אחת הסיבות הנפוצות ביותר לנטישת עגלה.'),
('accessibility.html','ייתכן ובאתר','ייתכן שבאתר'),
('accessibility.html','שספק הוידאו מציע','שספק הווידאו מציע'),
('privacy.html','במידה ונודע לך','אם נודע לך'),
('privacy.html',"בתפקוד חלק מהפיצ'רים","בתפקוד של חלק מהאפשרויות"),
('questionnaire-v2.html','הפרטים נשמרים אצלנו בלבד ולא מועברים הלאה','הפרטים משמשים רק ליצירת קשר איתכם'),
('results.html','כל מספר בעמוד צולם מלוח הניהול של החנות, עם תאריך.','המספרים בעמוד צולמו מלוח הניהול של החנות, עם תאריך. מה שנמסר מהלקוח מסומן כך.'),
('shopify.html','חלק מהחנויות. את כולן אפשר לראות ב<a href="/#work">עמוד הבית</a>.','חלק מהחנויות. עוד חנויות ב<a href="/#work">עמוד הבית</a>.'),
('checklist/pre-open.html','וההזמנה פגה אחרי 7 ימים','ובקשת ההעברה פגה אחרי 7 ימים'),
('cro.html','<title>אבחון מסע לקוח לחנות אונליין: יש גולשים ואין מכירות | Studios</title>','<title>אבחון מסע לקוח: יש גולשים ואין מכירות | Studios</title>'),
]
for f,a,b in F:
    p=os.path.join(root,f);t=open(p,encoding='utf-8').read()
    if b in t and a not in t: continue
    assert t.count(a)==1,(f,a,t.count(a));open(p,'w',encoding='utf-8').write(t.replace(a,b))
print('copy fixes',len(F))
