#!/usr/bin/env python3
"""Builds the bilingual portfolio site for Olfat Elkohly.

Usage:  python3 build.py        -> writes index.html and en.html next to this script
Edit the CONTENT dictionaries below, run again, then commit and push.
"""
import html, os, json

SITE_URL = "https://olfat-alkahli.github.io"   # change after creating the GitHub Pages site (or your own domain)
EMAIL = "Olfat9462@gmail.com"
PHONE = "+966 567 097 869"
PHONE_LINK = "+966567097869"
LINKEDIN = "https://www.linkedin.com/in/olfat-elkohly-06564292/"

e = html.escape

# ----------------------------------------------------------------------------- content
CATS = {
    "video":  {"ar": "سيناريو الفيديو",          "en": "Video scripts",        "color": "#B5402F"},
    "news":   {"ar": "الأخبار والتقارير الصحفية", "en": "News & press reports", "color": "#1F5878"},
    "web":    {"ar": "صفحات تفاعلية",            "en": "Interactive pages",    "color": "#2E7D52"},
    "social": {"ar": "سوشال ميديا",              "en": "Social media",         "color": "#6B3E8E"},
}

WORKS = [
    ("w03", "video", "https://x.com/Saudi_Geoparks/status/1912832563468546301",
     "من الصخور الساكنة إلى الكثبان المتحركة: جيوبارك شمال الرياض وسلمى", "السعودية جيوبارك · منصة X",
     "From still rocks to moving dunes: North Riyadh and Salma geoparks", "Saudi Geoparks · X"),
    ("w04", "video", "https://x.com/ncvcksa/status/1851939391935013209",
     "إنجاز جديد نحو مستهدفات مبادرة السعودية الخضراء في موسم التشجير الوطني 2024", "المركز الوطني لتنمية الغطاء النباتي · منصة X",
     "A new milestone toward the Saudi Green Initiative in the 2024 national planting season", "National Center for Vegetation Cover · X"),
    ("w05", "video", "https://x.com/ncvcksa/status/2090378315185954918",
     "الرقابة الذكية على أراضي الغطاء النباتي في منطقة الباحة", "المركز الوطني لتنمية الغطاء النباتي · منصة X",
     "Smart monitoring of vegetation land in Al-Baha region", "National Center for Vegetation Cover · X"),
    ("w06", "video", "https://x.com/ncvcksa/status/2081317657727426716",
     "جهود حماية غابات المانجروف في اليوم الدولي لصون نظامها البيئي", "المركز الوطني لتنمية الغطاء النباتي · منصة X",
     "Protecting mangrove forests on the International Day for their ecosystem", "National Center for Vegetation Cover · X"),
    ("w07", "video", "https://x.com/ncvcksa/status/2072628850467717380",
     "142 فرصة تنمية مستدامة بشراكات استثمارية في مواقع الغطاء النباتي", "المركز الوطني لتنمية الغطاء النباتي · منصة X",
     "142 sustainable development opportunities through investment partnerships", "National Center for Vegetation Cover · X"),
    ("w08", "news", "https://www.spa.gov.sa/N2547510",
     "إعادة تأهيل أول مليون هكتار من أراضي الغطاء النباتي.. إنجاز وطني يجسد التزام المملكة بالاستدامة البيئية", "وكالة الأنباء السعودية (واس)",
     "Rehabilitating the first million hectares of vegetation land, a national milestone", "Saudi Press Agency (SPA)"),
    ("w09", "news", "https://www.al-madina.com/article/1004180",
     "ضمن مذكرة تفاهم بين المملكة والكويت.. تنظيم سلسلة ورش متخصصة حول مكافحة التصحر واستعادة الأراضي", "صحيفة المدينة",
     "Saudi–Kuwaiti workshops on combating desertification and land restoration", "Al-Madina newspaper"),
    ("w10", "news", "https://www.alriyadh.com/2067258",
     "تقرير صحفي عن مبادرة السعودية الخضراء وجهود التشجير", "جريدة الرياض",
     "Press report on the Saudi Green Initiative and national planting efforts", "Al-Riyadh newspaper"),
    ("w11", "web", "https://ncvc.gov.sa/ar/opportunities/Pages/default.aspx",
     "الاستثمار في الغطاء النباتي.. قيمة اقتصادية وعوائد بيئية", "الموقع الرسمي للمركز الوطني لتنمية الغطاء النباتي",
     "Investing in vegetation cover: economic value and environmental returns", "NCVC official website"),
    ("w12", "social", "https://x.com/ncvcksa/status/2096531352963219547",
     "إطلاق سلسلة ورش عمل متخصصة بالتعاون مع الهيئة العامة للبيئة بدولة الكويت", "إنفوجرافيك · منصة X",
     "Launching specialised workshops with Kuwait's Environment Public Authority", "Infographic · X"),
    ("w13", "social", "https://x.com/ncvcksa/status/2089704583442346129",
     "تفعيل مذكرة تعاون مع جامعة الباحة في تنمية الغطاء النباتي ومكافحة التصحر", "تصميم ومحتوى · منصة X",
     "Activating a cooperation MoU with Al-Baha University", "Post design & copy · X"),
]

