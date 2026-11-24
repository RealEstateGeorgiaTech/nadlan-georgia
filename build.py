#!/usr/bin/env python3
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'engine'))
from engine import Site, fmt

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'site')
f = lambda n: fmt(n, ',')

THEME = """
/* VOICE: friendly, direct Hebrew guide for Israeli investors, RTL
   IDEA: a boarding pass to Batumi: two-hour flight arc from Tel Aviv over the sea
   PICTURE: flight arc between two coasts with the Batumi skyline; price rows
   COLOUR and TYPE: white ground, deep indigo dominant, pale lavender support, orange accent; Rubik + Heebo (Hebrew)
   LAYOUT: right-to-left, full-width bands, 1240px content, 14px corners */
:root{color-scheme:light;--bg:#fff;--ink:#1a1733;--ink2:#36325a;--mute:#5d5a7c;--sea:#3b2f86;--sea2:#5041a8;--aqua:#f2f0fb;--line:#e0ddf2;--line2:#c3bde6;--coral:#ff7a45;
--tint1:#ebe8fa;--tint2:#faf9ff;--radius:14px;--btn-radius:12px;--bar-radius:7px;--head-font:Rubik,system-ui,sans-serif;--body-font:Heebo,system-ui,sans-serif;--head-weight:700;--foot-bg:#1d1747;--foot-ink:#dcd8f3}
body{font-size:17px}
"""

SRC = {
 'mfa': ('משרד החוץ של גאורגיה: אזרחי ישראל נכנסים ללא ויזה לשנה', 'https://israel.mfa.gov.ge/en/visa-free-with-israel'),
 'dtt': ('האמנה למניעת כפל מס בין גאורגיה לישראל, בתוקף מ־22.11.2011 (משרד האוצר של גאורגיה)', 'https://www.mof.ge/images/File/gakopa-dabegvra-sintezurebi/2022/15-07-2022/Israel/State%20of%20Israel%20(in%20force%2022.11.11).pdf'),
 'fl_bus': ('Skyscanner: טיסות ישירות תל אביב–בטומי', 'https://www.skyscanner.co.za/routes/tlv/bus/ben-gurion-intl-to-batumi.html'),
 'fl_bus2': ('FlightsFrom: משך הטיסה תל אביב–בטומי', 'https://www.flightsfrom.com/TLV-BUS'),
 'oneclick': ('Georgia Today: Oneclick Airways פותחת קו תל אביב–בטומי, יולי 2026', 'https://georgiatoday.ge/oneclick-airways-launches-tel-aviv-batumi-flights-expands-operations-to-tbilisi/'),
 'fl_tbs': ('idealo: טיסות ישירות תל אביב–טביליסי', 'https://flights.idealo.com/route/Tel-Aviv-TLV/Tbilisi-TBS'),
 'fl_tbs2': ('FlightConnections: משך הטיסה תל אביב–טביליסי', 'https://www.flightconnections.com/flights-from-tlv-to-tbs'),
 'gt_kob': ('Galt &amp; Taggart: שמונה חודשי 2026, כולל לאום הקונים (Homesoverseas)', 'https://www.homesoverseas.ru/eng/news/Bolee_70_kvartir_prodannyh_v_Batumi_v_2026_godu_priobreli_inostrancy'),
 'gt_sales': ('Galt &amp; Taggart: מכירות וקונים בבטומי, ינואר–אוגוסט 2026 (International Investment)', 'https://internationalinvestment.biz/en/business/9064-batumi-real-estate-market-sales-growth-galt-taggart.html'),
 'gt_aug': ('Galt &amp; Taggart: מחירים לפי שכונות בבטומי, ינואר–אוגוסט 2026 (International Investment)', 'https://internationalinvestment.biz/en/business/9099-batumi-real-estate-trends-prices-and-sales-by-district.html'),
 'ii_2026': ('מחירים ותשואות בטביליסי ובבטומי, 2026 (International Investment)', 'https://internationalinvestment.biz/en/real-estate/8910-georgia-real-estate-2026-prices-and-yields-in-tbilisi-and-batumi.html'),
 'israelis': ('International Investment: ישראלים מגדילים השקעות בנדל״ן בגאורגיה', 'https://internationalinvestment.biz/en/real-estate/8214-israelis-increase-investment-in-georgias-real-estate-market.html'),
 'tbc_sep': ('TBC Capital: טביליסי, ספטמבר 2026 (International Investment)', 'https://internationalinvestment.biz/en/real-estate/9034-tbilisi-apartment-sale-prices-september-tbc-capital.html'),
 'geostat_q3': ('Geostat: מחירים לפי רובעים בטביליסי, רבעון 3 2026 (Georgia Today)', 'https://georgiatoday.ge/?p=115443'),
 'hs_yield': ('Homesoverseas: התשואה בבטומי ירדה מ־8.8% ל־7.1%', 'https://www.homesoverseas.ru/eng/articles/14899'),
 'madloba_buy': ('Madloba: רכישת נכס בגאורגיה על ידי זר', 'https://madloba.info/en/faq/housing/buying-property-in-georgia-as-a-foreigner/'),
 'madloba_rent': ('Madloba: מס על השכרת דירה (סעיף 81)', 'https://madloba.info/en/faq/work-business-taxes/tax-on-renting-out-an-apartment-in-georgia/'),
 'madloba_tax': ('Madloba: מיסים ומעמד עסק קטן', 'https://madloba.info/faq/work-business-taxes/taxes-and-vat-in-georgia/'),
 'madloba_poa': ('Madloba: ייפוי כוח לעסקה בגאורגיה', 'https://madloba.info/en/blog/laws-of-georgia/doverennost-ne-grazhdaninu-gruzii'),
 'madloba_rp': ('Madloba: זמני טיפול באשרת שהייה', 'https://madloba.info/en/faq/residence-and-citizenship/check-residence-permit-status-georgia/'),
 'chambers': ('Chambers Real Estate 2026: Georgia', 'https://practiceguides.chambers.com/practice-guides/real-estate-2026/georgia'),
 'eig': ('EIG Law: סף אשרת השהייה מ־1 במרץ 2026', 'https://eiglaw.com/georgia-to-increase-real-estate-investment-threshold-for-residence-permits-effective-march-1-2026/'),
 'visaatlas': ('VisaAtlas: אשרת שהייה לבעלי נכסים', 'https://visaatlas.org/visas/georgia/short-term-residence-real-estate'),
 'sda': ('הסוכנות לפיתוח שירותים ציבוריים: אשרות שהייה', 'https://sda.gov.ge/en/products/migration-residence-permits/'),
 'andersen': ('Andersen Georgia: מס במכירת דירה', 'https://ge.andersen.com/georgia-property-tax/'),
 'sova': ('SOVA: סף מס הרכוש הועלה ל־100,000 לארי', 'https://sovanews.tv/en/2026/09/30/georgian-parliament-approves-abolition-of-40000-gel-property-tax-threshold/amp/'),
 'gpg_buy': ('Global Property Guide: עלויות רכישה בגאורגיה', 'https://www.globalpropertyguide.com/asia/georgia/buying-guide'),
 'safebuy': ('SafeBuy: בדיקת פרויקטים במרשם', 'https://safebuy.ge/properties/new-developments'),
 'insurance': ('evisa-card: דרישת ביטוח בריאות לנכנסים לגאורגיה מ־2026', 'https://www.evisa-card.com/fr/visa-georgia'),
 'napr': ('הסוכנות הלאומית למרשם הציבורי', 'https://napr.gov.ge'),
 'rs': ('רשות המסים של גאורגיה', 'https://www.rs.ge'),
}

