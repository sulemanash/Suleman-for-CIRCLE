#!/usr/bin/env python3
"""Builds the CIRCLE website. Edit the text below, then run:  python3 tools/build.py
It writes one plain .html file per page into the project folder."""
import pathlib, re, struct
ROOT = pathlib.Path(__file__).resolve().parent.parent
WA = "https://wa.me/923141851055"

ALT = {
"stall":"Women entrepreneurs in CIRCLE caps arranging handmade products on a stall",
"classroom":"Women in a classroom working on laptops and phones",
"auditorium":"A large group of program participants gathered in an auditorium",
"handshake":"Sadaffe Abid shaking hands with a partner at an event",
"partners":"CIRCLE team members and partners standing in front of a CIRCLE backdrop",
"long-table":"Young women listening at a long table during a training session",
"wrp-trainer":"A trainer presenting to women seated around a conference table",
"wrp-day2":"Participants taking notes around a table on day two of training",
"shalamar-talk":"Sadaffe Abid in conversation with women at the Shalamar Hospital event",
"shalamar-audience":"Rows of women and men reading leaflets at the breast health event",
"shalamar-speaker":"A speaker at the microphone during the breast health event",
"shalamar-mou":"CIRCLE and Shalamar Hospital representatives shaking hands after signing",
"dap-group":"Digital Acceleration Program participants taking notes in class",
"dap-hall":"A full hall of women at a Digital Acceleration Program session",
"dap-phones":"Four women comparing their phones in front of a CIRCLE banner in Urdu",
"dap-mentor":"A mentor sketching a design idea for a woman entrepreneur",
"dap-audience":"Women listening during a Digital Acceleration Program class",
"gb-group":"Digital Literacy Program participants in Gilgit-Baltistan with mountains behind them",
"nano-circle":"Young women seated in a circle on a carpet around a laptop",
"dlp-three":"Three women holding phones and products in front of painted portraits",
"dlp-courtyard":"Women seated in a courtyard, one with a red CIRCLE bag",
"dlp-smiles":"Two women smiling and listening during a session",
"crafts":"Hand-painted boards and framed paintings on display at an exhibition stall",
"sbp-stage":"A woman presenting on stage at Pakistan Women Entrepreneurship Day 2024",
"sbp-award":"Sadaffe Abid receiving a plaque at Pakistan Women Entrepreneurship Day",
"she-loves-tech":"Founders and guests holding prize cheques at She Loves Tech Pakistan 2024",
"gb-yard":"Women gathered in a yard for a CIRCLE community activity",
"team":"CIRCLE team and guests outside a red brick building",
"aurora":"A speaker at an Aurora Tech Award session held with CIRCLE",
"wfw-award":"Sadaffe Abid receiving a L’Oréal Paris Women for Worth trophy on stage",
"wfw-stage":"Women for Worth recipients and hosts on stage, with Sadaffe Abid on the right",
"gb-wwf":"Sadaffe Abid with WWF-Pakistan colleagues outside their office",
"gb-office":"A meeting in a government office in Gilgit-Baltistan",
"gb-pnd":"Sadaffe Abid meeting an official in Gilgit-Baltistan",
"gb-desk":"Sadaffe Abid in discussion across a desk in Gilgit-Baltistan",
"gb-roundtable":"Guests along both sides of a long table at the Gilgit roundtable",
"gb-serena":"Everyone who joined the Gilgit roundtable, standing together",
"gb-official":"Sadaffe Abid speaking beside another guest at the roundtable",
"sadaffe":"Sadaffe Abid, founder and CEO of CIRCLE, speaking at a table",
"lawn":"Participants and team on a lawn with hills behind",
"brag":"A trainer teaching a session titled Standing out without the brag",
"retreat":"The CIRCLE team in life vests on a team retreat",
"hall":"A long line of women standing together outdoors with raised arms",
"hall-speaker":"A speaker in a red jacket addressing a hall of women",
"wrp-university":"A Work Readiness Program orientation at a university",
"audience":"Rows of women listening in a hall",
"baji-hands":"Hands holding a phone with a Baji chat open, beside a laptop",
"baji-chat":"Hands holding a phone with a Baji WhatsApp chat on screen",
"baji":"Illustration of CIRCLE Baji, a smiling woman in a teal shawl",
"baji-logo":"CIRCLE Baji logo","logo":"CIRCLE","logo-white":"CIRCLE",
}
used=set()
def size(n):
    b=(ROOT/"images"/f"{n}.webp").read_bytes()[:40]
    if b[12:16]==b"VP8X": return 1+int.from_bytes(b[24:27],"little"),1+int.from_bytes(b[27:30],"little")
    if b[12:16]==b"VP8L":
        v=int.from_bytes(b[21:25],"little"); return (v&0x3fff)+1,((v>>14)&0x3fff)+1
    w,h=struct.unpack("<HH",b[26:30]); return w&0x3fff,h&0x3fff
def img(n,cls="",sizes="(max-width:820px) 100vw, 50vw",eager=False,pos=""):
    used.add(n); w,h=size(n)
    small=ROOT/"images"/f"{n}-s.webp"
    ss=""
    if small.exists() and w>760: ss=f' srcset="images/{n}-s.webp 760w, images/{n}.webp {w}w" sizes="{sizes}"'; used.add(n+"-s")
    return (f'<img src="images/{n}.webp"{ss} width="{w}" height="{h}" alt="{ALT[n]}"'+(f' class="{cls}"' if cls else "")
        +(f' style="object-position:{pos}"' if pos else "")+(' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"')+">")
def fig(n,cap="",cls="leaf",pos=""): return f'<figure class="{cls}">{img(n,pos=pos)}'+(f"<figcaption>{cap}</figcaption>" if cap else "")+"</figure>"
def btn(t,h,line=False): return f'<a class="btn{" line" if line else ""}" href="{h}">{t}</a>'
def figs(items): return '<div class="figs">'+"".join(f'<div><div class="num">{a}</div><p>{b}</p></div>' for a,b in items)+"</div>"
def band(inner,cls=""): return f'<section class="band {cls}"><div class="wrap">{inner}</div></section>'
def head(h,p=""): return f'<div class="head"><h2>{h}</h2>'+(f'<p class="lead">{p}</p>' if p else "")+"</div>"
def two(a,b,cls=""): return f'<div class="two {cls}"><div>{a}</div><div>{b}</div></div>'
def ba(rows,mx=100,l=("Before","After")):
    o='<div class="ba">'
    for label,a,b,u in rows:
        f=lambda v:(f"PKR {v:,.0f}" if u=="PKR" else f"{v:g}{u}"); m=mx if u!="PKR" else 40000
        o+=f'<div><p>{label}</p><div class="bar"><span>{l[0]}</span><i style="--v:{a/m:.3f}">{f(a)}</i></div><div class="bar a"><span>{l[1]}</span><i style="--v:{b/m:.3f}">{f(b)}</i></div></div>'
    return o+"</div>"