JOBS = [
    ("يوليو 2024 – سبتمبر 2026", "July 2024 – September 2026",
     "مشرف محتوى بإدارة الاتصال المؤسسي", "Content Supervisor, Corporate Communication",
     "المركز الوطني لتنمية الغطاء النباتي ومكافحة التصحر – وزارة البيئة والمياه والزراعة",
     "National Center for Vegetation Cover Development and Combating Desertification – Ministry of Environment, Water and Agriculture",
     ["صناعة وتحرير محتوى يتعلق بالمبادرات الوطنية في مجال البيئة ومكافحة التصحر.",
      "تغطية رسمية للدورة الـ16 لمؤتمر أطراف اتفاقية الأمم المتحدة لمكافحة التصحر (COP16).",
      "كتابة ومراجعة الخطابات والمراسلات الرسمية.",
      "إعداد وكتابة التقارير السنوية للمركز 2024 – 2025."],
     ["Creating and editing content on national environmental and anti-desertification initiatives.",
      "Official coverage of the 16th Conference of the Parties to the UN Convention to Combat Desertification (COP16).",
      "Writing and reviewing official speeches and correspondence.",
      "Preparing and writing the Center's annual reports for 2024–2025."]),
    ("2019 – 2022", "2019 – 2022",
     "محررة محتوى رقمي وشؤون خارجية", "Digital Content & Foreign Affairs Editor",
     "صحيفة وموقع الوطن السعودية", "Al-Watan Saudi newspaper and website",
     ["المشاركة في تأسيس التحول الرقمي للصحيفة.", "إنتاج وتحرير المحتوى الرقمي للملفات التفاعلية."],
     ["Contributed to establishing the newspaper's digital transformation.", "Produced and edited digital content for interactive features."]),
    ("2016 – 2020", "2016 – 2020", "باحثة إعلامية", "Media Researcher",
     "مركز القاهرة للدراسات الاستراتيجية", "Cairo Center for Strategic Studies", [], []),
    ("2015 – 2016", "2015 – 2016", "مراسلة ومحررة", "Correspondent & Editor",
     "قناة الغد، مكتب القاهرة", "Al Ghad TV, Cairo bureau",
     ["تغطية الشؤون العربية والدولية."], ["Covering Arab and international affairs."]),
    ("2013 – 2015", "2013 – 2015", "مراسلة ومحررة الشؤون الدبلوماسية", "Diplomatic Affairs Correspondent & Editor",
     "جريدة الدستور المصرية اليومية", "Al-Dostour daily newspaper (Egypt)",
     ["تغطية الشؤون الدبلوماسية المصرية وكل ما يتعلق بوزارة الخارجية، وإعداد تقارير إخبارية وتحليلية.",
      "إعداد صفحة أسبوعية متخصصة في الشأن الدبلوماسي.",
      "حوار مع السفير الفلسطيني في القاهرة عقب القرار الأمريكي بشأن القدس، وتقرير من السفارات المصرية في الخارج عن تصويت المصريين بالانتخابات الرئاسية."],
     ["Covering Egyptian diplomatic affairs and the Ministry of Foreign Affairs, with news and analytical reports.",
      "Produced a weekly page dedicated to diplomatic affairs.",
      "Interviewed the Palestinian ambassador in Cairo after the US decision on Jerusalem, and reported from Egyptian embassies abroad on expatriate voting in the presidential election."]),
    ("2012 – 2019", "2012 – 2019", "محررة نشرة إخبارية", "News Bulletin Editor",
     "قناة صدى البلد – قناة التحرير – قناة القاهرة والناس", "Sada El Balad TV – Al Tahrir TV – Al Kahera Wal Nas TV", [], []),
]

SKILLS_AR = ["الاتصال المؤسسي", "كتابة المحتوى الحكومي", "كتابة البيانات الصحفية", "صياغة الخطابات والمراسلات الرسمية",
             "كتابة الأخبار والتقارير", "التدقيق اللغوي", "تحرير المحتوى", "الأخبار العاجلة", "تحسين المحتوى لمحركات البحث SEO", "صناعة المحتوى الرقمي", "البحث والتحليل", "التغطية الإعلامية",
             "Script writing", "Content Strategy", "Storytelling", "AI Tools for Content Creation", "Microsoft 365", "Adobe Photoshop", "التصوير الفوتوغرافي"]
SKILLS_EN = ["Corporate communication", "Government content writing", "Press releases", "Official speeches & correspondence",
             "News & report writing", "Arabic proofreading", "Content editing", "Hard news reporting", "SEO content optimisation", "Digital content creation", "Research & analysis", "Media coverage",
             "Script writing", "Content strategy", "Storytelling", "AI tools for content creation", "Microsoft 365", "Adobe Photoshop", "Photography"]
INTERESTS_AR = ["الاتصال المؤسسي", "القنوات التلفزيونية", "الإعلام الرقمي", "العلاقات الدولية", "القضايا البيئية", "التنمية المستدامة", "الصحافة الرقمية"]
INTERESTS_EN = ["Corporate communication", "Television", "Digital media", "International relations", "Environmental issues", "Sustainable development", "Digital journalism"]

EDU = [
    ("بكالوريوس في الاقتصاد والعلوم السياسية", "جامعة القاهرة · 2011",
     "Bachelor of Economics and Political Science", "Cairo University · 2011"),
    ("دورة سياسات التغطية الإعلامية للعمل الدبلوماسي", "جامعة الدول العربية",
     "Media Coverage Policies for Diplomatic Work", "League of Arab States"),
    ("دورة الممارسة الصحفية وفق القانون الدولي الإنساني", "مكتب الأمم المتحدة في مصر",
     "Journalistic Practice under International Humanitarian Law", "United Nations Office in Egypt"),
    ("عضوية نقابة الصحفيين المصريين", "عضوية مهنية",
     "Member, Egyptian Journalists Syndicate", "Professional membership"),
]

