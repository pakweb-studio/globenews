#!/usr/bin/env python3
"""Globe News static site builder. Articles: content/articles/*.md, posters: content/uploads/.
Output: dist/ (Cloudflare Pages build command: python3 build.py, output dir: dist)."""
import os, re, html, shutil, datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")
SITE = os.environ.get("SITE_URL", "https://globenews.pages.dev")
CATS = ["World", "USA", "UK", "Europe", "Asia", "Middle East", "Business",
        "Technology", "Sports", "Entertainment", "Health", "Science"]

def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def parse(path):
    txt = open(path, encoding="utf-8").read()
    meta, body = {}, txt
    if txt.startswith("---"):
        _, fm, body = txt.split("---", 2)
        for line in fm.strip().splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip().strip('"')
    meta["slug"] = os.path.splitext(os.path.basename(path))[0]
    meta["body"] = body.strip()
    return meta

def md_to_html(md):
    out, para = [], []
    def flush():
        if para:
            t = " ".join(para); para.clear()
            t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
            t = re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)
            out.append(f"<p>{t}</p>")
    for line in md.splitlines():
        line = line.strip()
        if not line:
            flush()
        elif line.startswith("## "):
            flush(); out.append(f"<h2>{html.escape(line[3:])}</h2>")
        elif line.startswith("### "):
            flush(); out.append(f"<h3>{html.escape(line[4:])}</h3>")
        elif line.startswith("- "):
            flush(); out.append(f"<p class='li'>• {html.escape(line[2:])}</p>")
        else:
            para.append(html.escape(line))
    flush()
    return "\n".join(out)