def hbars(rows):
    m=max(v for _,v in rows)
    return '<div class="hb">'+"".join(f'<div class="bar a"><span>{n}</span><i style="--v:{v/m:.3f}">{v:,}</i></div>' for n,v in rows)+"</div>"
def quote(t,who,cls=""): return f'<blockquote class="{cls}"><p>“{t}”</p><footer>{who}</footer></blockquote>'
def quotes(q): return '<div class="quotes">'+"".join(quote(*x) for x in q)+"</div>"
def steps(s): return '<ol class="steps">'+"".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a,b in s)+"</ol>"
def rows(r): return '<div class="rows">'+"".join(f"<div><h3>{a}</h3><div>{b}</div></div>" for a,b in r)+"</div>"
def wall(*p): return '<div class="wall">'+"".join(img(n,c,"(max-width:640px) 50vw, 60vw") for n,c in p)+"</div>"
def hero(title,lead,pic,acts="",abbr="",pos=""):
    return (f'<section class="ph"><div>'+(f'<p class="abbr">{abbr}</p>' if abbr else "")+f'<h1>{title}</h1><p class="lead">{lead}</p>'
      +(f'<div class="acts">{acts}</div>' if acts else "")+f'</div>{img(pic,eager=True,pos=pos)}</section>')
def note(t): return f'<p class="note">{t}</p>'

PROG=[
("dlp","Digital Literacy Program","DLP","classroom","Women who already run a business learn to price, market and sell online, then keep learning with Baji."),
("wrp","Work Readiness Program","WRP","wrp-trainer","Graduates and students move from the classroom to a paid internship and a first job."),
("da","Digital Awareness Program","DA","dlp-courtyard","First steps online: mobile wallets, safety, maps and health apps, taught face to face."),
("dap","Digital Acceleration Program","DAP","dap-phones","Four days of hands-on training for women running micro-enterprises in Punjab."),
("nano","Nano Influencer Program","Nano","nano-circle","Women turn their own voice and small, loyal audiences into paid creative work."),
("datacamp","DataCamp fellowship","","brag","CIRCLE Data Fellows learn, certify, build a project and present it."),
("coursera","Coursera fellowship","","long-table","Professional certificates from world universities and companies, through a CIRCLE license."),
("health","Women’s health","","shalamar-audience","Breast and maternal health journeys on WhatsApp, in the language women use at home."),
]
def progs(): return '<div class="progs">'+"".join(f'<a href="{s}.html">{img(p,sizes="(max-width:820px) 50vw, 40vw")}<h3>{t}</h3><p>{d}</p></a>' for s,t,_,p,d in PROG)+"</div>"
SUPPORT=["Gates Foundation","Fondation CHANEL","L’Oréal","UN Women","State Bank of Pakistan","Unilever","Trade Development Authority of Pakistan","TEVTA Punjab","BAT","Engro","Shalamar Hospital","Turn.io","Google for Nonprofits","AWS","Canva","Coursera","DataCamp"]
def names(l): return '<ul class="name-list">'+"".join(f"<li>{x}</li>" for x in l)+"</ul>"
def cta(h="There is always room for one more.",p="Learn with us, hire with us, fund with us, or give an hour of what you know.",acts=None):
    a=acts or btn("Get involved","get-involved.html")+btn("Chat with CIRCLE Baji",WA,True)
    return f'<section class="band on-red"><div class="wrap"><h2>{h}</h2><p class="lead" style="margin-top:1.2rem">{p}</p><div class="acts">{a}</div></div></section>'
def join(topic): return btn("Ask about joining",f"contact.html?topic={topic}")+btn("Chat with CIRCLE Baji",WA,True)

NEWS=[
("women-for-worth","December 2026","Sadaffe Abid joins the Women for Worth jury","wfw-award",
 "<p>L’Oréal Paris brought Women for Worth to Pakistan for the first time in 2026. Our founder and CEO, Sadaffe Abid, served on the inaugural Technology jury alongside Jehan Ara, Prof. Dr. Iram Anjum, Fiza Farhan and Ben (Qian) Yi.</p><p>The program celebrates women whose work changes the communities around them, a purpose we share every day.</p>"),
("wrp-chanel","December 2026","The Work Readiness Program marks three years with Fondation CHANEL","hall-speaker",
 "<p>The Work Readiness Program closed its three-year partnership with Fondation CHANEL. The model links a short, intense course to paid internships, mentors and real vacancies.</p><p><a href='wrp.html'>See what graduates have gone on to do</a></p>"),
("gilgit-baltistan","November 2026","One table, many voices, one region: CIRCLE in Gilgit-Baltistan","gb-serena",
 "<p>We hosted a roundtable at the Serena Hotel in Gilgit with government, development partners and women who run businesses across the region. During the visit Sadaffe Abid also met the Planning &amp; Development Department, the IT Department, WWF-Pakistan and UNDP.</p><p>Women in Gilgit-Baltistan are among our most determined learners: 1,920 graduated from the Digital Literacy Program between January 2025 and March 2026.</p>"),
("shalamar","October 2026","CIRCLE and Shalamar Hospital join hands on breast health","shalamar-mou",
 "<p>We signed a partnership with Shalamar Hospital in Lahore to bring reliable breast health information closer to women, through community sessions and CIRCLE Baji on WhatsApp.</p><p><a href='health.html'>Read about our health work</a></p>"),
]
def newslist(k=4): return '<div class="news">'+"".join(f'<a href="news.html#{i}">{img(p,sizes="(max-width:700px) 100vw, 33vw")}<p class="date">{d}</p><h3>{t}</h3></a>' for i,d,t,p,_ in NEWS[:k])+"</div>"