T = {
 "ar": dict(
    lang="ar", dir="rtl", other="en.html", other_label="English", root="",
    title="ألفت الكحلي — كاتبة محتوى ومحررة صحفية وأخصائية اتصال مؤسسي",
    desc="ألفت أحمد الكحلي: كاتبة محتوى ومحررة صحفية وأخصائية اتصال مؤسسي بخبرة تزيد على 10 سنوات في غرف الأخبار والاتصال الحكومي. نماذج أعمال في سيناريو الفيديو والأخبار والصفحات التفاعلية والسوشال ميديا.",
    name="ألفت الكحلي", fullname="ألفت أحمد الكحلي",
    role="كاتبة محتوى · محررة صحفية · أخصائية اتصال مؤسسي",
    hero_kicker="الكلمة التي تصنع الأثر",
    hero_lead="أكتب محتوى يجمع بين دقة التحرير الصحفي وقوة الرسالة المؤسسية: سيناريوهات فيديو، وأخبار وتقارير، وصفحات تفاعلية، ومحتوى للمنصات الاجتماعية، لجهات حكومية ومؤسسات إعلامية.",
    cta_work="استعرض الأعمال", cta_contact="تواصل معي",
    nav=[("#work", "الأعمال"), ("#about", "نبذة"), ("#experience", "الخبرات"), ("#skills", "المهارات"), ("#contact", "تواصل")],
    stats=[("+10", "سنوات في غرف الأخبار والاتصال"), ("COP16", "تغطية رسمية لمؤتمر الأمم المتحدة"), ("4", "مجالات كتابة متخصصة"), ("+6", "مؤسسات إعلامية وحكومية")],
    work_kicker="نماذج أعمال", work_title="أعمال مختارة", work_lead="اضغط على أي عمل لاستعراضه على موقعه الأصلي.", all="الكل", view="مشاهدة العمل الأصلي",
    about_kicker="نبذة", about_title="محررة صحفية وكاتبة محتوى",
    about=["محررة صحفية وكاتبة محتوى، أمتلك خبرة مهنية تزيد على 10 أعوام في غرف الأخبار، اكتسبت خلالها خبرات متنوعة في الصحافة الرقمية، والتغطيات الدبلوماسية، وإعداد الأبحاث الاستراتيجية.",
           "أعمل في إدارات الاتصال المؤسسي لدى جهات حكومية، وأنتج محتوى احترافياً يجمع بين الدقة التحريرية والرسائل المؤسسية المؤثرة، والمواءمة مع الأهداف الاستراتيجية لتلك الجهات.",
           "أهتم بالشؤون السياسية العربية والأفريقية والخليجية والأوروبية، وأوظّف تحليل البيانات في دعم دقة المحتوى وعمق التقارير."],
    exp_kicker="المسيرة", exp_title="الخبرات العملية",
    skills_kicker="الأدوات", skills_title="المهارات والاهتمامات", skills_h="المهارات الاحترافية", interests_h="الاهتمامات المهنية",
    langs_h="اللغات", langs="العربية · الإنجليزية",
    edu_title="التعليم والدورات والعضويات",
    contact_kicker="تواصل", contact_title="لنعمل معاً", contact_lead="لمشاريع المحتوى والتحرير والاتصال المؤسسي، يسعدني تواصلك.",
    loc="الرياض، المملكة العربية السعودية",
    f_name="الاسم", f_email="البريد الإلكتروني", f_msg="رسالتك", f_send="إرسال", f_ok="تم الإرسال، شكراً لتواصلك.", f_err="تعذّر الإرسال، راسليني على البريد مباشرة.",
    f_subject="رسالة جديدة من موقع ألفت الكحلي",
    footer="جميع الحقوق محفوظة", skip="تخطَّ إلى المحتوى", menu="القائمة"),
 "en": dict(
    lang="en", dir="ltr", other="index.html", other_label="العربية", root="",
    title="Olfat Elkohly — Content Writer, Journalist & Corporate Communication Specialist",
    desc="Olfat Ahmed Elkohly: content writer, journalist and corporate communication specialist with 10+ years in newsrooms and government communication. Portfolio of video scripts, news reports, interactive pages and social media content.",
    name="Olfat Elkohly", fullname="Olfat Ahmed Elkohly",
    role="Content Writer · Journalist · Corporate Communication Specialist",
    hero_kicker="Words that make an impact",
    hero_lead="I write content that combines journalistic accuracy with a strong institutional message: video scripts, news and reports, interactive pages and social media content for government entities and media organisations.",
    cta_work="View my work", cta_contact="Get in touch",
    nav=[("#work", "Work"), ("#about", "About"), ("#experience", "Experience"), ("#skills", "Skills"), ("#contact", "Contact")],
    stats=[("10+", "years in newsrooms and communication"), ("COP16", "official coverage of the UN conference"), ("4", "specialised writing fields"), ("6+", "media and government organisations")],
    work_kicker="Portfolio", work_title="Selected work", work_lead="Click any piece to view it on its original site.", all="All", view="View original",
    about_kicker="About", about_title="Journalist and content writer",
    about=["Journalist and content writer with more than 10 years of experience in newsrooms, covering digital journalism, diplomatic affairs and strategic research.",
           "I work in corporate communication for government entities, producing professional content that combines editorial accuracy with clear institutional messages aligned with each organisation's strategic goals.",
           "My focus spans Arab, African, Gulf and European political affairs, and I use data analysis to keep content accurate and reports insightful."],
    exp_kicker="Career", exp_title="Experience",
    skills_kicker="Toolkit", skills_title="Skills & interests", skills_h="Professional skills", interests_h="Professional interests",
    langs_h="Languages", langs="Arabic · English",
    edu_title="Education, courses & memberships",
    contact_kicker="Contact", contact_title="Let's work together", contact_lead="For content, editorial and corporate communication projects, I would be glad to hear from you.",
    loc="Riyadh, Saudi Arabia",
    f_name="Name", f_email="Email", f_msg="Your message", f_send="Send", f_ok="Sent. Thank you for reaching out.", f_err="Could not send. Please email me directly.",
    f_subject="New message from Olfat Elkohly's website",
    footer="All rights reserved", skip="Skip to content", menu="Menu"),
}