S = Site(domain='https://nadlan-georgia.com', lang='he', dir='rtl', out=OUT, utm='nadlan-georgia', theme_css=THEME,
         fonts_href='https://fonts.googleapis.com/css2?family=Rubik:wght@600;700&amp;family=Heebo:wght@400;600;700&amp;display=swap',
         logo='נדל״ן<span>·</span>גאורגיה',
         nav=[('', 'דף הבית'), ('batumi/', 'בטומי'), ('tbilisi/', 'טביליסי'), ('tisot/', 'טיסות ונסיעה'), ('eich-liknot/', 'איך קונים'),
              ('misim/', 'מיסים'), ('tsua/', 'תשואה'), ('toshavut/', 'אשרת שהייה'), ('shelot/', 'שאלות')],
         labels=dict(home='דף הבית', updated='עודכן', sources='מקורות', crumbs='ניווט', nav='מדורים', facts_label='נתונים מרכזיים',
                     sources_note='לכל נתון מצוינים התקופה והמקור. אנליסטים שונים מודדים פלחי שוק שונים, ולכן משווים רק נתונים מאותו מקור.',
                     draft='טיוטה לאישור. המודעות לדוגמה יוחלפו במודעות אמיתיות; כל שאר הנתונים מגובים במקורות.',
                     disclaimer='המידע באתר הוא מידע כללי ואינו ייעוץ משפטי או ייעוץ מס.',
                     submit='שליחת פנייה', form_draft='טיוטה: הטופס עדיין לא מחובר, הפנייה לא נשלחה.'),
         footer_blurb='<b>נדל״ן·גאורגיה</b> הוא מדריך בעברית לרוכשי נדל״ן בגאורגיה, חלק מפרויקט <a href="{BRIK}">Brik</a>.',
         footer_cols=[('ערים', [('batumi/', 'בטומי'), ('tbilisi/', 'טביליסי')]),
                      ('רכישה', [('eich-liknot/', 'איך קונים'), ('knia-merahok/', 'רכישה מרחוק'), ('misim/', 'מיסים'), ('toshavut/', 'אשרת שהייה'), ('tsua/', 'תשואה')]),
                      ('האתר', [('tisot/', 'טיסות ונסיעה'), ('shelot/', 'שאלות נפוצות'), ('odot/', 'אודות'), ('kesher/', 'צור קשר'), ('pratiyut/', 'פרטיות')])],
         updated='נובמבר 2026', sources=SRC)

BAT = [('בטומי העתיקה', 3224, 839), ('גוניו–קווריאטי', 2657, 196), ('שדרת הגיבורים', 2255, 2485), ('מחינג׳אורי', 1998, 779), ('השדרה החדשה', 1798, 4417), ('קובולטי', 1734, 401)]
TBS = [('וואקה', 3180), ('סבורטלו', 1732), ('קרצאניסי', 1671), ('דידובה', 1425), ('איסאני', 1407), ('סמגורי', 1178), ('דידי דיגומי', 1148), ('גלדאני', 1146)]