P={}
rings="".join(f'<circle cx="200" cy="200" r="{136+i*6.1:.1f}" pathLength="1" style="--i:{i}"/>' for i in range(11))
CHAT='''<div class="phone"><header>'''+"{b}"+'''<span>CIRCLE Baji</span></header><div>
<p class="me" lang="ur-Latn">Baji, main apni cheezon ki price kaise rakhoon?</p>
<p lang="ur-Latn">Assalam-o-Alaikum! 🌸 Bohat acha sawal. Pehle teen cheezein likhein: material, aap ka waqt, aur delivery.</p>
<p class="me" lang="ur-Latn">Material 400, waqt 2 ghante, delivery 150</p>
<p lang="ur-Latn">Shabash! Ab apne waqt ki qeemat jama karein, phir apna munafa. Chalein, mil kar hisaab lagatay hain.</p></div></div>'''
def chat(): return CHAT.replace("{b}",img("baji"))
CHATCAP='<p class="note" style="text-align:center;margin-inline:auto">An example chat in Roman Urdu: a seller asks Baji how to price her products.</p>'

P["index"]=("CIRCLE Women Association","CIRCLE trains women across Pakistan in digital, business and work skills, face to face and on WhatsApp with CIRCLE Baji.",
f'''<section class="hero on-red"><div class="wrap"><div><h1>It starts with one woman. Then she reaches back for another.</h1>
<p class="lead">CIRCLE helps women across Pakistan learn digital skills, grow a business, find paid work and look after their health.</p>
<div class="acts">{btn("Chat with CIRCLE Baji",WA)}{btn("See our programs","programs.html",True)}</div></div>
<div class="orb">{img("stall",eager=True,sizes="(max-width:820px) 80vw, 36vw")}<svg viewBox="0 0 400 400" aria-hidden="true">{rings}</svg></div></div></section>'''
+band('<h2 class="say">35,000+ women trained face to face. 170,000+ learning with Baji on WhatsApp. 92 cities, 50+ partners, and a goal of one million women by 2030.</h2><p style="margin-top:2rem"><a href="impact.html">See the impact in detail</a></p>')
+band(wall(("gb-group","w"),("dlp-three","s"),("classroom",""),("dap-mentor",""),("dlp-smiles",""),("auditorium","h"),("partners","h")),"plain")
+band(head("Eight ways into the circle","Some women come for their first mobile wallet. Others come to grow a business that already feeds a family. Each program meets her where she is.")+progs(),"grey")
+f'<div class="baji">'+band(two(f'<h2>Baji is awake when the class is over</h2><p class="lead">CIRCLE Baji is Pakistan’s first AI-enabled WhatsApp learning chatbot for women. She talks like an older sister, in Urdu, on the phone a woman already has.</p><p>Women ask her about pricing, mobile wallets, safety online and their health, at midnight if that is when the house is quiet.</p><div class="acts">{btn("Chat with CIRCLE Baji",WA)}{btn("Meet Baji","baji.html",True)}</div>',chat()+CHATCAP.replace('note"','note" ')),"on-red pur")+'</div>'
+band(two(f'<h2>What changes after four days of training</h2><p class="lead">We asked women in the Digital Awareness Program the same questions before and after. Six in ten did not use a mobile wallet when they joined.</p><p><a href="da.html">About the Digital Awareness Program</a></p>',
 ba([("Uses a mobile wallet",39.9,94.7,"%"),("Feels highly safe online",5.2,63.7,"%"),("Has a Facebook account",44.9,90.7,"%")])+note("7,768 women in seven districts of Punjab and Khyber Pakhtunkhwa. Self-reported before and after training."),"t").replace("after four days of training","after training"))
+band('<h2 style="margin-bottom:clamp(32px,4vw,56px)">In their words</h2>'+quotes([
 ("Before Baji, I was invisible. Now, I’m finally showing the world what I can do.","<b>Mahnoor</b>, 22, Bahawalpur"),
 ("The DLP training helped me master product photography and video editing, and collaborating with CIRCLE boosted my business visibility on Instagram.","<b>Sadaf Suhail</b>, 37, Multan"),
 ("As a single mother, CIRCLE helped me build a career from home. Today, I create content for brands and earn with confidence.","<b>Huma Rafiq</b>, 35, Karachi")]),"grey")
+band(head("News")+newslist(3))
+band('<h2 style="margin-bottom:2rem">Women grow faster with friends like these</h2>'+names(SUPPORT),"plain")
+cta())

TIME=[("2016","An idea takes shape at Sadaffe’s dining table in Karachi"),("2017","She Loves Tech Pakistan and the ELEVATE program launch"),("2018","Tech Karo pilot begins. ELEVATE expands and mobilizes CEOs"),("2019","Tech Karo goes to Lyari. We travel by train from Karachi to Lahore, Islamabad and Abbottabad"),("2020","Recognized by Microsoft for Startups. DLP pilot with UN Women. CIRCLE moves to Lahore"),("2021","From 60 to 300+ businesswomen"),("2022","5,000 women trained under the L’Oréal Fund. Digital Acceleration Program begins. Tech Hub opens in Rahim Yar Khan"),("2023","Collaboration with the Gates Foundation to reach 10,000 women. Nano Influencer Academy launches"),("2024","Work Readiness Program pilot. Eight years of She Loves Tech. First version of the Baji chatbot"),("2025","30,000+ women trained to date, and CIRCLE Baji grows across Pakistan"),("2026","170,000+ women on Baji. Breast health partnership with Shalamar Hospital")]
P["about"]=("About CIRCLE","CIRCLE is a women-led, tech-enabled non-profit expanding women’s economic opportunity in Pakistan.",
hero("Women leading, women learning, women earning","CIRCLE is a women-led, tech-enabled non-profit in Pakistan. We expand women’s economic opportunity through AI-enabled solutions for skills and health.","dlp-three",btn("Partner with us","contact.html?topic=partner"))
+band(two('<h2>How a circle grows</h2><p class="lead">It starts with one woman. She learns something new, earns something of her own, and finds her voice at the table.</p><p>Then she reaches back and takes another woman’s hand. A sister, a neighbor, a daughter. That is how a circle grows, from a classroom in Multan to a village school in Skardu.</p><p>Our goal is to reach one million women by 2030.</p>',fig("lawn","Participants and team together in the hills.")))
+f'<section class="band on-red" style="text-align:center"><div class="wrap"><p class="urdu" lang="ur">خود مختار خواتین، خود مختار پاکستان</p><p class="lead" style="margin:1rem auto 0">Self-reliant women, a self-reliant Pakistan</p></div></section>'
+band(two(fig("sadaffe","Sadaffe Abid at the Gilgit roundtable, November 2026.","leaf2"),'<h2>Sadaffe Abid, founder and CEO</h2>'+quote("When women grow, we all win.","<b>Sadaffe Abid</b>","bigq")+'<p style="margin-top:1.6rem">Sadaffe started CIRCLE after leading Kashf Foundation as its COO and then CEO. She studied at INSEAD, and her work building CIRCLE is a teaching case in <a href="https://www.sbs.ox.ac.uk/research/centres-and-initiatives/oxford-said-entrepreneurship-centre/inspiring-female-founders">Inspiring Female Founders</a> at Saïd Business School, University of Oxford.</p>'))
+band('<h2 style="margin-bottom:2.4rem">Our journey</h2><ol class="time">'+"".join(f'<li><span class="num">{y}</span><span>{t}</span></li>' for y,t in TIME)+"</ol>","black")
+band(two('<h2>What we hold ourselves to</h2>','<p class="lead">Transparency, accountability, ownership, integrity and mutual respect. They guide how we teach, how we use data and how we spend every rupee.</p><p>CIRCLE is certified by the Pakistan Centre for Philanthropy.</p>',"t"))
+band(wall(("team","w"),("aurora","s"),("retreat",""),("sbp-award",""),("handshake","")),"plain")
+cta("Work with us","We welcome partners who want to reach women with skills, jobs and health information that last.",btn("Partner with us","contact.html?topic=partner")))

