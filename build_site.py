# -*- coding: utf-8 -*-
"""
build_site.py
يولّد ملف index.html لموقع أسرة الجمعية التاريخية.

التشغيل:
    python build_site.py

عدّل البيانات في الأعلى (النصوص واللجان) وشغّل السكريبت، وارفع index.html الجديد على GitHub.
"""
import base64
from html import escape
from pathlib import Path

HERE = Path(__file__).parent

# ---------------- البيانات (عدّل هنا) ----------------
TITLE = "أسرة الجمعية التاريخية"
SUBTITLE = "قسم التاريخ – كلية الآداب"
SLOGAN = "نصنع ذكرياتنا، ونترك أثرًا يليق بتاريخنا."

ABOUT = (
    "أسرة الجمعية التاريخية هي كيان طلابي بقسم التاريخ في كلية الآداب، "
    "يجمع الطلاب في أنشطة ثقافية واجتماعية وفنية ورياضية، ويهدف إلى تنمية روح "
    "التعاون والانتماء، وإتاحة مساحة للإبداع والمشاركة وصناعة تجارب جامعية مميزة."
)

COMMITTEES = [
    ("𓏞", "اللجنة الثقافية", "أنشطة معرفية ومسابقات وفعاليات تثري الحياة الجامعية."),
    ("✦", "اللجنة الفنية", "مساحة للمواهب والإبداع والفنون المختلفة."),
    ("⚽", "اللجنة الرياضية", "أنشطة رياضية وروح فريق ومنافسة إيجابية."),
    ("▣", "اللجنة الإعلامية", "تغطية أخبار الأسرة وتوثيق الفعاليات ونشرها."),
    ("♡", "اللجنة الاجتماعية", "تعزيز الروابط والتواصل بين أعضاء الأسرة."),
    ("⚙", "اللجنة التنظيمية", "تنظيم الاجتماعات والفعاليات وتنسيق العمل."),
    ("HR", "الموارد البشرية", "متابعة الأعضاء ودعم التعاون والعمل الجماعي."),
    ("PR", "العلاقات العامة", "التواصل والتنسيق وبناء علاقات طيبة."),
]

ACTIVITIES_TEXT = "هنا تُضاف صور الفعاليات وأخبار الاجتماعات والزيارات والمسابقات ومبادرات الأسرة أولًا بأول."
ACTIVITIES_NOTE = "يمكن استبدال هذا النص بصور وأخبار حقيقية عند تجهيز محتوى الأسرة."

CONTACT_TITLE = "كن جزءًا من الحكاية"
CONTACT_TEXT = "معًا نصنع عامًا جامعيًا مليئًا بالأنشطة والإنجازات."
CONTACT_NOTE = "أضف هنا رابط صفحة الأسرة أو وسيلة التواصل الرسمية."

LOGO_FILE = HERE / "logo.jpg"
OUTPUT_FILE = HERE / "index.html"