SCENE = '''<svg class="scene" viewBox="0 0 600 500" role="img" aria-label="איור: מסלול טיסה מתל אביב לבטומי מעל הים, כשעתיים ועשרים דקות">
<defs><linearGradient id="hsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e4e0fa"/><stop offset="1" stop-color="#faf9ff"/></linearGradient>
<linearGradient id="hsea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5041a8"/><stop offset="1" stop-color="#3b2f86"/></linearGradient></defs>
<rect width="600" height="500" rx="14" fill="url(#hsky)"/>
<circle cx="110" cy="90" r="34" fill="#ffd2a8"/>
<path d="M0 360 C120 340 220 350 320 370 C420 390 520 380 600 360 V500 H0Z" fill="url(#hsea)"/>
<g stroke="#b7aef0" stroke-width="3" stroke-linecap="round" opacity=".55"><path d="M60 420 h60 M200 450 h80 M380 420 h70 M480 460 h70"/></g>
<g fill="#fff"><rect x="40" y="300" width="22" height="64"/><rect x="66" y="280" width="18" height="84"/><rect x="88" y="310" width="26" height="54"/></g>
<text x="76" y="270" text-anchor="middle" font-family="Heebo,sans-serif" font-weight="700" font-size="16" fill="#1a1733">תל אביב</text>
<g fill="#fff"><rect x="470" y="250" width="20" height="112"/><path d="M496 362 V200 q12 -18 24 0 V362Z"/><rect x="528" y="280" width="22" height="82"/><rect x="554" y="300" width="18" height="62"/></g>
<rect x="506" y="214" width="4" height="120" fill="#ff7a45"/>
<text x="520" y="180" text-anchor="middle" font-family="Heebo,sans-serif" font-weight="700" font-size="16" fill="#1a1733">בטומי</text>
<path d="M90 260 C200 80 400 60 510 170" fill="none" stroke="#ff7a45" stroke-width="3" stroke-dasharray="9 9"/>
<g transform="translate(300 96) rotate(8)"><path d="M-26 0 L26 0 L34 -6 L38 0 L34 6 L26 0" fill="#3b2f86"/><path d="M-4 0 L-16 -20 L-8 -20 L10 0Z M-4 0 L-16 20 L-8 20 L10 0Z" fill="#3b2f86"/><path d="M-26 0 L-32 -10 L-28 -10 L-20 0Z" fill="#3b2f86"/></g>
<rect x="232" y="126" width="140" height="40" rx="10" fill="#fff" stroke="#e0ddf2"/>
<text x="302" y="152" text-anchor="middle" font-family="Heebo,sans-serif" font-weight="700" font-size="17" fill="#3b2f86">כ־2:20 שעות</text>
</svg>'''

def form(extra=''):
    return S.lead_form(f'''<label>שם<input name="name" autocomplete="name" required></label>
<label>וואטסאפ, טלגרם או אימייל<input name="contact" required></label>
<label>עיר<select name="city"><option>עדיין לא החלטתי</option><option>בטומי</option><option>טביליסי</option><option>מקום אחר בגאורגיה</option></select></label>
<label>תקציב<select name="budget"><option>עד 80,000$</option><option>80,000–150,000$</option><option>150,000–300,000$</option><option>מעל 300,000$</option></select></label>
<label>מטרה<select name="goal"><option>השקעה והשכרה</option><option>דירת נופש</option><option>אשרת שהייה</option></select></label>{extra}''')

CTA = lambda c, t='דירות בגאורגיה ב־Brik', x='מודעות מיזמים, סוכנויות ובעלים, עם סינון לפי עיר, מחיר וגודל.': S.cta(c, t, x, 'לקטלוג')

S.page('', 'נדל״ן בגאורגיה למשקיעים מישראל — בטומי וטביליסי',
 'מדריך בעברית לקניית דירה בגאורגיה: מחירים בבטומי ובטביליסי, טיסות ישירות, כניסה ללא ויזה, מיסים, אמנת המס עם ישראל ואשרת שהייה.', None, f'''
<section class="hero band"><div class="wrap">
 <div><h1>נדל״ן בגאורגיה: מה כדאי לדעת לפני שקונים דירה</h1>
 <p class="lede">אזרחים זרים, כולל ישראלים, קונים דירות בגאורגיה באותם תנאים כמו אזרחי המדינה. בבטומי ישראלים היו 12% מהקונים בפרויקטים חדשים בינואר–אוגוסט 2026, ובטביליסי הם הקבוצה הזרה הגדולה ביותר.</p>
 <div class="ctas"><a class="btn" href="#cities">בטומי או טביליסי?</a>{S.a("eich-liknot/", "איך העסקה עובדת", "btn ghost")}</div></div>
 {SCENE}
</div></section>
{S.facts([('כ־2:20', 'שעות טיסה ישירה מתל אביב לבטומי', 'אל על, ארקיע ואחרות'), ('שנה', 'שהייה ללא ויזה לאזרחי ישראל', 'משרד החוץ של גאורגיה'), ('7.1%–8.3%', 'תשואה ברוטו משכירות: בטומי וטביליסי', '2026, Galt &amp; Taggart, TBC Capital'), ('150,000$', 'שווי נכס מינימלי לאשרת שהייה', 'מ־1 במרץ 2026')])}
<section class="band" id="cities"><div class="wrap two">
 <a class="dcard" href="@/batumi/index.html"><b>בטומי</b><span class="p">1,408$ למ״ר בממוצע</span><p>עיר נופש על הים השחור. רוב הקונים זרים, הרבה דירות להשכרה לטווח קצר. דירות חדשות, ספטמבר 2026, Colliers.</p></a>
 <a class="dcard" href="@/tbilisi/index.html"><b>טביליסי</b><span class="p">1,373$ למ״ר בממוצע</span><p>הבירה. שוק של קונים מקומיים, השכרה לאורך כל השנה ותשואה ברוטו של כ־8.3%. כל העסקאות, ספטמבר 2026, TBC Capital.</p></a>
</div></section>
<section class="band alt"><div class="wrap two">
 <div><h2>למה ישראלים קונים בגאורגיה</h2><ul class="txt"><li>טיסה ישירה קצרה לבטומי ולטביליסי.</li><li>כניסה ללא ויזה ושהייה של עד שנה.</li><li>מחירים נמוכים בהרבה מאשר בישראל ורכישה פשוטה יחסית.</li><li>אמנה למניעת כפל מס בין ישראל לגאורגיה, בתוקף מ־2011.</li></ul>
 <p>מצד שני: הכנסה בדולרים ובלארי, היצע גדול של דירות דומות בבטומי, ותלות בעונת התיירות. {S.a("tsua/", "על התשואה בפועל")}</p></div>
 <div><h2>דירות מתוך הקטלוג</h2><p>מבחר דירות עדכני יוצג כאן לאחר חיבור הקטלוג. בינתיים הקטלוג המלא זמין באתר הראשי.</p><a class="btn" href="{S.brik('home-listings')}">לכל הדירות</a></div>
</div></section>
<section class="band" id="lead"><div class="wrap two">
 <div><h2>קבלו רשימת דירות מותאמת</h2><p>ספרו לנו על התקציב והמטרה, וסוכן של Brik ישלח אפשרויות ויענה על שאלות. הפנייה מגיעה רק לצוות Brik; פרטים ב{S.a("pratiyut/", "מדיניות הפרטיות")}.</p>
 <p class="sub">התוכן נבדק על ידי שותפי Brik בגאורגיה. {S.a("odot/", "אודות")}</p></div>
 {form()}
</div></section>''', srcs=['madloba_buy', 'gt_kob', 'israelis', 'fl_bus', 'mfa', 'ii_2026', 'tbc_sep', 'dtt', 'eig'])