P["programs"]=("Programs","Eight CIRCLE programs in digital skills, business, employment, creative work, data and health.",
hero("Pick the door that fits","Every program is free of jargon and built around a woman’s real day: her phone, her hours, her goals.","dap-mentor",btn("Ask about joining","contact.html?topic=join"))
+band(progs())
+band(head("How the programs fit together","Classroom learning gives women confidence and company. Baji keeps the learning going after class.")+steps([("Meet","We work with local partners, universities and employers to reach women near home."),("Train","Practical sessions in Urdu, using the phone each woman already owns."),("Practice","Baji answers questions and shares short lessons on WhatsApp."),("Earn","Exhibitions, internships, brand work and mentors turn skills into income.")]),"grey")
+cta())

P["dlp"]=("Digital Literacy Program","DLP helps women business owners price, market and sell online.",
hero("Digital Literacy Program","For women who already run a business and want it to grow. In class we work on costing, pricing and selling online. Afterwards, Baji keeps going with her on WhatsApp.","classroom",join("dlp"),"DLP")
+band(figs([("11,173","women graduated, January 2025 to July 2026"),("90%","of women who enrolled finished"),("40","districts across Pakistan"),("4,206","graduates linked to a market or buyer")])+note("With support from the Gates Foundation."))
+band(two('<h2>Money in her own hands</h2><p class="lead">We followed up with graduates and compared their business before and after the program.</p><p>Average monthly revenue rose 43%, and digital sales grew even faster. The average number of clients went from 13.6 to 21.3.</p>',
 ba([("Average monthly revenue",25393,36255,"PKR"),("Average monthly digital revenue",13977,25507,"PKR"),("Average monthly profit",11504,16676,"PKR")])+note("Graduates who answered both before and after: revenue 724, digital revenue 295, profit 706, clients 714. Program data to March 2026."),"t"),"grey")
+band(two(fig("stall","Women entrepreneurs selling at a CIRCLE exhibition."),'<h2>From stall to sale</h2><p class="lead">202 market events have brought in PKR 18.9 million for the women who took part.</p><p>Most graduates work in clothing (36%), beauty (21%), art and craft (15%) or food (11%). Almost half are between 22 and 25 years old.</p>'))
+band(two('<h2>What she learns</h2><ul><li>Costing a product and setting a price that pays her</li><li>Taking good photos and making designs in Canva</li><li>Marketing on WhatsApp, Facebook and Instagram</li><li>Getting paid through mobile wallets</li><li>Using ChatGPT for captions, ideas and replies</li><li>Staying safe online</li></ul>',
 ba([("Handles customers well",75,89,"%"),("Tracks her expenses",71,88,"%"),("Understands her profit",37,60,"%"),("Markets her business",72,86,"%")])+note("6,316 women assessed before and after training."),"t"),"plain")
+band(two('<h2>Where graduates live</h2><p class="lead">Classes run close to home, from Central Punjab to the valleys of Hunza and Skardu.</p>'+note("8,020 graduates, January 2025 to March 2026."),hbars([("Punjab",4259),("Gilgit-Baltistan",1920),("Balochistan",1064),("Khyber Pakhtunkhwa",677),("Sindh",100)]),"t"),"grey")
+band(two(quote("After the training I started using social media platforms. Now my business is stable… and I feel happy and confident.","<b>Shabana Kanwal</b>, DLP graduate","bigq"),fig("gb-group","DLP participants in Gilgit-Baltistan.","leaf2")))
+band(head("Businesses to watch in Gilgit-Baltistan","Women-led businesses from Shimshal, Hunza and Skardu, in their owners’ words.")+rows([
 ("Karim & Parveen General Store & Northern Crafts and Embroidery".replace("&","&amp;"),"<p>Haji Parveen and Ambreen, Shimshal</p><p>“I plan to train local women to help complete bulk orders.”</p>"),
 ("Koresar Seabuckthorn Dried Berries","<p>Gul Jahan, Shimshal</p><p>“I plan to expand by selling in local shops and nearby hotels.”</p>"),
 ("Humaira’s Art and Craft Center","<p>Humaira, Skardu</p><p>“Alhamdulillah, I have opened my crochet, sketching and training center.”</p>"),
 ("Craftedcorner","<p>Anila Batool, Skardu</p><p>“I will expand my shop into a small factory in the future.”</p>"),
 ("Sahara reusable period pads","<p>Motiya, Skardu</p><p>“I aim to increase production to around 400–500 pads per month.”</p>"),
 ("Sifat Guest House","<p>Fazila, Shimshal</p>"),("Apricot Beauty Salon","<p>Faryal, Aliabad, Hunza</p>"),("Trout Fish Farm","<p>Shakeela, Skardu</p>")]),"plain")
+band(wall(("dlp-three",""),("crafts",""),("dlp-smiles","")),"plain")
+band('<h2>Earlier: 5,042 graduates with L’Oréal</h2><p class="lead" style="margin-top:1.1rem">Between April and November 2022, 175 cohorts of the Digital Literacy Program ran with L’Oréal’s support. 4,772 women got a digital wallet and 4,610 set up WhatsApp Business.</p>',"grey")
+cta("Run a DLP class in your district","We work with local organizations, employers and donors to open new cohorts.",btn("Partner with us","contact.html?topic=partner")))