CSS = """
*{box-sizing:border-box}body{margin:0;font-family:Arial,Helvetica,sans-serif;color:#141414;background:#fff}
a{color:inherit;text-decoration:none}a:hover{text-decoration:underline}
.topbar{background:#0b1e3a;color:#fff}.topbar-in{max-width:1240px;margin:auto;display:flex;align-items:center;gap:18px;padding:14px 16px}
.logo{font-size:34px;font-weight:900;letter-spacing:.5px}.logo span{color:#e8112d}
.tag{font-size:13px;color:#c9d6ea}.date{margin-left:auto;font-size:13px;color:#c9d6ea;text-align:right}
.live{display:inline-block;background:#e8112d;color:#fff;font-weight:700;font-size:12px;padding:3px 8px;border-radius:3px}
nav{background:#fff;border-bottom:3px solid #e8112d;position:sticky;top:0;z-index:5}
.nav-in{max-width:1240px;margin:auto;display:flex;gap:4px;overflow-x:auto;padding:0 12px}
nav a{padding:11px 10px;font-weight:700;font-size:15px;white-space:nowrap}nav a:hover{color:#e8112d;text-decoration:none}
.wrap{max-width:1240px;margin:auto;padding:18px 16px 40px}
.hero{display:grid;grid-template-columns:2fr 1fr;gap:20px}
.hero-main img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}
.kicker{color:#e8112d;font-weight:900;font-size:13px;text-transform:uppercase;letter-spacing:.6px;margin:10px 0 4px}
h1{font-size:40px;line-height:1.08;margin:4px 0 8px}h2.sec{font-size:26px;border-left:6px solid #e8112d;padding-left:10px;margin:34px 0 14px}
.lead{font-size:18px;color:#333;line-height:1.45}
.side article{display:flex;gap:12px;padding:10px 0;border-bottom:1px solid #ddd}
.side img{width:118px;height:74px;object-fit:cover;flex:none}
.side h3{margin:0;font-size:17px;line-height:1.25}
.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.card img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}
.card h3{margin:6px 0 4px;font-size:19px;line-height:1.25}.card p{color:#444;font-size:14px;line-height:1.4;margin:0}
.meta{color:#666;font-size:13px;margin-top:6px}
.cols{display:grid;grid-template-columns:2fr 1fr;gap:28px}
.most{counter-reset:m}.most li{list-style:none;padding:10px 0;border-bottom:1px solid #ddd;font-weight:700}
.most li::before{counter-increment:m;content:counter(m);color:#e8112d;font-size:26px;font-weight:900;margin-right:12px}
article.body{max-width:760px;margin:auto}article.body img.heroimg{width:100%;aspect-ratio:16/9;object-fit:cover}
article.body p{font-size:18px;line-height:1.65}article.body h2{font-size:26px;margin:28px 0 8px}
.byline{color:#555;border-top:1px solid #ddd;border-bottom:1px solid #ddd;padding:10px 0;margin:14px 0;font-size:14px}
.source{background:#f2f5fa;border-left:5px solid #0b1e3a;padding:12px 16px;margin:24px 0;font-size:15px}
footer{background:#0b1e3a;color:#dbe6f5;margin-top:40px}.foot{max-width:1240px;margin:auto;padding:28px 16px}
footer a{margin-right:16px}
@media(max-width:820px){.hero,.cols{grid-template-columns:1fr}.grid{grid-template-columns:1fr 1fr}h1{font-size:30px}.logo{font-size:27px}.tag{display:none}}
@media(max-width:520px){.grid{grid-template-columns:1fr}}
/* Globe News unique identity */
.logo-mark{display:inline-flex;align-items:center;gap:10px}
.globe{width:42px;height:42px;border:3px solid #fff;border-radius:50%;position:relative;flex:none;background:radial-gradient(circle at 35% 30%,#2f6fd0,#0b1e3a 70%)}
.globe::before{content:"";position:absolute;inset:4px 13px;border:2px solid rgba(255,255,255,.85);border-radius:50%}
.globe::after{content:"";position:absolute;left:3px;right:3px;top:50%;border-top:2px solid rgba(255,255,255,.85)}
.ticker{background:#e8112d;color:#fff;overflow:hidden;white-space:nowrap}
.ticker-in{display:inline-block;padding:8px 0;font-weight:700;animation:tick 45s linear infinite}
@keyframes tick{from{transform:translateX(100vw)}to{transform:translateX(-100%)}}
.tools{display:flex;gap:10px;align-items:center}
.tools input{padding:9px 12px;border-radius:20px;border:1px solid #b9c6da;font-size:14px;width:190px}
.tools button{padding:9px 14px;border-radius:20px;border:1px solid #fff;background:transparent;color:#fff;font-weight:700;cursor:pointer}
.brief{background:linear-gradient(120deg,#0b1e3a,#123a73);color:#fff;border-radius:14px;padding:20px 22px;margin:26px 0}
.brief h2{margin:0 0 6px;font-size:24px}.brief ol{margin:8px 0 0;padding-left:22px;line-height:1.7;font-size:16px}
.brief a{color:#ffd34d;font-weight:700}
.chips{display:flex;gap:8px;flex-wrap:wrap;margin:14px 0}
.chips button{border:2px solid #0b1e3a;background:#fff;color:#0b1e3a;font-weight:800;border-radius:20px;padding:7px 16px;cursor:pointer}
.chips button.on{background:#e8112d;border-color:#e8112d;color:#fff}
.card{border-top:4px solid #0b1e3a;padding-top:10px}.card:hover h3{color:#e8112d}
.share{margin:14px 0}.share button{background:#e8112d;color:#fff;border:0;border-radius:20px;padding:8px 18px;font-weight:800;cursor:pointer;font-size:14px}
body.dark{background:#0d1220;color:#e8edf7}body.dark .card p,body.dark .lead{color:#c4cfe2}
body.dark nav{background:#111a30}body.dark .chips button{background:#111a30;color:#e8edf7;border-color:#e8edf7}
body.dark .source{background:#16223d;color:#e8edf7}body.dark .byline{color:#aebbd2}
@media(max-width:820px){.tools input{display:none}.date{display:none}}
.burger{display:none;background:none;border:0;color:#fff;font-size:26px;cursor:pointer;padding:4px 8px}
.foot-grid{display:grid;grid-template-columns:2fr 1fr 1fr 1fr;gap:26px}
.foot h4{margin:0 0 10px;font-size:15px;text-transform:uppercase;letter-spacing:1px;color:#ffd34d}
.foot ul{list-style:none;margin:0;padding:0;line-height:2}
.foot-bottom{border-top:1px solid #2a4470;margin-top:24px;padding-top:16px;font-size:13px;color:#aebbd2;line-height:1.7}
@media(max-width:820px){.burger{display:block}.foot-grid{grid-template-columns:1fr 1fr}
nav .nav-in{display:none;flex-direction:column;align-items:flex-start}
nav.open .nav-in{display:flex}}
"""