S.page('batumi/', 'דירה בבטומי — מחירים לפי שכונות, תשואה ומה לבדוק',
 'קניית דירה בבטומי: מחירים לפי שכונות, מי קונה, תשואה משכירות, טיסות ישירות מישראל ומה לבדוק בפרויקט.',
 [('batumi/', 'בטומי')], f'''
<section class="band"><div class="wrap"><h2>מחיר למ״ר לפי שכונה</h2><p>דירות גמורות בשוק הראשוני, ינואר–אוגוסט 2026, Galt &amp; Taggart.</p>
 {S.rows([(n, f'{f(s)} עסקאות', p, f'{f(p)}$ למ״ר', None) for n, p, s in BAT], 3300)}</div></section>
<section class="band alt"><div class="wrap two">
 <div class="prose"><h2>מי קונה בבטומי</h2><p>אצל היזמים שנסקרו ב־Galt &amp; Taggart בינואר–אוגוסט 2026, אזרחי גאורגיה היו 28% מהקונים. אחריהם: קונים מאוקראינה, רוסיה ובלארוס (19%), מאירופה (17%) ומישראל (12%).</p>
 <h2>השכונות בקצרה</h2><ul class="txt"><li><b>השדרה החדשה:</b> רוב המגדלים והאפרטהוטלים החדשים, כ־40% מכל המכירות בעיר.</li><li><b>בטומי העתיקה:</b> המרכז ההיסטורי, היקר ביותר.</li><li><b>מחינג׳אורי וגוניו:</b> פרברים שקטים יותר לאורך החוף.</li><li><b>קובולטי:</b> עיירת נופש נפרדת מצפון, זולה יותר.</li></ul></div>
 <div class="prose"><h2>מה לבדוק</h2><ul class="check"><li>היזם הוא בעל הקרקע והקרקע לא משועבדת.</li><li>היתר בנייה תואם לפרויקט.</li><li>היזם כבר מסר בניינים בעבר.</li><li>היחידה רשומה כדירת מגורים ולא כחדר מלון — זה משפיע על המס.</li><li>תשלומים צמודים לשלבי הבנייה.</li></ul>
 <div class="note">בפרויקטים גדולים יש מאות סטודיו דומים, והתחרות על שוכרים ועל קונים בהמשך גבוהה.</div></div>
</div></section>
{CTA('batumi', 'דירות בבטומי', 'מבחר דירות בבטומי בקטלוג Brik.')}''', h1='דירה בבטומי',
 lede='בבטומי רוב הקונים הם זרים: 72% בפרויקטים החדשים שנסקרו בינואר–אוגוסט 2026. מחיר דירה גמורה חדשה נע בין 1,734$ ל־3,224$ למ״ר, לפי השכונה.',
 srcs=['gt_aug', 'gt_kob', 'gt_sales', 'safebuy'])

S.page('tbilisi/', 'דירה בטביליסי — רובעים, מחירים ותשואה',
 'קניית דירה בטביליסי: מחירים לפי רובעים, תשואה משכירות, מי קונה ולמה ישראלים בוחרים בבירה.',
 [('tbilisi/', 'טביליסי')], f'''
<section class="band"><div class="wrap"><h2>מחיר למ״ר בדירות חדשות לפי רובע</h2><p>TBC Capital, יולי 2026, שלד לבן.</p>
 {S.rows([(n, 'דירות חדשות', p, f'{f(p)}$ למ״ר', None) for n, p in TBS], 3300)}
 <p class="sub" style="margin-top:12px">מטצמינדה, המרכז ההיסטורי, היא היקרה ביותר לפי Geostat (7,004 לארי למ״ר, רבעון 3 2026), אך TBC Capital לא מפרסמת עבורה מחיר בדולרים.</p></div></section>
<section class="band alt"><div class="wrap two">
 <div class="prose"><h2>השוק בקצרה</h2><ul class="txt"><li>מחיר ממוצע: 1,373$ למ״ר בספטמבר 2026 (TBC Capital).</li><li>תשואה ברוטו: 8.3% באוגוסט 2026.</li><li>קונים זרים: כ־12% מהעסקאות; ישראלים הם הקבוצה הזרה הגדולה ביותר.</li></ul>
 <p>בניגוד לבטומי, טביליסי היא שוק של תושבים מקומיים ושל השכרה לאורך כל השנה.</p></div>
 <div class="prose"><h2>ישן או חדש</h2><p>חלק גדול מהדירות בשוק המשני נמצא בבניינים מהתקופה הסובייטית. בדירה כזו כדאי לבדוק את מצב המבנה והתשתיות עם מהנדס. דירות חדשות נמכרות בשלד שחור, לבן או ירוק, או גמורות.</p></div>
</div></section>
{CTA('tbilisi', 'דירות בטביליסי', 'מבחר דירות בטביליסי בקטלוג Brik.')}''', h1='דירה בטביליסי',
 lede='מחיר ממוצע של דירה בטביליסי בספטמבר 2026 היה 1,373$ למ״ר. הפער בין הרובעים גדול: מ־1,146$ בגלדאני ועד 3,180$ בוואקה לדירות חדשות.',
 srcs=['ii_2026', 'tbc_sep', 'geostat_q3', 'israelis'])