P["wrp"]=("Work Readiness Program","WRP links young women to paid internships and first jobs in Pakistan.",
hero("Work Readiness Program","A degree opens one door. WRP opens the next: a short, intense course, then a paid internship with an employer who is ready to hire women.","wrp-trainer",join("wrp"),"WRP")
+band(figs([("744","graduates since the program began"),("508","placed in internships (68%)"),("354","moved into jobs (48%)"),("45+","employers and hosts")])+note("Program totals, 2023 to 2026."))
+band(head("From campus to payslip")+steps([("Family orientation","Parents and siblings meet the team, because work is a family decision."),("Three-day course","CVs, interviews, LinkedIn, communication and money, taught in person, online and with Baji."),("Paid internship","We match her with an employer that has agreed to host and pay."),("Mentors and licenses","Coursera and DataCamp access and a mentor help her keep moving.")]),"grey")
+band(two(fig("wrp-day2","Day two of the course.","leaf"),'<h2>A recent class</h2><p class="lead">Between May 2025 and May 2026, 480 women joined 12 cohorts in eight cities, and 301 have graduated so far.</p><p>Their average age is 22.6. Nine in ten were not working when they joined, and only 1% had taken any work readiness training before.</p>'))
+band(two('<h2>Where they joined from</h2><p class="lead">We run cohorts with Women University Multan, Shaheed Benazir Bhutto Women University Peshawar, COMSATS Lahore, University of the Punjab, University of Home Economics, Minhaj University and Lahore College for Women University.</p>'+note("Main cities, May 2025 to May 2026."),hbars([("Lahore",209),("Multan",96),("Peshawar",50),("Gilgit-Baltistan",39),("Karachi",15)]),"t"),"plain")
+band(quotes([("CIRCLE gave me more than my first paid internship at Meezan Bank — it gave me the confidence to believe in myself and take my first real step toward my future.","<b>Sana Fatima</b>, 23, Meezan Bank"),("Every step, every struggle, and every learning experience shaped me into who I am today.","<b>Farwa Hussain</b>, IT Officer, Faysal Bank, Karachi"),("WRP gave me greater clarity, confidence, and motivation to pursue future opportunities with purpose.","<b>Saira Fatima</b>, 20, Gilgit")]),"on-red")
+band(wall(("audience","h"),("wrp-university","h"),("long-table",""),("auditorium",""),("brag","")))
+band('<h2 style="margin-bottom:1.6rem">Employers and partners</h2>'+names(["Fondation CHANEL","Faysal Bank","Meezan Bank","U Bank","Sapphire","Solochoicez"]),"plain")
+cta("Host an intern","Tell us the role. We will introduce you to trained women who are ready to start.",btn("Hire with us","contact.html?topic=employer")))

P["da"]=("Digital Awareness Program","DA teaches first digital skills: wallets, safety, maps and health apps.",
hero("Digital Awareness Program","For women taking their first steps online. She learns to send money, stay safe, find her way on a map and reach a doctor, all from her own phone.","dlp-courtyard",join("da"),"DA",pos="50% 40%")
+band(figs([("7,768","women took part"),("97.6%","graduated"),("7","districts in Punjab and Khyber Pakhtunkhwa"),("533","Community Champions now teach others")]))
+band(two('<h2>Before and after</h2><p class="lead">6,962 women now use JazzCash or Easypaisa.</p><p>Women with the least schooling gained the most on our knowledge test, up by more than eight points out of 15.</p>',
 ba([("Uses a mobile wallet",39.9,94.7,"%"),("Feels highly safe online",5.2,63.7,"%"),("Has a Facebook account",44.9,90.7,"%")])+note("Self-reported by participants before and after training."),"t"),"grey")
+band(head("Skills for an ordinary Tuesday")+rows([("Money","<p>Opening and using a mobile wallet to pay bills, send money and save.</p>"),("Safety","<p>Privacy settings, spotting fraud, and the Punjab Women Safety App. 97.6% were trained on the app and 96.4% use it.</p>"),("Getting around","<p>Google Maps, so she can travel on her own terms. 5,860 women now use it to find their way.</p>"),("Health","<p>Finding and booking a doctor through the Marham app.</p>")]))
+band(two(fig("gb-yard","A community activity led by CIRCLE.","leaf2"),'<h2>Some start a business</h2><p class="lead">When we followed up with 1,032 women, 217 had a business of their own. That is 21%, up from 5.8% before training.</p><p>Districts include Rahim Yar Khan, Faisalabad and Chitral, with sessions in the Kalash valleys.</p>'),"plain")
+cta("Bring digital awareness to your community","Our Community Champions and partners open new sessions district by district.",btn("Partner with us","contact.html?topic=partner")))

P["dap"]=("Digital Acceleration Program","DAP is four days of training for women-led micro-enterprises in Punjab.",
hero("Digital Acceleration Program","Four days of hands-on training for women aged 18 to 40 who run micro-enterprises. She leaves with a product catalogue, a plan and new customers in reach.","dap-phones",join("dap"),"DAP",pos="50% 62%")
+band(figs([("61","women entrepreneurs in the latest phase"),("56","digital catalogues built in class"),("4","cohorts: Multan, Sargodha, Khanewal and Rajanpur"),("101","jobs in their businesses: 40 full-time, 61 part-time")])+note("With support from BAT."))
+band(two('<h2>Four days, one business</h2><p class="lead">Each woman works on her own business from the first morning.</p><ul><li>Photographing products and writing listings</li><li>Building a WhatsApp Business catalogue</li><li>Setting prices and tracking costs</li><li>Reaching customers on social media</li><li>One-to-one time with a mentor</li></ul>',fig("dap-mentor","A mentor works through a design with a participant.")),"grey")
+band(wall(("dap-hall","w"),("dap-group","s"),("dap-audience","h"),("crafts","h")))
+cta("Help the next cohort start","Fund a class, open a new district or offer an hour as a mentor.",acts=btn("Partner with us","contact.html?topic=partner")))