# ----------------------------------------------------------------------------- extra content (v2)
CAT_DESC = {
    "video": ("نصوص فيديو تحوّل الأفكار والبيانات إلى محتوى مرئي مشوّق، بسرد سلس يخدم الرسالة والهدف من العمل.",
              "Video scripts that turn ideas and data into engaging visual content, with smooth storytelling that serves the message and goal."),
    "news": ("تغطية إخبارية بأسلوب صحفي دقيق، تلتزم ببنية الخبر المتعارف عليها ومعايير الوكالات الإخبارية الرسمية.",
             "News coverage in an accurate journalistic style that follows standard news structure and the standards of official news agencies."),
    "web": ("نصوص لواجهات وصفحات رقمية تفاعلية، تجمع بين الوضوح والإيجاز وقوة التأثير في الرسالة.",
            "Copy for interactive digital pages that combines clarity, brevity and a strong message."),
    "social": ("تغريدات ومنشورات وإنفوجرافيك موجزة، تلخّص الرسائل بأسلوب جذاب يناسب طبيعة منصات التواصل الاجتماعي.",
               "Concise posts, tweets and infographics that summarise messages in an engaging style suited to social platforms."),
}
CAT_ROLE = {
    "video": ("كتابة السيناريو والمحتوى", "Script & content writing"),
    "news": ("كتابة الخبر وتحريره", "News writing & editing"),
    "web": ("كتابة محتوى الصفحة", "Page copywriting"),
    "social": ("كتابة محتوى المنشور", "Post copywriting"),
}
ROLE_OVERRIDE = {"w12": ("محتوى الإنفوجرافيك", "Infographic content"), "w13": ("تصميم المنشور ومحتواه", "Post design & copy")}

HIGHLIGHTS = [
    ("COP16", "تغطية رسمية لمؤتمر الأمم المتحدة", "تغطية رسمية للدورة الـ16 لمؤتمر أطراف اتفاقية الأمم المتحدة لمكافحة التصحر.",
     "Official UN conference coverage", "Official coverage of the 16th Conference of the Parties to the UN Convention to Combat Desertification."),
    ("2024–2025", "التقارير السنوية", "إعداد وكتابة التقارير السنوية للمركز الوطني لتنمية الغطاء النباتي ومكافحة التصحر.",
     "Annual reports", "Preparing and writing the annual reports of the National Center for Vegetation Cover."),
    ("رقمي", "التحول الرقمي لصحيفة الوطن", "المشاركة في تأسيس التحول الرقمي للصحيفة، وإنتاج محتوى الملفات التفاعلية.",
     "Al-Watan's digital shift", "Contributed to establishing the newspaper's digital transformation and produced interactive features."),
    ("دبلوماسي", "التغطيات الدبلوماسية والدولية", "تغطية الشؤون الدبلوماسية المصرية والعربية والدولية، وإعداد تقارير إخبارية وتحليلية.",
     "Diplomatic coverage", "Covering Egyptian, Arab and international diplomatic affairs with news and analytical reports."),
]
HL_EN_BIG = {"رقمي": "Digital", "دبلوماسي": "Diplomacy"}

ORGS = [("المركز الوطني لتنمية الغطاء النباتي", "National Center for Vegetation Cover"),
        ("وزارة البيئة والمياه والزراعة", "Ministry of Environment, Water and Agriculture"),
        ("صحيفة الوطن السعودية", "Al-Watan (Saudi Arabia)"),
        ("مركز القاهرة للدراسات الاستراتيجية", "Cairo Center for Strategic Studies"),
        ("قناة الغد", "Al Ghad TV"), ("جريدة الدستور", "Al-Dostour"),
        ("قناة صدى البلد", "Sada El Balad TV"), ("قناة التحرير", "Al Tahrir TV"), ("قناة القاهرة والناس", "Al Kahera Wal Nas TV"),
        ("وكالة الأنباء السعودية (واس)", "Saudi Press Agency"), ("صحيفة المدينة", "Al-Madina"), ("جريدة الرياض", "Al-Riyadh")]

CV_FILE = "Olfat-Elkohly-CV.pdf"