S.page('tisot/', 'טיסות לגאורגיה וכניסה ללא ויזה — מידע לישראלים',
 'טיסות ישירות מתל אביב לבטומי ולטביליסי, משך הטיסה, כניסה ללא ויזה לשנה לאזרחי ישראל וביטוח בריאות.',
 [('tisot/', 'טיסות ונסיעה')], f'''
<section class="band"><div class="wrap two">
 <div class="prose"><h2>תל אביב–בטומי</h2><p>טיסה ישירה של כשעתיים ועשרים דקות. בקו טסות אל על וארקיע, ובקיץ 2026 הצטרפה Oneclick Airways עם שתי טיסות בשבוע.</p>
 <h2>תל אביב–טביליסי</h2><p>כשעתיים וארבעים דקות. בקו טסות בין היתר אל על, ישראייר וארקיע, בממוצע כמה טיסות ביום.</p>
 <p class="sub">לוחות הזמנים משתנים לפי עונה — בדקו מול חברות התעופה.</p></div>
 <div class="prose"><h2>כניסה ושהייה</h2><ul class="txt"><li>אזרחי ישראל נכנסים לגאורגיה ללא ויזה ויכולים לשהות עד שנה מלאה.</li><li>קניית דירה אינה דורשת ויזה או אשרת שהייה.</li><li>מ־2026 גאורגיה דורשת מנכנסים ביטוח בריאות לנסיעה, ובביקורת הגבולות עשויים לבקש הוכחה. בדקו את הדרישה העדכנית לפני הטיסה.</li></ul>
 <h2>ביקור לפני רכישה</h2><p>הטיסה הקצרה מאפשרת לבקר בדירה ובאזור לפני שמחליטים. מי שלא יכול להגיע יכול לקנות גם {S.a("knia-merahok/", "מרחוק, בייפוי כוח")}.</p></div>
</div></section>
{CTA('flights')}''', h1='טיסות וכניסה לגאורגיה',
 lede='בטומי נמצאת כשעתיים ועשרים דקות טיסה מתל אביב, וטביליסי כשעתיים וארבעים. אזרחי ישראל נכנסים ללא ויזה ויכולים לשהות עד שנה.',
 srcs=['fl_bus', 'fl_bus2', 'oneclick', 'fl_tbs', 'fl_tbs2', 'mfa', 'insurance'])

S.page('eich-liknot/', 'איך קונים דירה בגאורגיה — שלב אחר שלב',
 'תהליך רכישת דירה בגאורגיה למשקיעים מישראל: בדיקה במרשם, הסכם מקדמי, תשלום דרך בנק, חוזה, רישום ומשכנתא לזרים.',
 [('eich-liknot/', 'איך קונים')], f'''
<section class="band"><div class="wrap"><h2>שלבי העסקה</h2>
 <ol class="steps">
  <li><h3>בחירת נכס</h3><p>עיר, שכונה, דירה חדשה או יד שנייה, ומה המטרה: השכרה, נופש או אשרת שהייה.</p></li>
  <li><h3>בדיקה במרשם</h3><p>נסח מהמרשם הציבורי (napr.gov.ge): מי הבעלים, ואם יש משכנתא, עיקול או שעבוד.</p></li>
  <li><h3>הסכם מקדמי</h3><p>מחיר, מועדים, מקדמה ותנאי החזר המקדמה. כדאי שעורך דין יעבור עליו.</p></li>
  <li><h3>תשלום דרך בנק</h3><p>העברה בנקאית לחשבון המוכר. הבנק עשוי לבקש מסמכים על מקור הכסף.</p></li>
  <li><h3>חוזה מכר</h3><p>נחתם אצל נוטריון או בבית השירותים הציבוריים, בגאורגית ולרוב גם בתרגום.</p></li>
  <li><h3>רישום</h3><p>הבעלות עוברת ברגע הרישום במרשם הציבורי, בדרך כלל תוך יום עד כמה ימי עבודה.</p></li>
 </ol></div></section>
<section class="band alt"><div class="wrap two">
 <div class="prose"><h2>מי יכול לקנות</h2><p>זרים, יחידים וחברות, קונים דירות, בתים ונכסים מסחריים באותם תנאים כמו אזרחי גאורגיה. המגבלה היחידה היא קרקע חקלאית. אין צורך בוויזה, בתושבות או בשותף מקומי.</p>
 <h2>משכנתא</h2><p>חלק מהבנקים מלווים לזרים. למשל, ב־TBC Bank יש מסלול מקוצר: הון עצמי מ־20%, הלוואה בשווה ערך של 3,000$ עד 300,000$, בלארי או ביורו. ב־26 באוקטובר 2026 הריבית הנומינלית התחילה מ־9.9%.</p></div>
 <div class="prose"><h2>פרויקט בבנייה</h2><p>בגאורגיה אין ערבות מדינה לכספי רוכשי דירות על הנייר. ההגנה שלכם היא החוזה, לוח התשלומים והניסיון של היזם.</p>
 <ul class="check"><li>הקרקע בבעלות היזם ולא משועבדת.</li><li>היתר בנייה לבניין הזה.</li><li>בניינים קודמים שנמסרו בפועל.</li><li>מועד מסירה, קנס על איחור ותנאי החזר כספי.</li></ul></div>
</div></section>
{CTA('how')}''', h1='איך קונים דירה בגאורגיה',
 lede='כדי לקנות דירה בגאורגיה מספיק דרכון. העסקה נרשמת במרשם הציבורי, בדרך כלל תוך יום עד כמה ימי עבודה, ומאותו רגע אתם הבעלים.',
 srcs=['madloba_buy', 'chambers', 'ii_2026', 'safebuy', 'napr'])