P["nano"]=("Nano Influencer Program","The Nano Influencer Program helps women earn from content creation.",
hero("Nano Influencer Program","You do not need a million followers. Women learn to plan, film and pitch, then earn from the audience that already trusts them.","nano-circle",join("nano"),"Nano")
+band(figs([("1,964","women trained"),("80.8%","completed level one"),("41","cohorts in 20+ cities"),("1 in 3","alumni reached had won PR or a paid campaign")])+note("September 2023 to September 2024. Alumni figures come from follow-up calls to 299 graduates."))
+band(two('<h2>Knowing how to talk to a brand</h2><p class="lead">The biggest gain was in pitching. Before training, 39% knew how to approach a brand. After, 92% did.</p><p>77.6% of alumni we called had seen their following grow.</p>',
 ba([("Knows how to approach a brand",39.3,91.9,"%"),("Knows how to earn from ads and partnerships",36.8,81.7,"%"),("Can plan her content",60.4,94.2,"%")])+note("Correct answers on the program test, 897 women in phase 2B."),"t"),"grey")
+band(two(fig("dlp-three","Women filming and sharing their products."),'<h2>Popular topics</h2><p class="lead">Lifestyle and fashion lead, followed by beauty and food. Women also create about gaming, tech, education and business.</p><p>In 2025, with L’Oréal Pakistan, 447 more women trained and creators completed 140 brand collaborations.</p>'))
+band(quote("As a single mother, CIRCLE helped me build a career from home. Today, I create content for brands and earn with confidence.","<b>Huma Rafiq</b>, 35, Karachi","bigq"),"on-red")
+cta("Work with our creators","Brands can reach real communities through women who live in them.",btn("Start a campaign","contact.html?topic=partner")).replace("on-red","black"))

P["datacamp"]=("DataCamp fellowship","CIRCLE Data Fellows train in data analysis, Power BI and SQL.",
hero("DataCamp fellowship","CIRCLE Data Fellows go from first query to finished project, then present it to a panel of leaders.","brag",btn("Ask about the next cohort","contact.html?topic=datacamp"))
+band(figs([("600","DataCamp licenses for women"),("3","tracks: Data Analyst, Power BI and SQL"),("1 in 4","applicants selected in a recent cohort of 20")]))
+band(head("How the fellowship runs")+steps([("Learn","Follow a DataCamp track alongside other women in your cohort."),("Certify","Complete the certification for your track."),("Build","Answer a real question with real data."),("Present","Show your work to a panel led by our CEO.")]),"grey")
+band(two(fig("classroom","Women learning together.","leaf2"),'<h2>Who should apply</h2><p class="lead">Women in Pakistan who are curious about data and can commit time each week. You do not need a computer science degree.</p><p>Work Readiness Program graduates can also use a license to keep building skills during an internship.</p>'))
+cta("Ready to work with data?","Tell us a little about yourself and which track interests you.",btn("Ask about the next cohort","contact.html?topic=datacamp")))

P["coursera"]=("Coursera fellowship","The CIRCLE Coursera Fellowship gives women access to professional certificates.",
hero("Coursera fellowship","A CIRCLE license opens courses and professional certificates from universities and companies around the world.","long-table",btn("Ask about a scholarship","contact.html?topic=coursera"))
+band(figs([("250","Coursera licenses for women"),("Free","for women selected through a scholarship application")]))
+band(head("How it works")+steps([("Apply","Tell us what you want to learn and where it could take you."),("Choose","Pick a certificate that fits your work or your next step."),("Study","Learn at your own pace, with support from the CIRCLE team."),("Share","Add the certificate to your CV and help the next learner.")]),"grey")
+band(two('<h2>Pair it with practice</h2><p class="lead">Certificates count most when they sit beside real experience. You can combine Coursera with the <a href="wrp.html">Work Readiness Program</a>, the <a href="datacamp.html">DataCamp fellowship</a> or their own business.</p>',fig("wrp-trainer","A CIRCLE training session.")))
+cta("Choose your first course","Tell us what you want to learn and we will explain how to apply.",acts=btn("Ask about a scholarship","contact.html?topic=coursera")))

P["health"]=("Women’s health","Breast and maternal health information for women in Pakistan through CIRCLE Baji.",
hero("Women’s health","Good information, in private, from a voice she trusts. CIRCLE Baji walks women through breast and maternal health on WhatsApp.","shalamar-audience",btn("Chat with CIRCLE Baji",WA))
+band(two('<h2>Breast health: know the signs, know your body</h2><p class="lead">Women have taken more than 20,000 breast health journeys with Baji.</p><p>77% chose to get reminders, so checking becomes a habit. The work is backed by our partnership with Shalamar Hospital in Lahore.</p>',
 ba([("Knows the early signs",14,75,"%"),("Feels confident doing a self-check",10,73,"%")])+note("Women’s answers before and after the journey on WhatsApp."),"t"))
+band(two(fig("shalamar-mou","Signing the partnership with Shalamar Hospital, October 2026."),'<h2>When women win, we all win</h2><p class="lead">In October 2026 we signed a partnership with Shalamar Hospital at an event attended by women, students and medical professionals.</p><p><a href="news.html#shalamar">Read the story</a></p>'),"grey")
+band(two('<h2>Meri Sehat, Meri Pehchan</h2><p class="lead">“My health, my identity” is our maternal health pilot on WhatsApp.</p><p>1,230 women started and about 700 finished all seven modules, at their own pace and in their own homes.</p>',fig("shalamar-talk","Sadaffe Abid with guests at the breast health event.","leaf2")))
+band(wall(("shalamar-speaker","h"),("baji-hands","h")),"plain")
+band('<h2>Please see a doctor about any change</h2><p class="lead" style="margin-top:1.1rem">CIRCLE Baji shares general information. She does not diagnose or treat. If something about your body worries you, visit a doctor or your nearest hospital. In an emergency in Pakistan, call Rescue 1122.</p>',"black")
+cta("Bring health information to more women","We work with hospitals, donors and community groups.",btn("Partner with us","contact.html?topic=partner")))