# ---------------- التنسيق ----------------
CSS = """
:root{--navy:#101a43;--blue:#18275d;--gold:#c99b43;--gold2:#f0d28b;--cream:#f7f0df;--ink:#18203a}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;font-family:Tahoma,Arial,sans-serif;background:#f7f2e7;color:var(--ink);line-height:1.85}
header{background:linear-gradient(135deg,#0b1231,#1b2a61);color:white;border-bottom:5px solid var(--gold);position:relative;overflow:hidden}
header:before,header:after{content:"𓂀";position:absolute;color:#d7b56b;opacity:.10;font-size:180px;top:-48px}
header:before{right:2%}header:after{left:2%}
nav{max-width:1100px;margin:auto;padding:15px 22px;display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;position:relative;z-index:1}
.brand{font-weight:800;color:var(--gold2);font-size:1.15rem}
nav a{color:#fff;text-decoration:none;margin:0 8px;font-size:.95rem}
nav a:hover{color:var(--gold2)}
.hero{max-width:1100px;margin:auto;padding:45px 22px 65px;display:grid;grid-template-columns:1.2fr .8fr;align-items:center;gap:35px;position:relative;z-index:1}
.hero h1{font-size:clamp(2rem,5vw,3.4rem);line-height:1.35;margin:0 0 12px;color:var(--gold2)}
.hero p{font-size:1.1rem;color:#f4ecd9;max-width:620px}
.logo-wrap{display:flex;justify-content:center}
.logo{width:min(100%,340px);aspect-ratio:1;object-fit:cover;border-radius:50%;border:6px solid var(--gold);box-shadow:0 12px 35px #0008}
.btn{display:inline-block;margin-top:14px;background:var(--gold);color:#111936;text-decoration:none;padding:10px 22px;border-radius:30px;font-weight:bold}
main{max-width:1100px;margin:auto;padding:35px 22px 70px}
.section{margin:25px 0 45px}
.section h2{color:var(--blue);font-size:1.8rem;margin:0 0 14px;display:flex;align-items:center;gap:12px}
.section h2:after{content:"";height:3px;flex:1;background:linear-gradient(to left,var(--gold),transparent)}
.intro{background:white;border:1px solid #e6d6b4;border-right:5px solid var(--gold);border-radius:16px;padding:22px;box-shadow:0 8px 22px #18275d0c}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:15px}
.card{background:white;border:1px solid #e8dcc5;border-radius:15px;padding:19px;box-shadow:0 7px 18px #18275d0b}
.card .symbol{font-size:1.8rem;color:var(--gold)}
.card h3{margin:5px 0;color:var(--blue)}
.card p{margin:0;color:#596078}
.callout{background:linear-gradient(135deg,#101a43,#25366e);color:white;border:2px solid var(--gold);border-radius:18px;padding:25px;text-align:center}
.callout h2{color:var(--gold2);display:block}
.callout h2:after{display:none}
footer{background:#0b1231;color:#e9dfc9;text-align:center;padding:23px;border-top:4px solid var(--gold)}
.small{font-size:.9rem;color:#d7cba9}
@media(max-width:720px){.hero{grid-template-columns:1fr;text-align:center;padding-top:30px}.logo{width:min(78vw,290px)}nav{justify-content:center}nav .links{text-align:center}}
"""

# ---------------- القالب ----------------
def committee_cards():
    return "\n".join(
        f'<div class="card"><div class="symbol">{escape(sym)}</div>'
        f"<h3>{escape(name)}</h3><p>{escape(desc)}</p></div>"
        for sym, name, desc in COMMITTEES
    )


def build():
    logo_b64 = base64.b64encode(LOGO_FILE.read_bytes()).decode("ascii")
    return f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#101a43">
<title>{escape(TITLE)} | قسم التاريخ</title>
<style>
{CSS}</style>
</head>
<body>
<header id="home">
<nav>
<div class="brand">𓂀 {escape(TITLE)}</div>
<div class="links">
<a href="#about">عن الأسرة</a><a href="#committees">اللجان</a><a href="#activities">الأنشطة</a><a href="#contact">تواصل معنا</a>
</div>
</nav>
<div class="hero">
<div>
<h1>{escape(TITLE)}</h1>
<p>{escape(SUBTITLE)}<br>{escape(SLOGAN)}</p>
<a class="btn" href="#about">اكتشف الأسرة</a>
</div>
<div class="logo-wrap"><img class="logo" src="data:image/jpeg;base64,{logo_b64}" alt="شعار {escape(TITLE)}"></div>
</div>
</header>
<main>
<section class="section" id="about">
<h2>من نحن؟</h2>
<div class="intro">
<p>{escape(ABOUT)}</p>
</div>
</section>
<section class="section" id="committees">
<h2>لجان الأسرة</h2>
<div class="grid">
{committee_cards()}
</div>
</section>
<section class="section" id="activities">
<h2>فعالياتنا وأنشطتنا</h2>
<div class="intro"><p>{escape(ACTIVITIES_TEXT)}</p><p class="small">{escape(ACTIVITIES_NOTE)}</p></div>
</section>
<section class="section callout" id="contact">
<h2>{escape(CONTACT_TITLE)}</h2>
<p>{escape(CONTACT_TEXT)}</p>
<p class="small">{escape(CONTACT_NOTE)}</p>
</section>
</main>
<footer>
<strong>{escape(TITLE)}</strong><br>
<span class="small">{escape(SUBTITLE)}</span>
</footer>
</body>
</html>
"""


if __name__ == "__main__":
    OUTPUT_FILE.write_text(build(), encoding="utf-8")
    print(f"تم إنشاء {OUTPUT_FILE}")