S.page('knia-merahok/', 'קניית דירה בגאורגיה מרחוק — ייפוי כוח מישראל',
 'איך קונים דירה בגאורגיה בלי להגיע: ייפוי כוח, אפוסטיל ותרגום לגאורגית, תשלום בטוח ומה הנציג צריך לבדוק.',
 [('knia-merahok/', 'רכישה מרחוק')], f'''
<section class="band"><div class="wrap two">
 <div class="prose"><h2>ייפוי כוח</h2><p>נציג יכול לחתום בשמכם על בסיס ייפוי כוח נוטריוני. חותמים עליו אצל נוטריון בישראל, מוסיפים אפוסטיל, ובגאורגיה מתרגמים לגאורגית ומאשרים את התרגום אצל נוטריון.</p>
 <h2>מה לכתוב בייפוי הכוח</h2><ul class="txt"><li>הנכס המסוים, או גבולות מחיר ושטח.</li><li>האם הנציג חותם על ההסכם המקדמי, על חוזה המכר או על שניהם.</li><li>זכות לקבל כסף בשמכם — רק אם באמת צריך.</li></ul></div>
 <div class="prose"><h2>תשלום בטוח</h2><ul class="check"><li>רק העברה בנקאית לחשבון המוכר.</li><li>נסח מרשם לפני המקדמה ושוב לפני החתימה.</li><li>אחרי הרישום: עותק החוזה ונסח חדש על שמכם.</li><li>נציג שאינו קשור למוכר או ליזם.</li></ul></div>
</div></section>
{CTA('remote')}''', h1='רכישה מרחוק',
 lede='לא חייבים לטוס לגאורגיה כדי לקנות. נציג עם ייפוי כוח נוטריוני, עם אפוסטיל ותרגום לגאורגית, יכול לחתום בשמכם, והרישום במרשם זהה לעסקה רגילה.',
 srcs=['madloba_poa', 'madloba_buy', 'napr'])

S.page('misim/', 'מיסים על נדל״ן בגאורגיה ואמנת המס עם ישראל',
 'מיסים על דירה בגאורגיה ב־2026: אין מס רכישה, 5% על שכירות, מס רכוש מעל 100,000 לארי, מכירה אחרי שנתיים, ואמנת כפל המס עם ישראל.',
 [('misim/', 'מיסים')], f'''
<section class="band"><div class="wrap"><h2>המיסים בגאורגיה</h2>
 <table class="stack"><thead><tr><th>מצב</th><th>שיעור</th><th>תנאים</th></tr></thead><tbody>
 <tr><td>רכישה</td><td class="k">אין מס</td><td>אין מס העברה. עלויות הקונה הן בדרך כלל 0.6%–1.1% מהמחיר.</td></tr>
 <tr><td>מס רכוש</td><td class="k">0% או 0.8%–1%</td><td>מ־1 באוקטובר 2026 רק אם הכנסת המשפחה בשנה הקודמת עלתה על 100,000 לארי; לפי שווי שוק.</td></tr>
 <tr><td>השכרת דירה למגורים</td><td class="k">5%</td><td>מההכנסה ברוטו, בלי ניכוי הוצאות (סעיף 81 לפקודת המס).</td></tr>
 <tr><td>עוסק עם מעמד עסק קטן</td><td class="k">1% מהמחזור</td><td>עד מחזור של 500,000 לארי בשנה; בדקו מול רשות המסים אם מתאים להשכרה קצרה.</td></tr>
 <tr><td>מכירה אחרי יותר משנתיים</td><td class="k">0%</td><td>רווח ממכירת דירת מגורים פטור.</td></tr>
 <tr><td>מכירה לפני שנתיים</td><td class="k">5%</td><td>על הרווח, בדירות.</td></tr>
 </tbody></table></div></section>
<section class="band alt"><div class="wrap two">
 <div class="prose"><h2>ומה לגבי ישראל?</h2><p>בין ישראל לגאורגיה יש אמנה למניעת כפל מס, בתוקף מ־22 בנובמבר 2011. בדרך כלל, לפי מודל ה־OECD שעליו האמנה מבוססת, למדינה שבה הנכס נמצא יש זכות למסות הכנסה ממנו, ומדינת התושבות מעניקה זיכוי.</p>
 <p>תושבי ישראל ממוסים בישראל על הכנסותיהם גם מחו״ל, ויש חובות דיווח על נכסים והכנסות בחו״ל.</p></div>
 <div class="prose"><div class="note">לפני הרכישה התייעצו עם רואה חשבון או יועץ מס בישראל: איך תדווח הכנסת השכירות, איך יחושב הזיכוי על המס ששולם בגאורגיה, ומה יחול במכירה.</div>
 {S.related([('tsua/', 'תשואה'), ('eich-liknot/', 'איך קונים')])}</div>
</div></section>
{CTA('tax')}''', h1='מיסים על נדל״ן בגאורגיה',
 lede='בגאורגיה אין מס רכישה, ועל השכרת דירה למגורים משלמים 5% מההכנסה. בין ישראל לגאורגיה יש אמנה למניעת כפל מס, אבל את החבות בישראל כדאי לבדוק עם יועץ מס.',
 srcs=['gpg_buy', 'ii_2026', 'sova', 'madloba_rent', 'madloba_tax', 'andersen', 'dtt', 'rs'])