def page(title, desc, body, img="/uploads/world-welcomes-2027-fireworks.jpg", path="/", keywords="world news, breaking news, live news, USA news, UK news, cricket news, Globe News"):
    today = datetime.date.today().strftime("%A, %d %B %Y")
    nav = '<a href="/live/" style="color:#ff5b74;font-weight:900">● LIVE</a>' + "".join(f'<a href="/category/{slugify(c)}/">{c}</a>' for c in CATS)
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><meta name="keywords" content="{html.escape(keywords)}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{SITE}{img}"><meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><circle cx='50' cy='50' r='46' fill='%230b1e3a'/><text x='50' y='66' font-size='52' font-family='Arial' font-weight='900' fill='white' text-anchor='middle'>G</text></svg>">
<style>{CSS}</style></head><body>
<header class="topbar"><div class="topbar-in"><button class="burger" id="gn-burger" type="button" aria-label="Menu">☰</button><a class="logo logo-mark" href="/"><span class="globe"></span><span>GLOBE <span>NEWS</span></span></a>
<div class="tag">The world, in clear English — updated every hour</div>
<div class="tools"><input id="gn-search" type="search" placeholder="Search news…" aria-label="Search news">
<button id="gn-dark" type="button">Dark</button></div>
<div class="date"><span class="live">LIVE</span><br>{today}</div></div></header>
<div class="ticker"><div class="ticker-in" id="gn-ticker">GLOBE NEWS LIVE — verified world news, updated every hour</div></div>
<nav id="gn-nav"><div class="nav-in"><a href="/">Home</a>{nav}</div></nav>
<main class="wrap">{body}</main>
<footer><div class="foot"><div class="foot-grid">
<div><div class="logo logo-mark" style="font-size:26px"><span class="globe"></span><span>GLOBE <span>NEWS</span></span></div>
<p>Independent world news in clear English, updated every hour. Every story is checked against official or major sources before publication.</p></div>
<div><h4>Sections</h4><ul><li><a href="/category/world/">World</a></li><li><a href="/category/usa/">USA</a></li><li><a href="/category/uk/">UK</a></li><li><a href="/category/sports/">Sports</a></li></ul></div>
<div><h4>More</h4><ul><li><a href="/category/business/">Business</a></li><li><a href="/category/technology/">Technology</a></li><li><a href="/category/entertainment/">Entertainment</a></li><li><a href="/category/health/">Health</a></li></ul></div>
<div><h4>Globe News</h4><ul><li><a href="/about/">About Globe News</a></li><li><a href="/contact/">Contact</a></li><li><a href="/corrections/">Corrections</a></li><li><a href="/privacy/">Privacy Policy</a></li><li><a href="/terms/">Terms of Use</a></li></ul></div>
</div><div class="foot-bottom">Copyright © 2027 Globe News. All rights reserved. Globe News is not responsible for the content of external sites. <a href="/corrections/">Read about our approach to external linking and corrections</a>.</div></div></footer>""" + JS + """</body></html>"""

JS = """<script>
(function(){var b=document.getElementById('gn-dark');
if(localStorage.getItem('gn-dark')==='1')document.body.classList.add('dark');
b.onclick=function(){document.body.classList.toggle('dark');localStorage.setItem('gn-dark',document.body.classList.contains('dark')?'1':'0')};
var s=document.getElementById('gn-search');
s.addEventListener('input',function(){var q=s.value.toLowerCase();
document.querySelectorAll('.card').forEach(function(c){c.style.display=c.textContent.toLowerCase().includes(q)?'':'none'})});
document.querySelectorAll('.chips button').forEach(function(btn){btn.onclick=function(){
document.querySelectorAll('.chips button').forEach(function(x){x.classList.remove('on')});btn.classList.add('on');
var f=btn.dataset.f;document.querySelectorAll('.card[data-cat]').forEach(function(c){
c.style.display=(f==='All'||c.dataset.cat===f)?'':'none'})}});
document.querySelectorAll('.gn-share').forEach(function(btn){btn.onclick=function(){
var data={title:btn.dataset.title,text:btn.dataset.title,url:btn.dataset.url};
if(navigator.share){navigator.share(data).catch(function(){})}
else if(navigator.clipboard){navigator.clipboard.writeText(data.url).then(function(){btn.textContent='Link copied ✓';setTimeout(function(){btn.textContent='↗ Share'},2000)})}
}});
var bg=document.getElementById('gn-burger');if(bg)bg.onclick=function(){document.getElementById('gn-nav').classList.toggle('open')};
var t=document.getElementById('gn-ticker');var heads=[].slice.call(document.querySelectorAll('.hero-main h1,.side h3')).map(function(e){return e.textContent});
if(heads.length)t.textContent='LIVE  •  '+heads.join('   •   ');
})();
</script>"""

def card(a):
    return f"""<div class="card" data-cat="{html.escape(a['category'])}"><a href="/articles/{a['slug']}/"><img src="{a['image']}" alt="{html.escape(a['title'])}" loading="lazy">