P["baji"]=("CIRCLE Baji","CIRCLE Baji is an AI-enabled WhatsApp learning chatbot for women in Pakistan.",
'<div class="baji">'+hero("Meet CIRCLE Baji, the older sister in your phone","Pakistan’s first AI-enabled WhatsApp learning chatbot for women. Free to chat, in Urdu, day or night.","baji",btn("Chat with CIRCLE Baji",WA),pos="50% 20%")
+band(figs([("170,000+","women have joined Baji"),("6.5M+","messages exchanged"),("5","learning journeys"),("1 of 6","picked from 300+ for Turn.io’s Chat for Women’s Livelihoods Accelerator")]))
+band(two('<h2>She asks, Baji answers</h2><p class="lead">No app to download and no form to fill. A woman sends a message, and Baji replies with a short lesson, a question or a word of encouragement.</p><p>Everything is written the way women speak at home.</p>',chat()+CHATCAP),"grey")
+band(head("What you can learn with Baji")+rows([("Money","<p>Saving, budgeting, mobile wallets and spotting fraud.</p>"),("Digital skills","<p>Using your phone with confidence and staying safe online.</p>"),("Starting a business","<p>From an idea to a price, a photo and a first customer.</p>"),("Breast health","<p>Early signs, self-checks and when to see a doctor.</p>"),("Maternal health","<p>Support for mothers and mothers-to-be.</p>")]))
+band(two(quote("Before Baji, I was invisible. Now, I’m finally showing the world what I can do.","<b>Mahnoor</b>, 22, Bahawalpur","bigq"),fig("baji-hands","Following a Baji lesson beside a laptop.")),"on-red pur")
+band(two('<h2>Does it work?</h2><p class="lead">We asked learners in June 2025. Three in four had learned something new, and most had already put it to use.</p>','<div class="hb">'+"".join(f'<div class="bar a" style="margin-bottom:16px"><span style="font-weight:600">{n}</span><i style="--v:{v/100:.3f}">{v:g}%</i></div>' for n,v in [("Learned new skills",75.9),("Applied them",65.8),("Entered new markets",31.6),("Raised revenue",15)])+"</div>"+note("CIRCLE Baji endline survey, June 2025."),"t"))
+band(head("Start in three messages")+steps([("Open WhatsApp",f'Tap the button, or save +92 314 1851055.'),("Say Salam","Send “Salam” and Baji will greet you."),("Choose a topic","Pick what you want to learn first. You can switch any time.")])+f'<div class="acts">{btn("Chat with CIRCLE Baji",WA)}</div>',"grey")+"</div>")

T=[("Digital Literacy Program","Jan 2025 – Jul 2026","11,173 graduates of 12,355 enrolled, in 40 districts and 388 cohorts"),("Digital Awareness Program","Program total","7,768 participants, 97.6% graduated"),("Digital Literacy Program with L’Oréal","Apr – Nov 2022","5,042 graduates of 6,240 enrolled, 175 cohorts"),("Nano Influencer Program","Sep 2023 – Sep 2024","1,964 women, 80.8% completed level one, 41 cohorts"),("Nano Influencer Program with L’Oréal","2025","447 women, 140 brand collaborations"),("Work Readiness Program","2023 – 2026","744 graduates, 508 internships, 354 jobs"),("Breast health on Baji","To 2026","20,000+ journeys"),("Maternal health pilot","Pilot","1,230 women started, about 700 finished")]
P["impact"]=("Impact","Results from CIRCLE programs across Pakistan.",
hero("Counted, checked and still counting","We measure what changes in a woman’s work, income and confidence, and we share it.","auditorium")
+band(figs([("35,000+","women trained face to face"),("170,000+","women on CIRCLE Baji"),("92","cities"),("50+","partners")])+note("Organization totals, 2026."))
+band(two('<h2>Income grows</h2><p class="lead">65% of Digital Literacy Program alumni say their income has gone up, and 63% report revenue at least 30% higher.</p><p>Just as important, 78% have a say in how that income is spent.</p>',ba([("Average monthly revenue",25393,36255,"PKR"),("Average monthly profit",11504,16676,"PKR")])+note("Revenue: 724 graduates. Profit: 706 graduates. Data to March 2026. The percentages come from a separate alumni survey three to six months after training; 1,323 women answered the income question."),"t"),"grey")
+band(two('<h2>Digital life opens up</h2><p class="lead">Mobile wallets, social media and safer habits online are now part of everyday life for many more women.</p>',ba([("Uses a mobile wallet (Digital Awareness Program)",39.9,94.7,"%"),("Uses social media for business (DLP alumni)",33,63,"%"),("Feels highly safe online (Digital Awareness Program)",5.2,63.7,"%")]),"t"))
+band(two('<h2>Work begins</h2><p class="lead">More than two in three Work Readiness Program graduates have been placed in an internship, and almost half have moved into a job.</p>',hbars([("Graduates",744),("Internships",508),("Jobs",354)]),"t"),"on-red").replace('class="band on-red"','class="band black"')
+band('<h2 style="margin-bottom:2rem">Results by program</h2><div class="scroll"><table><thead><tr><th>Program</th><th>Period</th><th>Reach and results</th></tr></thead><tbody>'+"".join(f'<tr><th scope="row">{a}</th><td class="r">{b}</td><td>{c}</td></tr>' for a,b,c in T)+'</tbody></table></div>')
+band(two('<h2>Reaching women others miss</h2><p class="lead">Among our Digital Literacy Program alumni are 1,423 refugee women and 166 women with disabilities.</p><p>1,834 alumni have become Digital Champions who teach the women around them.</p>',fig("gb-group","DLP participants in Gilgit-Baltistan.")),"grey")
+band('<h2>How we count</h2><p class="lead" style="margin-top:1.1rem">Figures come from CIRCLE’s program monitoring records and participant surveys. Before-and-after results are what women told us, not a controlled study, and each one shows how many women answered or which program it covers. Totals for separate programs can include the same woman more than once.</p>')
+cta("Put your support where it shows","Ask us for detailed program reports.",btn("Request a report","contact.html?topic=partner")))

P["get-involved"]=("Get involved","Join, hire, partner, mentor or give with CIRCLE.",
hero("Take a hand. Offer yours.","There is a place in the circle for learners, employers, partners, mentors and friends.","partners")
+band('<div class="rows">'+"".join(f'<article><h3 style="font-size:clamp(1.4rem,2.4vw,2rem)">{a}</h3><div><p class="lead">{b}</p><div class="acts" style="margin-top:1.2rem">{c}</div></div></article>' for a,b,c in [
 ("Learn with us","Start with Baji on WhatsApp today, or ask about the next class near you.",btn("Chat with CIRCLE Baji",WA)+btn("Ask about joining","contact.html?topic=join",True)),
 ("Hire women","Host a paid intern or share a vacancy. We train the candidates and introduce you.",btn("Hire with us","contact.html?topic=employer")),
 ("Partner with us","Foundations, companies and government: fund a cohort, open a new district or reach women through Baji.",btn("Partner with us","contact.html?topic=partner")),
 ("Mentor or volunteer","Give an hour. Review CVs, run a mock interview, or teach something you know well.",btn("Offer your time","contact.html?topic=volunteer")),
 ("Give","Every gift helps another woman join a class. Write to us and we will share how to donate.",btn("Ask how to give","contact.html?topic=give"))])+"</div>")
+band(wall(("handshake","w"),("sbp-stage","s"),("gb-roundtable","h"),("hall","h")),"plain")
+band('<h2 style="margin-bottom:2rem">Already in the circle</h2>'+names(SUPPORT),"on-red"))