T["ar"].update(
    roles=["كاتبة محتوى", "محررة صحفية", "أخصائية اتصال مؤسسي"],
    nav=[("#work", "الأعمال"), ("#about", "نبذة"), ("#highlights", "الإنجازات"), ("#experience", "الخبرات"), ("#skills", "المهارات"), ("#contact", "تواصل")],
    work_lead="اضغط على أي عمل لاستعراض تفاصيله داخل الموقع.", view="تفاصيل العمل",
    all_desc="مختارات من أعمال منشورة لجهات حكومية ووسائل إعلام سعودية: سيناريوهات فيديو، وأخبار وتقارير، وصفحات تفاعلية، ومحتوى للمنصات الاجتماعية.",
    outlets="نُشرت الأعمال عبر: منصة X · وكالة الأنباء السعودية · صحيفة المدينة · جريدة الرياض · الموقع الرسمي للمركز",
    hl_kicker="محطات بارزة", hl_title="أبرز الإنجازات",
    orgs_title="مؤسسات ومنصات في مسيرتي",
    cv="تحميل السيرة الذاتية", scroll="مرّر للأسفل", top="العودة للأعلى",
    home="الرئيسية", works="الأعمال", about_work="عن العمل", role_h="الدور", src_h="الجهة / المنصة", type_h="نوع العمل",
    original="مشاهدة على الموقع الأصلي", back="العودة إلى الأعمال", embed_h="المنشور الأصلي",
    embed_note="يُعرض المنشور من منصة X مباشرة، وقد يستغرق تحميله لحظات.", zoom="اضغط على الصورة لتكبيرها",
    prev="العمل السابق", next="العمل التالي", related="أعمال أخرى", cta_band="هل لديك مشروع محتوى؟", close="إغلاق",
)
T["en"].update(
    roles=["Content Writer", "Journalist", "Corporate Communication Specialist"],
    nav=[("#work", "Work"), ("#about", "About"), ("#highlights", "Highlights"), ("#experience", "Experience"), ("#skills", "Skills"), ("#contact", "Contact")],
    work_lead="Click any piece to see its details on this site.", view="View details",
    all_desc="Selected published work for government entities and Saudi media: video scripts, news and reports, interactive pages and social media content.",
    outlets="Published on: X · Saudi Press Agency · Al-Madina · Al-Riyadh · NCVC official website",
    hl_kicker="Milestones", hl_title="Highlights",
    orgs_title="Organisations and outlets in my career",
    cv="Download CV", scroll="Scroll", top="Back to top",
    home="Home", works="Work", about_work="About this piece", role_h="Role", src_h="Organisation / platform", type_h="Type",
    original="View on original site", back="Back to work", embed_h="Original post",
    embed_note="The post loads directly from X and may take a moment.", zoom="Click the image to enlarge",
    prev="Previous", next="Next", related="More work", cta_band="Have a content project?", close="Close",
)

def work_href(img, L):
    return ("work-" if L == "ar" else "en-work-") + img + ".html"

# ----------------------------------------------------------------------------- render helpers
def head(L, title, desc, canon, alt_ar, alt_en, ld=None):
    return f'''<!doctype html>
<html lang="{T[L]["lang"]}" dir="{T[L]["dir"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="ar" href="{alt_ar}">
<link rel="alternate" hreflang="en" href="{alt_en}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE_URL}/og-image.jpg">
<meta property="og:url" content="{canon}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1B3F3A">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@300;400;500;600;700&family=IBM+Plex+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
''' + (f'<script type="application/ld+json">{ld}</script>\n' if ld else '') + '</head>\n'

def chrome_top(L, other_href, home_prefix, solid=False):
    t = T[L]
    nav = "".join(f'<li><a href="{home_prefix}{h}">{e(x)}</a></li>' for h, x in t["nav"])
    home = "index.html" if L == "ar" else "en.html"
    return f'''<body{' class="sub-page"' if solid else ''}>
<div class="loader" aria-hidden="true"><div class="loader-in"><span class="loader-mark">OK</span><span class="loader-name">{e(t["name"])}</span><span class="loader-bar"><i></i></span></div></div>
<div class="progress" aria-hidden="true"><i></i></div>
<div class="cursor" aria-hidden="true"></div>
<a class="skip" href="#main">{e(t["skip"])}</a>
<header class="hdr{' is-solid is-fixed' if solid else ''}">
  <div class="wrap hdr-in">
    <a class="brand" href="{home}"><span class="mark">OK</span><span>{e(t["name"])}</span></a>
    <nav aria-label="{e(t["menu"])}"><ul class="nav">{nav}</ul></nav>
    <div class="hdr-act"><a class="li-btn" href="{LINKEDIN}" target="_blank" rel="noopener" aria-label="LinkedIn"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.06c.53-1 1.83-2.06 3.77-2.06 4.03 0 4.77 2.65 4.77 6.1V21h-4v-5.1c0-1.22-.02-2.78-1.7-2.78-1.7 0-1.96 1.33-1.96 2.7V21h-4z"/></svg></a><a class="lang" href="{other_href}">{e(t["other_label"])}</a>
    <button class="burger" aria-label="{e(t["menu"])}" aria-expanded="false"><span></span><span></span></button></div>
  </div>
</header>
'''

def chrome_bottom(L, extra_js=""):
    t = T[L]
    return f'''<footer class="ftr"><div class="wrap ftr-in"><span>© <span class="yr">2026</span> {e(t["fullname"])} · {e(t["footer"])}</span>
<a class="ftr-cv" href="{CV_FILE}" download>{e(t["cv"])} ↓</a></div></footer>
<button class="totop" aria-label="{e(t["top"])}"><svg viewBox="0 0 48 48" aria-hidden="true"><circle class="ring-bg" cx="24" cy="24" r="21"/><circle class="ring" cx="24" cy="24" r="21"/></svg><span aria-hidden="true">↑</span></button>
<script src="main.js" defer></script>{extra_js}
</body>
</html>
'''

def split_words(text):
    return " ".join(f'<span class="w"><span style="--i:{i}">{e(w)}</span></span>' for i, w in enumerate(text.split()))

ICONS = {
    "video": '<svg viewBox="0 0 24 24"><path d="M8 5.5v13l11-6.5z"/></svg>',
    "news": '<svg viewBox="0 0 24 24"><path d="M4 5h13v14H6a2 2 0 0 1-2-2zm13 4h3v8a2 2 0 0 1-2 2h-1M7 8h7M7 11h7M7 14h4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
    "web": '<svg viewBox="0 0 24 24"><path d="M3 5h18v11H3zM9 20h6M12 16v4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
    "social": '<svg viewBox="0 0 24 24"><path d="M4 5h16v10H9l-5 4zM9 9h6M9 12h3" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "all": '<svg viewBox="0 0 24 24"><path d="M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>',
}
SIZES = {"w03": "big", "w07": "wide", "w08": "tall", "w10": "wide", "w11": "wide", "w12": "wide", "w13": "wide"}