<div class="kicker">{html.escape(a['category'])}</div><h3>{html.escape(a['title'])}</h3></a>
<p>{html.escape(a['description'][:130])}</p><div class="meta">{a['date']}</div></div>"""

def main():
    arts = [parse(os.path.join(ROOT, "content/articles", f))
            for f in sorted(os.listdir(os.path.join(ROOT, "content/articles"))) if f.endswith(".md")]
    # hero order: breaking/world first as listed here, then rest by date
    priority = ["kashmir-avalanche-65-dead-rescue", "trump-canada-car-tariff-35-percent",
                "uk-energy-price-cap-rises-26-percent", "world-welcomes-2027-fireworks",
                "la28-cricket-five-teams-qualify"]
    arts.sort(key=lambda a: (priority.index(a["slug"]) if a["slug"] in priority else 99, a["slug"]))
    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST)
    shutil.copytree(os.path.join(ROOT, "content/uploads"), os.path.join(DIST, "uploads"))

    hero, side, rest = arts[0], arts[1:5], arts[5:]
    body = f"""<section class="hero"><div class="hero-main"><a href="/articles/{hero['slug']}/">
<img src="{hero['image']}" alt="{html.escape(hero['title'])}"><div class="kicker">{html.escape(hero['category'])} • Top story</div>
<h1>{html.escape(hero['title'])}</h1></a><p class="lead">{html.escape(hero['description'])}</p>
<div class="meta">{hero['date']} • Globe News</div></div>
<aside class="side"><h2 class="sec" style="margin-top:0">Top stories</h2>"""
    for a in side:
        body += f"""<article><a href="/articles/{a['slug']}/"><img src="{a['image']}" alt=""></a>