P["news"]=("News","News and stories from CIRCLE.",
hero("News from the circle","Partnerships, visits and milestones from across Pakistan.","gb-roundtable")
+'<div class="band"><div class="wrap">'+"".join(f'<section class="story" id="{i}">'+f'<div class="two">{fig(p)}<div><p class="date" style="margin-bottom:.6rem">{d}</p><h2>{t}</h2>{b}</div></div></section>' for i,d,t,p,b in NEWS)+"</div></div>"
+band('<h2 style="margin-bottom:2rem">More from Gilgit-Baltistan</h2>'+wall(("gb-official","w"),("gb-wwf","s"),("gb-office",""),("gb-pnd",""),("gb-desk","")),"grey")
+band('<h2 style="margin-bottom:2rem">From the stage</h2>'+wall(("wfw-stage","h"),("sbp-award","h"),("sbp-stage",""),("she-loves-tech",""),("aurora","")))
+band(two('<h2>The Empowered CIRCLE Podcast</h2>','<p class="lead">Conversations with women who are building businesses, careers and communities in Pakistan.</p><div class="acts">'+btn("Watch on YouTube","https://www.youtube.com/@circlewomen")+"</div>"),"black"))

OPTS=[("general","A general question"),("join","Joining a program"),("dlp","Digital Literacy Program"),("wrp","Work Readiness Program"),("da","Digital Awareness Program"),("dap","Digital Acceleration Program"),("nano","Nano Influencer Program"),("datacamp","DataCamp fellowship"),("coursera","Coursera fellowship"),("employer","Hiring or hosting an intern"),("partner","Partnership or funding"),("volunteer","Mentoring or volunteering"),("give","Giving to CIRCLE"),("media","Media")]
P["contact"]=("Contact","Contact CIRCLE Women Association in Lahore, Pakistan.",
hero("Say Salam","Write to us, or message Baji if you want to start learning now.","dlp-smiles",btn("Chat with CIRCLE Baji",WA))
+band(two('<h2>Reach us</h2><div class="rows">'+"".join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a,b in [("Email",'<a href="mailto:info@circlewomen.com">info@circlewomen.com</a>'),("CIRCLE Baji",f'<a href="{WA}">+92 314 1851055</a> on WhatsApp'),("Office","Quick Office 304, Upper Mall Road, Lahore, Pakistan"),("Social",'<a href="https://www.linkedin.com/company/circlewomenassociation">LinkedIn</a><br><a href="https://www.youtube.com/@circlewomen">YouTube</a>')])+"</div>",
 '<h2>Send a message</h2><form id="contact-form"><label for="fullname">Your name<input id="fullname" name="fullname" autocomplete="name" required></label><label for="email">Your email<input id="email" name="email" type="email" autocomplete="email" required></label><label for="topic">What is this about?<select id="topic" name="topic">'+"".join(f'<option value="{v}">{t}</option>' for v,t in OPTS)+'</select></label><label for="message">Your message<textarea id="message" name="message" rows="6" required></textarea></label><button class="btn" type="submit">Write the email</button><p class="note" style="margin:0">This opens your own email app with the message filled in, ready for you to send.</p><p id="sent" role="status"></p></form>',"t")))

NAV=[("about","About"),(None,"Programs"),("baji","CIRCLE Baji"),("impact","Impact"),("get-involved","Get involved"),("news","News"),("contact","Contact")]
def shell(slug,title,desc,body):
    cur=lambda s:' aria-current="page"' if s==slug else ""
    ps=["programs"]+[p[0] for p in PROG]; nav=""
    for s,t in NAV:
        if s: nav+=f'<a href="{s}.html"{cur(s)}>{t}</a>'
        else: nav+=f'<details{" class=here" if slug in ps else ""}><summary>{t}</summary><div class="sub"><a href="programs.html"{cur("programs")}>All programs</a>'+"".join(f'<a href="{p[0]}.html"{cur(p[0])}>{p[1]}{f" ({p[2]})" if p[2] and p[2]!="Nano" else ""}</a>' for p in PROG)+"</div></details>"
    full=title if slug=="index" else f"{title} | CIRCLE"
    li=lambda x:"".join(f'<li><a href="{h}">{t}</a></li>' for h,t in x)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{full}</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{desc}">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#a61d34">
<link rel="icon" type="image/svg+xml" href="images/icon.svg">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap"><a class="brand" href="index.html">{img("logo",eager=True).replace('alt="CIRCLE"','alt="CIRCLE home"')}</a>
<button class="burger" aria-expanded="false" aria-controls="menu">Menu</button>
<nav class="menu" id="menu" aria-label="Main">{nav}<a class="btn" href="{WA}">Chat with Baji</a></nav></div></header>
<main id="main">
{body}
</main>
<footer class="site"><div class="wrap"><div class="fg"><div>{img("logo-white")}</div>
<div><h2>Programs</h2><ul>{li([(p[0]+".html",p[1]) for p in PROG])}</ul></div>
<div><h2>CIRCLE</h2><ul>{li([(s+".html",t) for s,t in NAV if s])}</ul></div>
<div><h2>Find us</h2><p>Quick Office 304, Upper Mall Road, Lahore, Pakistan</p><ul>{li([("mailto:info@circlewomen.com","info@circlewomen.com"),(WA,"Baji on WhatsApp"),("https://www.linkedin.com/company/circlewomenassociation","LinkedIn"),("https://www.youtube.com/@circlewomen","YouTube")])}</ul></div></div>
<p class="legal">CIRCLE Women Association. When women grow, Pakistan prospers.</p></div></footer>
<script src="site.js"></script>
</body>
</html>
'''
icon='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><g fill="none" stroke="#a61d34" stroke-width="2.6">'+"".join(f'<circle cx="32" cy="32" r="{r}"/>' for r in (17,21.5,26,30.5))+"</g></svg>"
(ROOT/"images/icon.svg").write_text(icon)
for slug,(t,d,b) in P.items(): (ROOT/f"{slug}.html").write_text(shell(slug,t,d,b))
unused=sorted(p.name for p in (ROOT/"images").glob("*.webp") if p.stem not in used)
print(len(P),"pages. Images not used on any page:",", ".join(unused) or "none")