def work_card(item, L, cls="wk rv", n=None):
    img, cat, url, tar, sar, ten, sen = item
    ar = L == "ar"; t = T[L]; c = CATS[cat]
    title, src = (tar, sar) if ar else (ten, sen)
    size = SIZES.get(img, "") if n is not None else ""
    idx = f'<span class="wk-idx">{n:02d}</span>' if n is not None else ""
    play = f'<span class="wk-play" aria-hidden="true">{ICONS["video"]}</span>' if cat == "video" else ""
    return (f'<a class="{cls} {size}" data-cat="{cat}" href="{work_href(img, L)}" style="--c:{c["color"]}">'
            f'<figure class="wk-media"><img src="c{img[1:]}.webp" alt="" loading="lazy" style="view-transition-name:vt-{img}"></figure>'
            f'<span class="wk-shade" aria-hidden="true"></span><span class="glare" aria-hidden="true"></span>{idx}'
            f'<span class="wk-type">{ICONS[cat]}{e(c[L])}</span>{play}'
            f'<span class="wk-info"><h3>{e(title)}</h3><span class="wk-src">{e(src)}</span>'
            f'<span class="wk-more">{e(t["view"])} <span class="arr" aria-hidden="true">{"←" if ar else "→"}</span></span></span></a>')

# ----------------------------------------------------------------------------- home page
def page(L):
    t = T[L]; ar = L == "ar"
    stats = "".join(f'<div class="stat rv"><strong data-count="{e(a)}">{e(a)}</strong><span>{e(b)}</span></div>' for a, b in t["stats"])
    tabs = f'<button class="tab is-on" data-f="all" aria-pressed="true" data-desc="{e(t["all_desc"])}">{ICONS["all"]}{e(t["all"])} <b>{len(WORKS)}</b></button>' + "".join(
        f'<button class="tab" data-f="{k}" style="--c:{v["color"]}" aria-pressed="false" data-desc="{e(CAT_DESC[k][0 if ar else 1])}">{ICONS[k]}{e(v[L])} <b>{sum(1 for w in WORKS if w[1]==k)}</b></button>' for k, v in CATS.items())
    cards = "".join(work_card(w, L, n=i + 1) for i, w in enumerate(WORKS))
    jobs = []
    for yar, yen, rar, ren, oar, oen, bar, ben in JOBS:
        y, ro, org, bl = (yar, rar, oar, bar) if ar else (yen, ren, oen, ben)
        lis = "".join(f"<li>{e(b)}</li>" for b in bl)
        jobs.append(f'<li class="job rv"><span class="when">{e(y)}</span><div class="job-card"><h3>{e(ro)}</h3><p class="org">{e(org)}</p>'
                    + (f'<ul>{lis}</ul>' if lis else '') + '</div></li>')
    skills = "".join(f'<li style="--i:{i}">{e(s)}</li>' for i, s in enumerate(SKILLS_AR if ar else SKILLS_EN))
    ints = "".join(f'<li style="--i:{i}">{e(s)}</li>' for i, s in enumerate(INTERESTS_AR if ar else INTERESTS_EN))
    edu = "".join(f'<div class="edu-item rv"><strong>{e(a if ar else c)}</strong><span>{e(b if ar else d)}</span></div>' for a, b, c, d in EDU)
    about = "".join(f"<p>{e(p)}</p>" for p in t["about"])
    hls = "".join(
        f'<article class="hl rv" style="--i:{i}"><span class="hl-num">0{i+1}</span><strong class="hl-big">{e(big if ar else HL_EN_BIG.get(big, big))}</strong>'
        f'<h3>{e(har if ar else hen)}</h3><p>{e(dar if ar else den)}</p></article>'
        for i, (big, har, dar, hen, den) in enumerate(HIGHLIGHTS))
    org_items = "".join(f'<li><span class="dot"></span>{e(a if ar else b)}</li>' for a, b in ORGS)
    roles = "".join(f'<span class="rot-item{" is-on" if i==0 else ""}">{e(r)}</span>' for i, r in enumerate(t["roles"]))
    canon = SITE_URL + ("/" if ar else "/en.html")
    ld = json.dumps({"@context": "https://schema.org", "@type": "Person", "name": t["fullname"], "jobTitle": t["role"],
                     "email": "mailto:" + EMAIL, "address": t["loc"], "url": canon, "sameAs": [LINKEDIN]}, ensure_ascii=False)
    return head(L, t["title"], t["desc"], canon, SITE_URL + "/", SITE_URL + "/en.html", ld) + chrome_top(L, t["other"], "") + f'''<main id="main">
<section class="hero" id="top">
  <div class="hero-bg" aria-hidden="true">
    <div class="slide" style="background-image:url(hero-p05.webp)"></div>
    <div class="slide" style="background-image:url(hero-p03.webp)"></div>
    <div class="slide" style="background-image:url(hero-p07.webp)"></div>
  </div>
  <canvas class="particles" aria-hidden="true"></canvas>
  <div class="blob b1" aria-hidden="true"></div><div class="blob b2" aria-hidden="true"></div>
  <div class="wrap hero-in">
    <div class="hero-txt">
      <p class="kicker anim-up" style="--d:.1s">{e(t["hero_kicker"])}</p>
      <h1 class="split">{split_words(t["fullname"])}</h1>
      <p class="role anim-up" style="--d:.7s"><span class="rot" aria-label="{e(t["role"])}">{roles}</span></p>
      <p class="lead anim-up" style="--d:.9s">{e(t["hero_lead"])}</p>
      <div class="btns anim-up" style="--d:1.1s"><a class="btn mag" href="#work">{e(t["cta_work"])}</a><a class="btn ghost mag" href="#contact">{e(t["cta_contact"])}</a>
        <a class="btn ghost mag" href="{CV_FILE}" download>{e(t["cv"])} ↓</a></div>
    </div>
    <div class="portrait anim-zoom" style="--d:.5s"><div class="portrait-tilt"><img src="olfat.webp" alt="{e(t["fullname"])}" width="800" height="800"><span class="orbit"></span></div></div>
  </div>
  <a class="scroll-cue" href="#work" aria-label="{e(t["scroll"])}"><span class="mouse"><i></i></span><small>{e(t["scroll"])}</small></a>
</section>
<section class="stats"><div class="wrap stats-in">{stats}</div></section>
<section class="sec" id="work"><div class="wrap">
  <p class="kicker rv">{e(t["work_kicker"])}</p><h2 class="h-line rv">{e(t["work_title"])}</h2><p class="sec-lead rv">{e(t["work_lead"])}</p>
  <div class="wk-bar rv"><div class="tabs" role="toolbar"><span class="tab-ink" aria-hidden="true"></span>{tabs}</div>
    <p class="wk-desc" aria-live="polite">{e(t["all_desc"])}</p></div>
  <div class="bento">{cards}</div>
  <div class="wk-foot rv"><span>{e(t["outlets"])}</span><a class="btn mag" href="#contact">{e(t["cta_contact"])}</a></div>
</div></section>
<section class="orgs" aria-label="{e(t["orgs_title"])}"><p class="orgs-h">{e(t["orgs_title"])}</p>
  <div class="marquee"><ul class="mq-track">{org_items}{org_items.replace('<li>', '<li aria-hidden="true">')}</ul></div>
</section>
<section class="sec alt" id="about"><div class="wrap about">
  <div><p class="kicker rv">{e(t["about_kicker"])}</p><h2 class="h-line rv">{e(t["about_title"])}</h2>
    <div class="quote rv" aria-hidden="true">“</div></div>
  <div class="about-txt rv">{about}</div>
</div></section>
<section class="sec hls-sec" id="highlights"><div class="wrap">
  <p class="kicker rv">{e(t["hl_kicker"])}</p><h2 class="h-line rv">{e(t["hl_title"])}</h2>
  <div class="hls">{hls}</div>
</div></section>
<section class="sec alt" id="experience"><div class="wrap">
  <p class="kicker rv">{e(t["exp_kicker"])}</p><h2 class="h-line rv">{e(t["exp_title"])}</h2>
  <ol class="timeline"><span class="tl-fill" aria-hidden="true"></span>{"".join(jobs)}</ol>
</div></section>
<section class="sec" id="skills"><div class="wrap two">
  <div><p class="kicker rv">{e(t["skills_kicker"])}</p><h2 class="h-line rv">{e(t["skills_title"])}</h2>
    <h3 class="sub">{e(t["skills_h"])}</h3><ul class="chips pop">{skills}</ul>
    <h3 class="sub">{e(t["interests_h"])}</h3><ul class="chips soft pop">{ints}</ul>
    <h3 class="sub">{e(t["langs_h"])}</h3><p>{e(t["langs"])}</p></div>
  <div class="edu-box rv"><h2 class="edu-h">{e(t["edu_title"])}</h2>{edu}
    <a class="btn cv-btn mag" href="{CV_FILE}" download>{e(t["cv"])} ↓</a></div>
</div></section>
''' + contact_section(L) + '</main>\n' + chrome_bottom(L)