S.page('tsua/', 'תשואה משכירות בגאורגיה — בטומי מול טביליסי',
 'כמה מרוויחים מהשכרת דירה בגאורגיה: תשואה ברוטו בבטומי ובטביליסי, השכרה לטווח קצר, דוגמת חישוב ומה לבדוק בחוזה ניהול.',
 [('tsua/', 'תשואה')], f'''
<section class="band"><div class="wrap"><h2>תשואה ברוטו</h2>
 {S.rows([('טביליסי', 'אוגוסט 2026, TBC Capital', 8.3, '8.3%', None), ('בטומי', 'יוני 2026, Galt &amp; Taggart', 7.1, '7.1%', None)], 9)}
 <p style="margin-top:14px">בבטומי התשואה ירדה מ־8.8% ב־2024. התשואה נטו, אחרי הוצאות, מס ותקופות ריקות, נמוכה יותר.</p></div></section>
<section class="band alt"><div class="wrap two">
 <div class="prose"><h2>דוגמת חישוב</h2><p>דירה של 40 מ״ר בבטומי, בשכירות ממוצעת של 10.6$–12.3$ למ״ר בחודש, מכניסה כ־424$–492$ בחודש, או כ־5,100$–5,900$ בשנה לפני הוצאות. אחרי מס של 5%, ניהול, תחזוקה וחודשים ריקים, ההכנסה נטו נמוכה יותר.</p></div>
 <div class="prose"><h2>השכרה לטווח קצר</h2><p>בבטומי מחיר לילה ממוצע הוא כ־65$ בעונה וכ־54$ מחוץ לעונה. בטביליסי: כ־57$ ללילה עם תפוסה של 38.9%.</p>
 <h2>חוזה ניהול</h2><p>בדקו את חלק המפעיל, מי משלם על תיקונים וריהוט, משך החוזה ואיך יוצאים ממנו. תשואה ״מובטחת״ של יזם היא לרוב תחזית, לא התחייבות.</p></div>
</div></section>
{CTA('yield')}''', h1='תשואה משכירות',
 lede='התשואה ברוטו מהשכרת דירה היא כ־8.3% בטביליסי וכ־7.1% בבטומי (2026). זה לפני מיסים, ניהול ותקופות ריקות, כך שהרווח בפועל נמוך יותר.',
 srcs=['ii_2026', 'hs_yield', 'madloba_rent'])

S.page('toshavut/', 'אשרת שהייה בגאורגיה דרך נדל״ן — 150,000$',
 'אשרת שהייה בגאורגיה לבעלי נכסים מ־1 במרץ 2026: סף של 150,000$, שמאות, בני משפחה, זמני טיפול ושטח הדירה הנדרש בבטומי.',
 [('toshavut/', 'אשרת שהייה')], f'''
{S.facts([('150,000$', 'שווי שוק מינימלי של נכס לא חקלאי', 'מ־1 במרץ 2026; קודם 100,000$'), ('שנה', 'תוקף, עם חידוש שנתי', 'EIG Law'), ('עד 30 יום', 'זמן טיפול; מהר יותר בתשלום נוסף', 'Madloba, אוקטובר 2026')], three=True)}
<section class="band"><div class="wrap two">
 <div class="prose"><h2>תנאים</h2><ul class="txt"><li>בבעלותכם נכס לא חקלאי בגאורגיה, רשום במרשם הציבורי.</li><li>שווי השוק לפחות 150,000$, לפי שמאי מוסמך; מחיר החוזה אינו קובע. אפשר לחבר כמה נכסים.</li><li>בן או בת זוג וילדים יכולים להיכלל.</li></ul>
 <p>האשרה אינה אוטומטית: ההחלטה בידי הסוכנות לפיתוח שירותים ציבוריים.</p></div>
 <div class="prose"><h2>מה צריך לדעת</h2><ul class="txt"><li>אשרה זו אינה מובילה לתושבות קבע.</li><li>אזרחי ישראל ממילא יכולים לשהות שנה ללא ויזה; האשרה רלוונטית בעיקר למי שרוצה לגור בגאורגיה לאורך זמן.</li><li>אשרת משקיע נפרדת דורשת השקעה של 300,000$ לפחות.</li></ul></div>
</div></section>
<section class="band alt"><div class="wrap"><h2>כמה מ״ר צריך בבטומי</h2><p>לפי המחיר הממוצע בכל שכונה (Galt &amp; Taggart, ינואר–אוגוסט 2026). השמאות של הדירה עצמה היא שקובעת.</p>
 <table><thead><tr><th>שכונה</th><th class="n">$ למ״ר</th><th class="n">שטח נדרש</th></tr></thead><tbody>{''.join(f'<tr><td>{n}</td><td class="n">{f(p)}</td><td class="n">{-(-150000 // p)} מ״ר</td></tr>' for n, p, _ in BAT)}</tbody></table></div></section>
{CTA('residence')}''', h1='אשרת שהייה דרך נדל״ן',
 lede='מ־1 במרץ 2026 בעלי נכס בגאורגיה בשווי של 150,000$ לפחות יכולים להגיש בקשה לאשרת שהייה לשנה, עם חידוש שנתי.',
 srcs=['eig', 'madloba_rp', 'visaatlas', 'sda', 'mfa', 'gt_aug', 'gt_kob'])