<div><div class="kicker" style="margin:0">{html.escape(a['category'])}</div>
<a href="/articles/{a['slug']}/"><h3>{html.escape(a['title'])}</h3></a><div class="meta">{a['date']}</div></div></article>"""
    body += "</aside></section>"

    brief_items = "".join(f'<li><a href="/articles/{a["slug"]}/">{html.escape(a["title"])}</a></li>' for a in arts[:6])
    body += f'<section class="brief"><h2>The 60-Second World Brief</h2><p style="margin:0;color:#c9d6ea">The six stories that matter right now — read them in one minute.</p><ol>{brief_items}</ol></section>'
    chips = "".join(f'<button type="button" data-f="{c}" class="{"on" if c=="All" else ""}">{c}</button>' for c in ["All"]+CATS)
    body += f'<div class="chips" aria-label="Filter by section">{chips}</div>'
    body += '<div class="cols"><div><h2 class="sec">Latest news</h2><div class="grid" style="grid-template-columns:1fr 1fr">'
    body += "".join(card(a) for a in rest)
    body += '</div></div><aside><h2 class="sec">Most read</h2><ol class="most">'
    for a in arts[:6]:
        body += f'<li><a href="/articles/{a["slug"]}/">{html.escape(a["title"])}</a></li>'
    body += "</ol></aside></div>"

    for title, cats in [("World & regions", ["World", "Asia", "Europe", "Middle East"]),
                        ("USA & UK", ["USA", "UK"]),
                        ("Business & technology", ["Business", "Technology"]),
                        ("Sport & cricket", ["Sports"]),
                        ("Entertainment", ["Entertainment"]),
                        ("Health & science", ["Health", "Science"])]:
        items = [a for a in arts if a["category"] in cats]
        if items:
            body += f'<h2 class="sec">{title}</h2><div class="grid">' + "".join(card(a) for a in items[:4]) + "</div>"

    open(os.path.join(DIST, "index.html"), "w").write(page(
        "Globe News — World News, USA, UK, Business, Technology, Sport & Cricket",
        "Globe News brings verified world news in clear English: USA, UK, Europe, Asia, business, technology, sport, cricket and entertainment, updated every hour.",
        body, hero["image"], "/"))

    # articles
    for a in arts:
        rel = [x for x in arts if x["slug"] != a["slug"] and x["category"] == a["category"]][:4] or \
              [x for x in arts if x["slug"] != a["slug"]][:4]
        b = f"""<article class="body"><div class="kicker">{html.escape(a['category'])}</div>