def contact_section(L):
    t = T[L]
    return f'''<section class="sec contact" id="contact"><canvas class="particles soft" aria-hidden="true"></canvas><div class="wrap two">
  <div><p class="kicker rv">{e(t["contact_kicker"])}</p><h2 class="rv">{e(t["contact_title"])}</h2><p class="sec-lead rv">{e(t["contact_lead"])}</p>
    <ul class="cinfo">
      <li class="rv"><span>✉</span><a href="mailto:{EMAIL}">{EMAIL}</a></li>
      <li class="rv"><span>☎</span><a href="tel:{PHONE_LINK}" dir="ltr">{PHONE}</a></li>
      <li class="rv"><span>in</span><a href="{LINKEDIN}" target="_blank" rel="noopener" dir="ltr">linkedin.com/in/olfat-elkohly</a></li>
      <li class="rv"><span>⌖</span>{e(t["loc"])}</li>
    </ul></div>
  <form class="cform rv" action="https://formsubmit.co/{EMAIL}" method="POST" data-ok="{e(t["f_ok"])}" data-err="{e(t["f_err"])}">
    <input type="hidden" name="_subject" value="{e(t["f_subject"])}"><input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false">
    <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
    <label>{e(t["f_name"])}<input name="name" required></label>
    <label>{e(t["f_email"])}<input type="email" name="email" required></label>
    <label>{e(t["f_msg"])}<textarea name="message" rows="5" required></textarea></label>
    <button class="btn mag" type="submit">{e(t["f_send"])}</button><p class="fstatus" role="status"></p>
  </form>
</div></section>
'''