FAQ = [
 ('האם ישראלי יכול לקנות דירה בגאורגיה?', 'כן, באותם תנאים כמו אזרח גאורגי. המגבלה היחידה היא קרקע חקלאית.', 'eich-liknot/'),
 ('צריך ויזה?', 'לא. אזרחי ישראל נכנסים ללא ויזה ושוהים עד שנה, והקנייה עצמה דורשת רק דרכון.', 'tisot/'),
 ('כמה זמן הטיסה?', 'כשעתיים ועשרים דקות לבטומי וכשעתיים וארבעים לטביליסי, בטיסות ישירות.', 'tisot/'),
 ('כמה עולה דירה בבטומי?', 'דירות חדשות עלו בממוצע 1,408$ למ״ר בספטמבר 2026; דירה גמורה עולה 1,734$–3,224$ למ״ר לפי השכונה.', 'batumi/'),
 ('מה התשואה?', 'כ־8.3% ברוטו בטביליסי וכ־7.1% בבטומי, לפני הוצאות ומס.', 'tsua/'),
 ('יש כפל מס?', 'יש אמנה למניעת כפל מס בין ישראל לגאורגיה מ־2011. בדקו עם יועץ מס בישראל איך לדווח.', 'misim/'),
 ('אפשר לקנות בלי לטוס?', 'כן, בייפוי כוח נוטריוני עם אפוסטיל ותרגום לגאורגית.', 'knia-merahok/'),
 ('קנייה מקנה אשרת שהייה?', 'נכס בשווי 150,000$ לפחות מאפשר להגיש בקשה לאשרה לשנה. היא אינה אוטומטית.', 'toshavut/'),
]
ldq = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a, _ in FAQ]}, ensure_ascii=False)
S.page('shelot/', 'שאלות נפוצות על נדל״ן בגאורגיה', 'תשובות קצרות לישראלים שרוצים לקנות דירה בגאורגיה.', [('shelot/', 'שאלות')],
 '<section class="band"><div class="wrap">' + ''.join(f'<details><summary>{q}</summary><p>{a} {S.a(t, "להרחבה")}</p></details>' for q, a, t in FAQ) + '</div></section>' + CTA('faq'),
 h1='שאלות נפוצות', lede='תשובות קצרות עם קישורים לעמודים המלאים. נכון לנובמבר 2026.', srcs=['madloba_buy', 'mfa', 'fl_bus', 'ii_2026', 'dtt', 'eig'],
 head_extra=f'\n<script type="application/ld+json">{ldq}</script>')

S.page('odot/', 'אודות נדל״ן·גאורגיה', 'מי כותב את המדריך, מאיפה הנתונים ואיך האתר קשור ל־Brik.', [('odot/', 'אודות')], f'''
<section class="band"><div class="wrap two"><div class="prose"><h2>על המדריך</h2><p>נדל״ן·גאורגיה הוא מדריך בעברית למי ששוקל לקנות דירה בגאורגיה, בעיקר בבטומי ובטביליסי.</p>
<p>האתר הוא חלק מ־<a href="{S.brik('about')}">Brik</a>, פלטפורמת נדל״ן בגאורגיה. הקישורים למודעות וטופס הפנייה מובילים לקטלוג ולסוכנות של Brik.</p>
<h2>איך אנחנו עובדים</h2><ul class="txt"><li>לכל נתון מצוינים מקור ותקופה.</li><li>לא מערבבים נתונים של אנליסטים שונים באותה השוואה.</li><li>עמודי המשפט והמס נבדקים על ידי שותפי Brik בגאורגיה.</li></ul></div>
<div class="prose"><h2>הכותבים</h2><div class="note">טיוטה: כאן יופיעו שמות, תמונות וניסיון של הכותבים והבודקים.</div><h2>מצאתם טעות?</h2><p>כתבו לנו דרך {S.a("kesher/", "עמוד יצירת הקשר")}.</p></div></div></section>''',
 h1='אודות', lede='מדריך בעברית לנדל״ן בגאורגיה, חלק מפרויקט Brik.')

S.page('kesher/', 'צור קשר — נדל״ן·גאורגיה', 'פנייה לצוות Brik בנושא רכישת דירה בגאורגיה.', [('kesher/', 'צור קשר')], f'''
<section class="band"><div class="wrap two"><div class="prose"><h2>כתבו לנו</h2><p>סוכן של Brik יענה על שאלות על ערים, דירות ותהליך הרכישה, וישלח רשימת דירות.</p><div class="note">טיוטה: טלפון, וואטסאפ, אימייל וכתובת יתווספו לפני ההשקה.</div></div>
{form('<label>שאלה<textarea name="question"></textarea></label>')}</div></section>''', h1='צור קשר', lede='שאלו שאלה או בקשו רשימת דירות מותאמת.')

S.page('pratiyut/', 'מדיניות פרטיות — נדל״ן·גאורגיה', 'איזה מידע האתר אוסף ואיך משתמשים בו.', [('pratiyut/', 'פרטיות')], '''
<section class="band"><div class="wrap prose"><div class="note">טיוטה לבדיקה משפטית: שם הישות המשפטית, כתובת ופרטי קשר לבקשות מידע יתווספו לפני ההשקה.</div>
<h2>איזה מידע נאסף</h2><p>מה שמזינים בטופס: שם, פרטי קשר, עיר, תקציב, מטרה ושאלה.</p>
<h2>למה</h2><p>כדי שסוכן של Brik יוכל לפנות אליכם ולשלוח דירות מתאימות. לא נשתמש במידע לשום מטרה אחרת בלי הסכמתכם.</p>
<h2>מי רואה</h2><p>צוות Brik בלבד. איננו מוכרים את המידע ואיננו מעבירים אותו לצד שלישי, אלא אם החוק מחייב.</p>
<h2>כמה זמן נשמר</h2><p>כל עוד צריך כדי לענות וללוות את העסקה, או עד שתבקשו למחוק.</p>
<h2>הזכויות שלכם</h2><p>אפשר לבקש לעיין במידע, לתקן אותו או למחוק אותו.</p>
<h2>ניתוח תנועה</h2><p>ייתכן שנשתמש בכלי ניתוח תנועה. קישורים ל־Brik כוללים תגיות שמראות שהביקור הגיע מאתר זה.</p></div></section>''',
 h1='מדיניות פרטיות', lede='איך אנחנו מטפלים במידע שנשלח בטופס.')

S.finish()