<h1>{html.escape(a['title'])}</h1><p class="lead">{html.escape(a['description'])}</p>
<div class="byline">Globe News • {a['date']} • {max(1, len(a['body'].split())//180)} min read</div>
<div class="share"><button type="button" class="gn-share" data-title="{html.escape(a['title'])}" data-url="{SITE}/articles/{a['slug']}/">↗ Share</button></div>
<img class="heroimg" src="{a['image']}" alt="{html.escape(a['title'])}">
{md_to_html(a['body'])}
<div class="source">Source: <a href="{a.get('source_url','')}" rel="noopener">{html.escape(a.get('source_name',''))}</a>. Globe News checks every story against official or major sources before publication.</div>
</article><h2 class="sec">More {html.escape(a['category'])} news</h2><div class="grid">{''.join(card(x) for x in rel)}</div>"""
        d = os.path.join(DIST, "articles", a["slug"]); os.makedirs(d)
        open(os.path.join(d, "index.html"), "w").write(page(
            a.get("seo_title", a["title"]), a.get("seo_description", a["description"]),
            b, a["image"], f"/articles/{a['slug']}/", a.get("keywords","")))

    # categories
    for c in CATS:
        items = [a for a in arts if a["category"] == c]
        if items:
            inner = '<div class="grid">' + "".join(card(a) for a in items) + "</div>"
        else:
            inner = "<p>Our reporters are working on this section. New verified stories are added every hour — check back shortly.</p>" + \
                    '<h2 class="sec">Latest from Globe News</h2><div class="grid">' + "".join(card(a) for a in arts[:4]) + "</div>"
        d = os.path.join(DIST, "category", slugify(c)); os.makedirs(d)
        open(os.path.join(d, "index.html"), "w").write(page(
            f"{c} News | Globe News", f"Latest verified {c} news from Globe News, updated every hour.",
            f"<h1>{c}</h1>{inner}", items[0]["image"] if items else hero["image"], f"/category/{slugify(c)}/"))


    # live updates page (BBC-style live blog, Globe News own)
    updates = "".join(
        f'<div style="border-left:4px solid #e8112d;padding:6px 0 6px 16px;margin:18px 0">'
        f'<div class="meta"><span class="live">LIVE</span> {a["date"]} • {html.escape(a["category"])}</div>'
        f'<h3 style="margin:6px 0"><a href="/articles/{a["slug"]}/">{html.escape(a["title"])}</a></h3>'
        f'<p style="margin:0;color:#46536b">{html.escape(a["description"][:200])}</p></div>' for a in arts)
    live_body = ('<h1><span class="live">LIVE</span> Globe News Live Updates</h1>'
                 '<p class="lead">Verified world news as it happens — USA, UK, Europe, cricket and the biggest stories on Earth. '
                 'This page updates every hour; refresh for the latest.</p>' + updates +
                 '<script>setTimeout(function(){location.reload()},300000)</script>')
    d = os.path.join(DIST, "live"); os.makedirs(d)
    open(os.path.join(d, "index.html"), "w").write(page(
        "Live News Updates | Globe News", "Globe News live updates: verified breaking world news, USA, UK, Europe and cricket, updated every hour.",
        live_body, hero["image"], "/live/"))

    # static pages
    pages = {
        "about": ("About Globe News", "Globe News is an independent English-language world news website covering the USA, UK, Europe, Asia, the Middle East, business, technology, sport, cricket, entertainment, health and science. We publish in clear, simple English, check every story against official or major sources, and update every hour."),
        "contact": ("Contact Globe News", "For news tips, corrections and enquiries, contact the Globe News team through our publisher, Pak Web Studio, at pakwebstudio.pages.dev or on WhatsApp +92 303 8011826."),
        "privacy": ("Privacy Policy", "Globe News does not ask readers to create an account to read the news. We may use privacy-respecting analytics to count visits. We do not sell personal information."),
        "terms": ("Terms of Use", "Content on Globe News is provided for general information. Articles are original reporting based on official and major sources, which are credited in each story. Photos are credited in each article."),
        "corrections": ("Corrections Policy", "Accuracy matters. If we publish an error, we correct the article and note the correction. To report a mistake, contact us through Pak Web Studio (pakwebstudio.pages.dev)."),
    }
    for slug, (t, txt) in pages.items():
        d = os.path.join(DIST, slug); os.makedirs(d)
        open(os.path.join(d, "index.html"), "w").write(page(
            f"{t} | Globe News", txt, f"<article class='body'><h1>{t}</h1><p>{txt}</p></article>", path=f"/{slug}/"))

    urls = ["/", "/live/"] + [f"/articles/{a['slug']}/" for a in arts] + \
           [f"/category/{slugify(c)}/" for c in CATS] + [f"/{s}/" for s in pages]
    open(os.path.join(DIST, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        "\n".join(f"<url><loc>{SITE}{u}</loc></url>" for u in urls) + "\n</urlset>")
    open(os.path.join(DIST, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    open(os.path.join(DIST, "llms.txt"), "w").write(
        "# Globe News\n\nIndependent English world news: USA, UK, Europe, Asia, Middle East, business, technology, sport, cricket, entertainment, health, science. Updated every hour.\n\n" +
        "\n".join(f"- {a['title']}: {SITE}/articles/{a['slug']}/" for a in arts) + "\n")
    print(f"Built {len(arts)} articles, {len(CATS)} categories -> dist/")

if __name__ == "__main__":
    main()