# ----------------------------------------------------------------------------- work pages
def work_page(idx, L):
    t = T[L]; ar = L == "ar"
    img, cat, url, tar, sar, ten, sen = WORKS[idx]
    title, src = (tar, sar) if ar else (ten, sen)
    c = CATS[cat]
    role = ROLE_OVERRIDE.get(img, CAT_ROLE[cat])[0 if ar else 1]
    desc = CAT_DESC[cat][0 if ar else 1]
    prev_w, next_w = WORKS[idx - 1], WORKS[(idx + 1) % len(WORKS)]
    related = [w for w in WORKS if w[1] == cat and w[0] != img]
    related += [w for w in WORKS if w[1] != cat][: max(0, 3 - len(related))]
    related = related[:3]
    is_x = "x.com/" in url
    home = "index.html" if ar else "en.html"
    other = work_href(img, "en" if ar else "ar")
    embed = ""
    if is_x:
        embed = (f'<section class="embed rv"><h2 class="embed-h">{e(t["embed_h"])}</h2><p class="embed-note">{e(t["embed_note"])}</p>'
                 f'<blockquote class="twitter-tweet" data-lang="{L}" data-dnt="true" data-align="center"><a href="{e(url.replace("x.com", "twitter.com"))}">{e(title)}</a></blockquote></section>')
    pn = lambda w, lab, cls: (f'<a class="pn {cls}" href="{work_href(w[0], L)}" style="--c:{CATS[w[1]]["color"]}"><img src="{w[0]}.webp" alt="" loading="lazy">'
                              f'<span><small>{e(lab)}</small><b>{e(w[3] if ar else w[5])}</b></span></a>')
    canon = f"{SITE_URL}/{work_href(img, L)}"
    body = chrome_top(L, other, home, solid=True) + f'''<main id="main" class="work" style="--c:{c["color"]}">
<section class="w-hero">
  <div class="w-hero-bg" style="background-image:url({img}.webp)" aria-hidden="true"></div>
  <div class="wrap w-hero-in">
    <nav class="crumbs anim-up" style="--d:.05s" aria-label="breadcrumb"><a href="{home}">{e(t["home"])}</a><span>/</span><a href="{home}#work">{e(t["works"])}</a><span>/</span><span>{e(c[L])}</span></nav>
    <span class="chip anim-up" style="--d:.15s">{e(c[L])}</span>
    <h1 class="split">{split_words(title)}</h1>
    <dl class="meta anim-up" style="--d:.8s">
      <div><dt>{e(t["src_h"])}</dt><dd>{e(src)}</dd></div>
      <div><dt>{e(t["type_h"])}</dt><dd>{e(c[L])}</dd></div>
      <div><dt>{e(t["role_h"])}</dt><dd>{e(role)}</dd></div>
    </dl>
    <div class="btns anim-up" style="--d:1s"><a class="btn mag" href="{e(url)}" target="_blank" rel="noopener">{e(t["original"])} ↗</a>
      <a class="btn ghost dark mag" href="{home}#work">{e(t["back"])}</a></div>
  </div>
</section>
<section class="sec w-body"><div class="wrap w-grid">
  <figure class="w-shot anim-zoom" style="--d:.3s"><button class="zoom-btn" aria-label="{e(t["zoom"])}"><img src="{img}.webp" alt="{e(title)}" width="900" height="760" style="view-transition-name:vt-{img}"></button>
    <figcaption>{e(t["zoom"])}</figcaption></figure>
  <aside class="w-side">
    <div class="w-about rv"><h2>{e(t["about_work"])}</h2><p>{e(desc)}</p>
      <ul class="w-facts"><li><b>{e(t["src_h"])}</b><span>{e(src)}</span></li><li><b>{e(t["role_h"])}</b><span>{e(role)}</span></li></ul>
      <a class="link-arrow" href="{e(url)}" target="_blank" rel="noopener">{e(t["original"])} ↗</a></div>
    {embed}
  </aside>
</div></section>
<section class="pn-wrap"><div class="wrap pn-grid">{pn(prev_w, t["prev"], "prev")}{pn(next_w, t["next"], "next")}</div></section>
<section class="sec alt"><div class="wrap"><h2 class="h-line rv">{e(t["related"])}</h2>
  <div class="rel-grid">{"".join(work_card(w, L) for w in related)}</div></div></section>
<section class="cta-band"><div class="wrap cta-in"><h2 class="rv">{e(t["cta_band"])}</h2><a class="btn mag rv" href="{home}#contact">{e(t["cta_contact"])}</a></div></section>
</main>
<div class="lightbox" role="dialog" aria-modal="true" aria-label="{e(title)}" hidden><button class="lb-close" aria-label="{e(t["close"])}">×</button><img src="{img}.webp" alt="{e(title)}"></div>
''' + chrome_bottom(L, '\n<script async src="https://platform.twitter.com/widgets.js" charset="utf-8"></script>' if is_x else "")
    page_title = f'{title} — {t["name"]}'
    return head(L, page_title, f'{title}. {src}. {desc}', canon, f"{SITE_URL}/{work_href(img, 'ar')}", f"{SITE_URL}/{work_href(img, 'en')}") + body

if __name__ == "__main__":
    base = os.path.dirname(os.path.abspath(__file__))
    w = lambda n, s: open(os.path.join(base, n), "w", encoding="utf-8").write(s)
    w("index.html", page("ar")); w("en.html", page("en"))
    urls = ["/", "/en.html"]
    for i, it in enumerate(WORKS):
        for L in ("ar", "en"):
            w(work_href(it[0], L), work_page(i, L)); urls.append("/" + work_href(it[0], L))
    w("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
      + "".join(f"  <url><loc>{SITE_URL}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    w("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
    print("built", len(urls), "pages")
