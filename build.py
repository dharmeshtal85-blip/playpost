#!/usr/bin/env python3
"""Playpost static site generator. Add a game to games.json, run this, push."""
import json, html, os, re
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://dharmeshtal85-blip.github.io/playpost"
GA = "G-YPFSQHQY8Q"
GAMES = json.load(open(os.path.join(ROOT, "games.json")))
CAT_COLORS = {
    "Rare answers": "#b33a2b", "Word": "#2e5e4e", "Logic": "#31597f",
    "Geography": "#7a5c1e", "Movies and music": "#6b3a6e", "Sports": "#1e6b6b",
    "Trivia and guessing": "#8a4b1f", "Fandom": "#4a4a8a",
}
CATS = []
for g in GAMES:
    if g["category"] not in CATS:
        CATS.append(g["category"])

def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def esc(s):
    return html.escape(s, quote=True)

def breadcrumbs(items):
    """items: [(name, path), ...] starting at Front page."""
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1,
                                 "name": n, "item": BASE + p}
                                for i, (n, p) in enumerate(items)]}

CSS = """
:root{--bg:#070b14;--bg2:#0b1220;--surface:#101a2e;--surface2:#16233c;--line:#1f2d4a;
--text:#f2f5fa;--muted:#9fb0c7;--faint:#6d7f9c;--lime:#a3e635;--lime-dark:#84cc16;--on-lime:#16260a}
*{box-sizing:border-box;margin:0;padding:0}
body{background:radial-gradient(900px 420px at 50% -80px,#14264a 0,var(--bg) 60%);color:var(--text);
font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;min-height:100vh}
a{color:inherit}
.wrap{max-width:1120px;margin:0 auto;padding:0 14px}
.topbar{position:sticky;top:0;z-index:50;background:rgba(7,11,20,.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.topbar-in{display:flex;align-items:center;gap:16px;padding-top:11px;padding-bottom:11px}
.logo{font:800 23px/1 inherit;letter-spacing:-.5px;text-decoration:none;color:#fff;white-space:nowrap}
.logo span{color:var(--lime)}
nav.main{display:flex;gap:4px;align-items:center;margin-left:auto}
nav.main a{text-decoration:none;font-size:13.5px;font-weight:600;padding:7px 11px;border-radius:999px;color:var(--muted);white-space:nowrap}
nav.main a:hover{color:var(--lime)}
nav.main a.cta{color:var(--on-lime);background:var(--lime);font-weight:800}
.search-icon{background:var(--surface);border:1px solid var(--line);color:#fff;width:36px;height:36px;border-radius:50%;cursor:pointer;font-size:16px;line-height:1;flex:0 0 auto}
.search-icon:hover{border-color:var(--lime);color:var(--lime)}
.dateline{display:flex;justify-content:space-between;gap:10px;font:11px/1 ui-monospace,Menlo,monospace;color:var(--faint);padding:9px 0 0}
.hero{padding:26px 0 6px}
.hero h1{font-size:clamp(27px,5vw,44px);font-weight:850;line-height:1.12;letter-spacing:-1px;color:#fff}
.hero h1 .lime{color:var(--lime)}
.hero p{color:var(--muted);max-width:640px;margin:10px 0 0;font-size:16px}
.searchbar{max-width:620px;margin:20px 0 0;display:flex;gap:8px}
.searchbar input{flex:1;background:var(--surface);border:1.5px solid var(--line);border-radius:999px;
padding:15px 22px;font-size:16px;color:#fff;outline:none;min-width:0}
.searchbar input:focus{border-color:var(--lime)}
.searchbar input::placeholder{color:var(--faint)}
.hero-btns{display:flex;gap:10px;flex-wrap:wrap;margin-top:14px}
.herostrip{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;max-width:920px;margin:22px 0 4px}
.herostrip a{display:block;border-radius:14px;overflow:hidden;border:1px solid var(--line);transition:transform .15s,border-color .15s}
.herostrip a:hover{transform:translateY(-3px);border-color:var(--lime)}
.herostrip img{width:100%;height:auto;display:block;aspect-ratio:8/5;object-fit:cover}
h2.section{font-size:24px;font-weight:800;letter-spacing:-.5px;color:#fff;margin:38px 0 4px}
.section-head{display:flex;align-items:baseline;justify-content:space-between;gap:12px;margin:38px 0 4px}
.section-head h2{font-size:24px;font-weight:800;letter-spacing:-.5px;color:#fff}
.section-head a{color:var(--lime);font-size:13.5px;font-weight:700;text-decoration:none;white-space:nowrap}
.section-note{color:var(--muted);font-size:14.5px;margin:4px 0 16px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(168px,1fr));gap:12px}
.card{position:relative;background:var(--surface);border:1px solid var(--line);border-radius:14px;overflow:hidden;
display:flex;flex-direction:column;transition:border-color .15s,transform .15s}
.card:hover{border-color:var(--lime);transform:translateY(-3px)}
.thumbwrap{position:relative;display:block}
.cardbody-link{text-decoration:none;color:inherit;display:flex;flex-direction:column;flex:1}
.favbtn{position:absolute;top:7px;left:7px;z-index:3;width:30px;height:30px;border-radius:50%;border:0;
background:rgba(4,8,16,.55);color:#fff;font-size:15px;line-height:1;cursor:pointer;padding:0}
.favbtn:hover{color:#fb7185}
.favbtn.faved{color:#fb7185}
.card img.thumb{width:100%;height:auto;display:block;aspect-ratio:8/5;object-fit:cover}
.playpill{position:absolute;right:8px;bottom:8px;background:rgba(4,8,16,.72);color:#fff;
font-weight:700;font-size:12px;padding:4px 11px;border-radius:999px}
.card .cardbody{padding:9px 11px 11px;display:flex;flex-direction:column;flex:1}
.card h3{font-size:15px;font-weight:750;color:#fff;line-height:1.25;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.card p{font-size:13.5px;color:var(--muted);margin-top:4px}
.meta{font-size:12px;color:var(--faint);margin-top:auto;padding-top:10px}
.chips{display:flex;gap:6px;flex-wrap:wrap;margin-top:10px}
.chip{font-size:11.5px;font-weight:700;padding:3px 10px;border-radius:999px;background:var(--surface2);
border:1px solid var(--line);color:var(--muted)}
.chip.lime{color:var(--lime);border-color:#3a5216}
.ours-label{display:inline-block;background:var(--lime);color:var(--on-lime);font-size:11px;font-weight:800;
padding:2px 8px;border-radius:999px;vertical-align:2px;margin-left:6px}
.feature{display:flex;gap:24px;background:linear-gradient(135deg,var(--surface2),var(--surface));
border:1px solid var(--line);border-radius:18px;padding:22px;margin-top:22px;align-items:center;flex-wrap:wrap}
.feature img.feature-thumb{flex:0 1 420px;width:420px;max-width:100%;height:auto;aspect-ratio:8/5;object-fit:cover;border-radius:14px}
.feature>div{flex:1 1 300px}
.feature h2{font-size:30px;font-weight:800;color:#fff;letter-spacing:-.5px}
.feature p{color:var(--muted);max-width:540px;margin-top:8px}
.btn{display:inline-block;background:var(--lime);color:var(--on-lime);text-decoration:none;font-weight:800;
padding:13px 28px;border-radius:999px;margin-top:16px;border:1.5px solid var(--lime);cursor:pointer;font-size:16px}
.btn:hover{background:var(--lime-dark)}
.btn.ghost{background:transparent;color:#fff;border-color:var(--line)}
.btn.ghost:hover{border-color:var(--lime);color:var(--lime)}
.btn.big{font-size:18px;padding:16px 36px}
.catlinks{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.catlinks a{border:1px solid var(--line);background:var(--surface);border-radius:999px;padding:8px 16px;
text-decoration:none;font-size:14px;font-weight:650;color:var(--muted)}
.catlinks a:hover{color:var(--lime);border-color:var(--lime)}
.cattiles{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
.cattile{position:relative;display:block;border-radius:13px;overflow:hidden;border:1px solid var(--line);text-decoration:none;transition:transform .15s,border-color .15s}
.cattile:hover{transform:translateY(-3px);border-color:var(--lime)}
.cattile img{width:100%;height:auto;display:block;aspect-ratio:8/5;object-fit:cover}
.cattile .catlabel{position:absolute;left:0;right:0;bottom:0;padding:26px 14px 11px;
background:linear-gradient(transparent,rgba(4,8,16,.92));color:#fff;font-weight:800;font-size:14.5px}
.cattile .catlabel small{display:block;font-weight:600;font-size:11.5px;color:var(--lime)}
.banner{display:flex;gap:20px;align-items:center;flex-wrap:wrap;border-radius:18px;padding:24px;margin-top:22px;
border:1px solid var(--line);background:linear-gradient(120deg,#123524,#0d2b3a)}
.banner h2{font-size:26px;font-weight:800;color:#fff}
.banner p{color:var(--muted);margin-top:6px;max-width:560px}
.banner .btn{margin-top:0;margin-left:auto}
.dropcard{display:flex;gap:16px;align-items:center;flex-wrap:wrap;background:var(--surface);
border:1px solid var(--line);border-radius:16px;padding:16px 20px;margin:6px 0 16px}
.dropcard .countdown{font:800 22px ui-monospace,Menlo,monospace;color:var(--lime)}
.faq{display:grid;grid-template-columns:1fr 1fr;gap:10px 26px;align-items:start}
.dropmail{background:linear-gradient(135deg,var(--surface2),var(--surface));border:1px solid var(--line);
border-radius:22px;padding:28px;margin-top:34px}
.dropmail .cd-pill{display:inline-block;border:1px solid #3a5216;color:var(--lime);font:700 12.5px ui-monospace,Menlo,monospace;
padding:5px 13px;border-radius:999px;background:rgba(163,230,53,.07)}
.dropmail h2{font-size:clamp(28px,5vw,38px);font-weight:850;color:#fff;letter-spacing:-.8px;line-height:1.12;margin-top:14px}
.dropmail h2 .lime{color:var(--lime);display:block}
.dropmail p{color:var(--muted);margin-top:10px}
.dropmail form{display:flex;gap:9px;margin-top:18px;flex-wrap:wrap}
.dropmail input{flex:1 1 240px;background:var(--bg2);border:1.5px solid var(--line);border-radius:999px;
padding:14px 20px;font-size:15.5px;color:#fff;outline:none;min-width:0}
.dropmail input:focus{border-color:var(--lime)}
.dropmail button{background:var(--lime);color:var(--on-lime);border:0;border-radius:999px;padding:14px 26px;
font-weight:800;font-size:15.5px;cursor:pointer}
.dropmail .fine{font-size:13px;color:var(--faint);margin-top:12px}
.dropmail .fine a{color:var(--lime)}
.filterrow{display:flex;gap:7px;flex-wrap:wrap;margin:12px 0 14px}
.fpill{background:var(--surface);border:1px solid var(--line);color:var(--muted);border-radius:999px;
padding:7px 15px;font:650 13.5px inherit;cursor:pointer}
.fpill:hover{color:#fff;border-color:var(--lime)}
.fpill.active{background:#fff;color:#0b1220;border-color:#fff;font-weight:800}
.mosaic{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.mcard{position:relative;min-width:0}
.mcard.big{grid-column:span 2;grid-row:span 2}
.mcard .mthumb{position:relative;display:block;border-radius:14px;overflow:hidden;border:1px solid var(--line)}
.mcard .mthumb img{width:100%;height:auto;display:block;aspect-ratio:8/5;object-fit:cover}
.mcard.big .mthumb,.mcard.big .mthumb img{height:100%}
.mcard.big .mthumb img{aspect-ratio:auto;min-height:100%}
.rankbadge{position:absolute;top:7px;left:7px;z-index:3;background:rgba(4,8,16,.72);color:#fff;
font-weight:800;font-size:12px;min-width:22px;height:22px;line-height:22px;text-align:center;border-radius:50%;padding:0 4px}
.sponlabel{position:absolute;top:8px;left:8px;z-index:3;background:rgba(4,8,16,.72);color:#fff;
font-size:11px;font-weight:700;padding:3px 10px;border-radius:999px}
.mcard .mname{display:block;font-size:13.5px;font-weight:700;color:#fff;text-decoration:none;margin-top:7px;
white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.mcard .mmeta{display:flex;align-items:center;gap:8px;font-size:12px;color:var(--faint);margin-top:3px}
.mcard .mmeta .upvote{min-width:0;padding:3px 9px;font-size:12px;border-radius:999px;margin-left:auto}
.mcard.big .mname{font-size:16px}
.faq h3{font-size:17px;font-weight:750;color:#fff;margin:20px 0 4px}
.faq p{color:var(--muted)}
.faq details{background:transparent;border-bottom:1px solid var(--line);border-radius:0;padding:2px 2px}
.faq summary{font-weight:750;color:#fff;cursor:pointer;padding:13px 0;list-style:none}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";float:right;color:var(--lime);font-size:20px;line-height:1}
.faq details[open] summary::after{content:"–"}
.faq details p{padding-bottom:14px}
.crumbs{font-size:13px;color:var(--muted);padding:18px 0 0}
.crumbs a{color:var(--lime);text-decoration:none}
.gamehead{display:flex;gap:26px;align-items:flex-start;padding:22px 0 6px;flex-wrap:wrap}
.gamehead img.game-thumb{flex:0 1 440px;width:440px;max-width:100%;height:auto;aspect-ratio:8/5;object-fit:cover;border-radius:18px;border:1px solid var(--line)}
.gamehead>div{flex:1 1 320px}
.gamehead h1{font-size:42px;font-weight:850;color:#fff;letter-spacing:-1px;line-height:1.1}
.lede{font-size:18px;color:var(--muted);max-width:640px;margin-top:10px}
.facts{display:flex;gap:28px;flex-wrap:wrap;border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:16px 0;margin:24px 0}
.facts div b{display:block;font-size:11.5px;color:var(--faint);text-transform:uppercase;letter-spacing:.6px}
.facts div span{font-weight:700;color:#fff}
.prose{max-width:740px}
.prose h2{font-size:23px;font-weight:800;color:#fff;margin:30px 0 8px}
.prose p{margin-bottom:12px;color:#c8d4e6}
.prose ul{margin:0 0 12px 20px;color:#c8d4e6}
.prose a{color:var(--lime)}
.rank{display:flex;gap:16px;align-items:flex-start;margin:18px 0}
.rank .num{flex:0 0 40px;font-size:32px;font-weight:850;color:var(--lime);text-align:center;padding-top:8px}
.rank .card{flex:1;max-width:560px}
.rank .why{color:#c8d4e6;max-width:720px;margin:8px 0 0 56px}
@media(max-width:640px){.rank .why{margin-left:0}}
footer{border-top:1px solid var(--line);margin-top:64px;padding:26px 0 38px;color:var(--muted);font-size:14px;background:var(--bg2)}
footer .cols{display:flex;gap:40px;flex-wrap:wrap;justify-content:space-between}
footer a{color:var(--lime);text-decoration:none}
.trend{border:1px solid var(--line);background:var(--surface);border-radius:16px;overflow:hidden}
.trend-row{display:flex;gap:14px;align-items:center;padding:12px 16px;border-bottom:1px solid var(--line)}
.trend-row:last-child{border-bottom:0}
.trend-row:hover{background:var(--surface2)}
.trend-row .main-link{display:flex;gap:14px;align-items:center;text-decoration:none;flex:1;min-width:0}
.trend .rank-num{font-size:24px;font-weight:850;color:var(--lime);flex:0 0 34px;text-align:center}
.trend .t-name{font-size:16.5px;font-weight:750;color:#fff}
.trend .t-desc{font-size:13px;color:var(--muted);display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:520px}
.trend .t-meta{font-size:12px;color:var(--faint)}
.trend img.t-thumb{flex:0 0 92px;width:92px;height:58px;object-fit:cover;border-radius:10px}
.trend .t-thumbwrap{position:relative;flex:0 0 92px}
.trend .t-thumbwrap .playpill{right:5px;bottom:5px;font-size:11px;padding:3px 9px}
.trend .plays{font-size:13px;font-weight:700;color:var(--muted);white-space:nowrap;text-align:right}
.upvote{background:var(--surface2);border:1px solid var(--line);color:var(--muted);border-radius:12px;
padding:8px 12px;font-weight:800;cursor:pointer;font-size:14px;min-width:64px}
.upvote:hover{border-color:var(--lime);color:var(--lime)}
.upvote.voted{background:var(--lime);color:var(--on-lime);border-color:var(--lime)}
.sharebar{display:flex;gap:8px;flex-wrap:wrap;margin-top:16px}
.sharebar a,.sharebar button{border:1.5px solid var(--line);background:var(--surface);border-radius:999px;
padding:8px 17px;font:650 14px inherit;text-decoration:none;cursor:pointer;color:#fff}
.sharebar a:hover,.sharebar button:hover{border-color:var(--lime);color:var(--lime)}
.countdown{font-weight:800;color:var(--lime)}
.plans{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;margin:20px 0}
.plan{border:1px solid var(--line);background:var(--surface);border-radius:16px;padding:22px}
.plan h3{font-size:20px;font-weight:800;color:#fff}
.plan .price{font-size:36px;font-weight:850;color:var(--lime);margin:8px 0}
.plan p{color:var(--muted)}
.langs{font-size:13px}.langs a{color:var(--lime);font-weight:700}
.stamp{display:none}
.postmark{display:none}
[hidden]{display:none!important}
@media(max-width:640px){.logo{font-size:20px}nav.main a{padding:6px 7px;font-size:12.5px}
nav.main a.hide-m{display:none}.hero{padding-top:20px}.gamehead h1{font-size:32px}
.dateline{font-size:10px}.grid{grid-template-columns:repeat(3,1fr);gap:8px}
.card{border-radius:11px}.card h3{font-size:12.5px}.card p{display:none}
.card .chips{display:none}.card .cardbody{padding:6px 8px 8px}
.card .playpill{font-size:10.5px;padding:3px 8px;right:5px;bottom:5px}
.favbtn{width:24px;height:24px;font-size:12.5px;top:5px;left:5px}
.herostrip{grid-template-columns:repeat(4,1fr);gap:7px}
.cattiles{grid-template-columns:repeat(4,1fr);gap:7px}
.cattile .catlabel{font-size:11px;padding:18px 8px 7px}
.cattile .catlabel small{font-size:9.5px}
.mosaic{grid-template-columns:repeat(3,1fr);gap:8px}
.mcard .mname{font-size:12px}.mcard.big .mname{font-size:13.5px}
.faq{grid-template-columns:1fr}
.dropmail{padding:20px}.dropmail form{flex-direction:column}
.dropmail button{width:100%}
.feature{padding:16px}.banner .btn{margin-left:0}
.trend-row{padding:10px;gap:9px}.trend .main-link{gap:9px}
.trend img.t-thumb,.trend .t-thumbwrap{flex-basis:64px;width:64px}
.trend img.t-thumb{height:42px}.trend .rank-num{flex-basis:22px;font-size:19px}
.trend .t-desc{display:none}.trend .plays{display:none}.upvote{min-width:52px;padding:7px 8px}}
"""

def page(title, desc, path, body, jsonld=None, lang="en", og_image=None):
    url = BASE + path
    ld = ""
    if jsonld:
        ld = '<script type="application/ld+json">' + json.dumps(jsonld) + "</script>"
    if path in ("/", "/de/", "/es/"):
        hreflang = (f'<link rel="alternate" hreflang="en" href="{BASE}/">'
                    f'<link rel="alternate" hreflang="de" href="{BASE}/de/">'
                    f'<link rel="alternate" hreflang="es" href="{BASE}/es/">'
                    f'<link rel="alternate" hreflang="x-default" href="{BASE}/">')
    else:
        hreflang = (f'<link rel="alternate" hreflang="en" href="{url}">'
                    f'<link rel="alternate" hreflang="en-US" href="{url}">'
                    f'<link rel="alternate" hreflang="x-default" href="{url}">')
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
{hreflang}
<meta name="robots" content="index,follow">
<meta name="author" content="Playpost">
<meta name="theme-color" content="#070b14">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Playpost">
<meta property="og:locale" content="en_US">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_image or BASE + '/og-image.png'}">
<meta property="og:image:width" content="{640 if og_image else 1200}">
<meta property="og:image:height" content="{400 if og_image else 630}">
<meta property="og:image:alt" content="Playpost — every daily game, one stop">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{og_image or BASE + '/og-image.png'}">
<link rel="apple-touch-icon" href="{BASE}/apple-touch-icon.png">
<link rel="manifest" href="{BASE}/manifest.json">
<link rel="alternate" type="application/rss+xml" title="Playpost — new daily games" href="{BASE}/feed.xml">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Crect x='8' y='8' width='84' height='84' fill='%23a3e635'/%3E%3Ctext x='50' y='72' font-size='62' font-family='Georgia' font-weight='bold' fill='%2316260a' text-anchor='middle'%3EP%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="{BASE}/style.css">
<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{GA}');</script>
{ld}
</head>
<body>
<header class="topbar"><div class="wrap topbar-in">
<a class="logo" href="{BASE}/">Play<span>post</span></a>
<nav class="main"><a href="{BASE}/#browse">Browse</a><a class="hide-m" href="{BASE}/advertise/">Advertise</a><a href="{BASE}/submit/">Submit</a><a class="cta hide-m" href="{BASE}/submit/">Submit your game</a>
<button type="button" class="search-icon" aria-label="Search daily games" onclick="ppSearch()">⌕</button></nav>
</div></header>
<div class="wrap"><div class="dateline"><span id="dateline">Today's edition</span><span id="edition"></span></div></div>
<main class="wrap">
{body}
</main>
<footer><div class="wrap cols">
<div><a class="logo" href="{BASE}/">Play<span>post</span></a>
<p style="margin-top:8px">Every daily game. One stop.<br>Free to play in your browser.<br>Playpost is not affiliated with the games it lists.</p>
<p class="langs" style="margin-top:10px"><a href="{BASE}/">English</a> · <a href="{BASE}/de/">Deutsch</a> · <a href="{BASE}/es/">Español</a></p></div>
<div><b style="color:#fff">Discover</b><br><a href="{BASE}/best-daily-games/">Best daily games</a><br><a href="{BASE}/games-like-wordle/">Games like Wordle</a><br><a href="{BASE}/games-like-krillion/">Games like Krillion</a><br><a href="{BASE}/phone-daily-games/">Phone games</a><br><a href="{BASE}/chromebook-daily-games/">Chromebook games</a><br><a href="{BASE}/ai-made-daily-games/">AI-made games</a></div>
<div><b style="color:#fff">Collections</b><br><a href="{BASE}/collections/five-minute-games/">Five-minute games</a><br><a href="{BASE}/collections/christmas-daily-games/">Christmas &amp; winter picks</a><br><a href="{BASE}/spotlight/">Creator spotlight</a><br><a href="{BASE}/feed.xml">RSS — The Friday Post</a></div>
<div><b style="color:#fff">Makers</b><br><a href="{BASE}/submit/">Submit a game — free</a><br><a href="{BASE}/advertise/">Advertise / Boost</a><br><a href="{BASE}/about/">About Playpost</a><br>Made by the team behind <a href="https://dharmeshtal85-blip.github.io/milepost-game/" rel="noopener">Milepost</a></div>
</div></footer>
<script>
(function(){{var d=new Date();var days=["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"];
var months=["January","February","March","April","May","June","July","August","September","October","November","December"];
document.getElementById("dateline").textContent=days[d.getDay()]+", "+months[d.getMonth()]+" "+d.getDate()+", "+d.getFullYear();
var ed=Math.floor((d-new Date(2026,0,1))/864e5)+1;
document.getElementById("edition").textContent="Edition No. "+ed;}})();
window.loadUpvotes=function(slugs){{var voted=[];try{{voted=JSON.parse(localStorage.getItem("pp_upvoted")||"[]");}}catch(e){{}}
slugs.forEach(function(slug){{fetch("https://abacus.jasoncameron.dev/info/playpost-dharmesh/"+slug+"-up")
.then(function(r){{return r.json()}}).then(function(d){{var n=(d&&d.value>0)?d.value:0;
document.querySelectorAll('[data-upcount="'+slug+'"]').forEach(function(el){{el.textContent=n;}});}}).catch(function(){{}});
if(voted.indexOf(slug)>-1)document.querySelectorAll('[data-upvote="'+slug+'"]').forEach(function(b){{b.classList.add("voted");}});}});}};
document.addEventListener("click",function(e){{var up=e.target.closest("[data-upvote]");
if(up){{var slug=up.getAttribute("data-upvote");var voted=[];try{{voted=JSON.parse(localStorage.getItem("pp_upvoted")||"[]");}}catch(err){{}}
if(voted.indexOf(slug)===-1){{voted.push(slug);try{{localStorage.setItem("pp_upvoted",JSON.stringify(voted));}}catch(err){{}}
fetch("https://abacus.jasoncameron.dev/hit/playpost-dharmesh/"+slug+"-up").then(function(r){{return r.json()}})
.then(function(d){{if(d&&d.value>0)document.querySelectorAll('[data-upcount="'+slug+'"]').forEach(function(el){{el.textContent=d.value;}});}}).catch(function(){{}});}}
document.querySelectorAll('[data-upvote="'+slug+'"]').forEach(function(b){{b.classList.add("voted");}});return;}}
var a=e.target.closest("[data-play]");if(!a)return;
try{{var recent=JSON.parse(localStorage.getItem("pp_recent")||"[]");
recent=[a.getAttribute("data-play")].concat(recent.filter(function(x){{return x!==a.getAttribute("data-play");}})).slice(0,8);
localStorage.setItem("pp_recent",JSON.stringify(recent));}}catch(err){{}}
var u="https://abacus.jasoncameron.dev/hit/playpost-dharmesh/"+a.getAttribute("data-play");
try{{if(navigator.sendBeacon){{navigator.sendBeacon(u);}}else{{fetch(u,{{keepalive:true,mode:"no-cors"}});}}}}catch(_){{
try{{fetch(u,{{keepalive:true,mode:"no-cors"}});}}catch(__){{}}}}}});
window.ppSearch=function(){{var i=document.getElementById("pp-search");
if(i){{i.scrollIntoView({{behavior:"smooth",block:"center"}});setTimeout(function(){{i.focus();}},350);}}
else location.href="{BASE}/#search";}};
window.ppFavs=function(){{try{{return JSON.parse(localStorage.getItem("pp_favs")||"[]");}}catch(e){{return[];}}}};
window.ppMarkFavs=function(){{var f=ppFavs();
document.querySelectorAll("[data-fav]").forEach(function(b){{
b.classList.toggle("faved",f.indexOf(b.getAttribute("data-fav"))>-1);
b.textContent=f.indexOf(b.getAttribute("data-fav"))>-1?"♥":"♡";}});}};
document.addEventListener("click",function(e){{var b=e.target.closest("[data-fav]");if(!b)return;
e.preventDefault();e.stopPropagation();var slug=b.getAttribute("data-fav");var f=ppFavs();
f=f.indexOf(slug)>-1?f.filter(function(x){{return x!==slug;}}):[slug].concat(f);
try{{localStorage.setItem("pp_favs",JSON.stringify(f));}}catch(err){{}}
ppMarkFavs();document.dispatchEvent(new CustomEvent("pp-favs"));}});
document.addEventListener("DOMContentLoaded",ppMarkFavs);
function copyShare(btn){{var t=btn.getAttribute("data-copy");
if(navigator.clipboard){{navigator.clipboard.writeText(t).then(function(){{btn.textContent="Copied!";}});}}}}
</script>
</body>
</html>"""

def stamp(g):
    color = CAT_COLORS[g["category"]]
    return f'<div class="stamp" style="background:{color}" aria-hidden="true">{esc(g["name"][0])}</div>'

def thumb_url(g):
    return f'{BASE}/assets/thumbs/{g["slug"]}.webp'

def thumb_img(g, cls="thumb", eager=False):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img class="{cls}" src="{thumb_url(g)}" width="640" height="400" {load} '
            f'alt="{esc(g["name"])} — daily game artwork">')

def input_tag(g):
    return {"phone": "Phone-friendly", "keyboard": "Keyboard",
            "both": "Phone + keyboard"}.get(g.get("input", "both"), "Phone + keyboard")

def sharebar(text, url):
    import urllib.parse as _u
    t = _u.quote(text); u = _u.quote(url)
    return (f'<div class="sharebar"><a href="https://wa.me/?text={t}%20{u}" rel="noopener">Share on WhatsApp</a>'
            f'<a href="https://twitter.com/intent/tweet?text={t}&url={u}" rel="noopener">Share on X</a>'
            f'<button type="button" data-copy="{esc(text)} {esc(url)}" onclick="copyShare(this)">Copy link</button></div>')

def card(g):
    ours = '<span class="ours-label">Our game</span>' if g.get("ours") else ""
    phone = input_tag(g)
    return (f'<div class="card"><button type="button" class="favbtn" data-fav="{g["slug"]}" '
            f'aria-label="Save {esc(g["name"])} to favourites">♡</button>'
            f'<a class="thumbwrap" href="{BASE}/games/{g["slug"]}/">{thumb_img(g)}'
            f'<span class="playpill">Play ↗</span></a>'
            f'<a class="cardbody-link" href="{BASE}/games/{g["slug"]}/"><div class="cardbody">'
            f'<h3>{esc(g["name"])}{ours}</h3><p>{esc(g["description"])}</p>'
            f'<div class="chips"><span class="chip lime">{esc(g["category"])}</span>'
            f'<span class="chip">~{g["minutes"]} min</span><span class="chip">{phone}</span></div>'
            f'</div></a></div>')

def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        f.write(content)

# ---- homepage ----
ours = next(g for g in GAMES if g.get("ours"))
picks = [g for g in GAMES if g.get("pick") and not g.get("ours")]
newest = sorted(GAMES, key=lambda g: g.get("added",""), reverse=True)[:8]
faq = [
    ("What is a daily game?", "A daily game gives everyone the same puzzle once a day, then resets at midnight. Wordle is the famous example. Because everyone plays the same puzzle, scores are easy to compare and share — and because there is only one a day, it takes minutes, not hours."),
    ("Are all the games on Playpost free?", "Yes. Every game listed here can be played free in your browser with no download. A few offer optional paid extras on their own sites, and each listing says so."),
    ("Do I need an account?", "Not for Playpost — there is nothing to sign up for here. A handful of listed games (the LinkedIn and some New York Times ones) ask for their own free account on their site."),
    ("How do I get my daily game listed?", "Listing is free. Head to the submit page and send us your game's link, a one-line description and its category. If it is a real daily game that plays free in the browser, it goes in."),
    ("When do the puzzles reset?", "Each game keeps its own schedule — most reset at midnight in their home timezone, so a fresh puzzle is usually waiting every morning wherever you are."),
]
def mcard(g, rank=None, big=False, sponsored=False):
    badge = ('<span class="sponlabel">Sponsored</span>' if sponsored
             else f'<span class="rankbadge">{rank}</span>')
    return (f'<div class="mcard{" big" if big else ""}">'
            f'<button type="button" class="favbtn" data-fav="{g["slug"]}" '
            f'aria-label="Save {esc(g["name"])} to favourites" style="left:auto;right:7px">♡</button>'
            f'<a class="mthumb" href="{BASE}/games/{g["slug"]}/">{badge}{thumb_img(g, eager=big)}'
            f'<span class="playpill">Play ↗</span></a>'
            f'<a class="mname" href="{BASE}/games/{g["slug"]}/">{esc(g["name"])}</a>'
            f'<div class="mmeta"><span data-plays="{g["slug"]}"></span>'
            f'<span>{input_tag(g)}</span>'
            f'<button type="button" class="upvote" data-upvote="{g["slug"]}" aria-label="Upvote {esc(g["name"])}">▲ <span data-upcount="{g["slug"]}">·</span></button></div></div>')
trend_fallback = mcard(ours, big=True, sponsored=True) + "".join(
    mcard(g, i + 1) for i, g in enumerate(picks[:9]))
body = f"""
<section class="hero">
<h1>Free daily games.<br>Find one. <span class="lime">Play it.</span></h1>
<p>{len(GAMES)} free daily games in one place — word puzzles, geography, rare-answer games, sports grids and more. One puzzle a day, each. No download, no sign-up.</p>
<div class="searchbar"><input id="pp-search" type="search" placeholder="Search daily games… try Wordle, geography, movies" aria-label="Search daily games" autocomplete="off"></div>
<div class="hero-btns"><button type="button" class="btn" id="surprise-btn" style="margin-top:0">🎲 Surprise me</button><a class="btn ghost" href="{BASE}/phone-daily-games/" style="margin-top:0">Browse phone games</a></div>
<div id="search-results" hidden><h2 class="section" style="text-align:left">Search results</h2><p class="section-note" id="search-note" style="text-align:left"></p><div class="grid" id="search-grid" style="text-align:left"></div></div>
<div class="herostrip">{''.join(f'<a href="{BASE}/games/{g["slug"]}/" aria-label="{esc(g["name"])}">{thumb_img(g, eager=(i == 0))}</a>' for i, g in enumerate([ours] + picks[:3]))}</div>
<div>{sharebar("Every daily game in one place — Wordle, Krillion, Connections and 58 more, free:", BASE + "/")}</div>
</section>
<div class="feature">{thumb_img(ours, "feature-thumb", eager=True)}<div>
<h2>{esc(ours["name"])}<span class="ours-label">Sponsored — our game</span></h2>
<p>{esc(ours["description"])} {esc(ours["how"])}</p>
<a class="btn" href="{ours["url"]}" rel="noopener" data-play="milepost">Play today's Milepost</a>
<a class="btn ghost" href="{BASE}/games/milepost/">About the game</a>
</div></div>

<div id="jumpback" hidden><h2 class="section">Welcome back — jump back in</h2>
<p class="section-note">Games you played from Playpost recently.</p>
<div class="grid" id="jumpback-grid"></div></div>
<div id="because" hidden><h2 class="section" id="because-title">Because you played</h2>
<p class="section-note">More in the same section, fresh puzzle waiting.</p>
<div class="grid" id="because-grid"></div></div>
<div id="favourites" hidden><h2 class="section">Your favourites</h2>
<p class="section-note">Games you saved with the heart button.</p>
<div class="grid" id="favourites-grid"></div></div>
<h2 class="section" id="browse">Browse categories</h2>
<p class="section-note">Pick a section. Every game is free and resets daily.</p>
<div class="cattiles">{''.join(f'<a class="cattile" href="{BASE}/categories/{slugify(c)}/">{thumb_img(next((g for g in GAMES if g["category"] == c and g.get("pick")), next(g for g in GAMES if g["category"] == c)))}<span class="catlabel">{esc(c)}<small>{sum(1 for g in GAMES if g["category"] == c)} daily games</small></span></a>' for c in CATS)}</div>
<h2 class="section">Today's drop</h2>
<div class="dropcard"><div><b style="color:#fff">Next drop in</b><br><span style="color:var(--muted);font-size:14px">New games drop daily at 6 AM Pacific. Five picks for today:</span></div><span class="countdown" id="drop-countdown" style="margin-left:auto">…</span></div>
<div class="grid" id="drop-grid"></div>
<div class="section-head"><h2>Trending</h2><a href="{BASE}/best-daily-games/">Full chart →</a></div>
<div class="filterrow" id="trend-filter">
<button type="button" class="fpill active" data-tfilter="all">All games</button>
<button type="button" class="fpill" data-tfilter="phone">📱 Phone-friendly</button></div>
<div class="filterrow" id="trend-sort" style="margin-top:-6px">
<button type="button" class="fpill active" data-tsort="plays">Most played</button>
<button type="button" class="fpill" data-tsort="upvotes">Most upvoted</button>
<button type="button" class="fpill" data-tsort="newest">Newest</button></div>
<p class="section-note" style="margin-top:0">Ranked by real plays sent from Playpost — counts are all-time and the chart is young, so every Play click counts.</p>
<div class="mosaic" id="trending-list">{trend_fallback}</div>
<div class="banner"><div><h2>Can't pick? Surprise me 🎲</h2><p>One tap, one random daily game. Your next morning ritual might be hiding in here.</p></div><button type="button" class="btn" id="surprise-btn-2">Surprise me</button></div>
<div class="banner" style="background:linear-gradient(120deg,#3a1230,#123524)"><div><h2>🎄 Christmas &amp; winter picks</h2><p>Cozy daily games for December mornings — five-minute puzzles to play with a hot drink.</p></div><a class="btn" href="{BASE}/collections/christmas-daily-games/">See the picks</a></div>
<h2 class="section">Popular searches</h2>
<div class="catlinks"><a href="{BASE}/best-daily-games/">Best daily games</a><a href="{BASE}/games-like-wordle/">Games like Wordle</a><a href="{BASE}/games-like-krillion/">Games like Krillion</a><a href="{BASE}/phone-daily-games/">Phone games</a><a href="{BASE}/chromebook-daily-games/">Chromebook games</a><a href="{BASE}/ai-made-daily-games/">AI-made games</a><a href="{BASE}/collections/five-minute-games/">Five-minute games</a></div>
<h2 class="section">Editor's picks</h2>
<p class="section-note">The daily games we would hand to a friend first.</p>
<div class="grid">{''.join(card(g) for g in picks)}</div>
<h2 class="section">Browse by section</h2>
<div class="catlinks">{''.join(f'<a href="{BASE}/categories/{slugify(c)}/">{esc(c)} ({sum(1 for g in GAMES if g["category"]==c)})</a>' for c in CATS)}</div>
<h2 class="section">Start here</h2>
<p class="section-note">New to daily games, or finished today's puzzle already?</p>
<div class="catlinks"><a href="{BASE}/best-daily-games/">Best daily games to play today</a><a href="{BASE}/games-like-krillion/">Games like Krillion</a><a href="{BASE}/games-like-wordle/">Games like Wordle</a></div>
"""
for c in CATS:
    games = [g for g in GAMES if g["category"] == c]
    body += (f'<h2 class="section">{esc(c)}</h2><p class="section-note">{len(games)} daily games</p>'
             f'<div class="grid">{"".join(card(g) for g in games)}</div>')
body += f"""
<div class="dropmail">
<span class="cd-pill">● Next drop in <span id="drop-countdown-2">…</span></span>
<h2>Never miss<span class="lime">a drop.</span></h2>
<p><b style="color:#fff">The Friday Post</b> — the week's best daily games, by email every Friday.</p>
<form id="friday-form"><input type="email" id="friday-email" placeholder="Your email" aria-label="Your email" required>
<button type="submit">Sign me up</button></form>
<p class="fine">One email a week. Unsubscribe anytime. Signing up opens your email app to confirm — or follow the <a href="{BASE}/feed.xml">RSS feed</a> instead.</p>
</div>
<div class="section-head"><h2>Newest</h2><a href="#browse">Browse all →</a></div>
<p class="section-note">Fresh stamps in the album.</p>
<div class="grid">{''.join(card(g) for g in newest)}</div>
<h2 class="section">Creator spotlight</h2>
<p class="section-note">The makers behind the morning ritual.</p>
<div class="feature">{thumb_img(ours, "feature-thumb")}<div>
<h2>Dharmesh Talpada — maker of Milepost</h2>
<p>Dharmesh builds Milepost, the daily rare-answer road trip, and Playpost itself. His rule for both: one puzzle a day, free in the browser, no download. Made a daily game of your own? The spotlight is free while Playpost grows.</p>
<a class="btn ghost" href="{BASE}/spotlight/">Get featured</a>
</div></div>
<h2 class="section">Questions, answered</h2>
<div class="faq">{''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in faq)}</div>
<div class="feature"><div>
<h2>Made a daily game?</h2>
<p>List it on Playpost for free and put it in front of people who play a puzzle every single morning.</p>
<a class="btn" href="{BASE}/submit/">Submit your game</a>
</div></div>
"""
games_js = json.dumps([{"slug": g["slug"], "name": g["name"], "category": g["category"],
                        "description": g["description"], "minutes": g["minutes"],
                        "input": input_tag(g), "phone": g.get("input") != "keyboard",
                        "added": g.get("added", ""), "pick": bool(g.get("pick")),
                        "ours": bool(g.get("ours"))} for g in GAMES])
body += """
<script>
var PP_GAMES=__GAMES_JSON__;
(function(){
function pacificParts(d){var f=new Intl.DateTimeFormat("en-US",{timeZone:"America/Los_Angeles",year:"numeric",month:"2-digit",day:"2-digit",hour:"2-digit",minute:"2-digit",second:"2-digit",hour12:false});
var o={};f.formatToParts(d).forEach(function(x){o[x.type]=x.value});return o;}
function dropDate(){var p=pacificParts(new Date());var d=new Date(Date.UTC(+p.year,+p.month-1,+p.day));
if(+p.hour<6)d.setUTCDate(d.getUTCDate()-1);return d;}
function seedRand(seed){return function(){seed=(seed*1103515245+12345)%2147483648;return seed/2147483648;};}
function cardHtml(g){return '<div class="card"><button type="button" class="favbtn" data-fav="'+g.slug+'" aria-label="Save '+g.name+' to favourites">♡</button><a class="thumbwrap" href="__BASE__/games/'+g.slug+'/"><img class="thumb" src="__BASE__/assets/thumbs/'+g.slug+'.webp" width="640" height="400" loading="lazy" alt="'+g.name+' — daily game artwork"><span class="playpill">Play ↗</span></a><a class="cardbody-link" href="__BASE__/games/'+g.slug+'/"><div class="cardbody"><h3>'+g.name+'</h3><p>'+g.description+'</p><div class="chips"><span class="chip lime">'+g.category+'</span><span class="chip">~'+g.minutes+' min</span><span class="chip">'+g.input+'</span></div></div></a></div>';}
function renderFavs(){var f=ppFavs().map(bySlug).filter(Boolean);var box=document.getElementById("favourites");
if(!box)return;box.hidden=!f.length;
document.getElementById("favourites-grid").innerHTML=f.map(cardHtml).join("");ppMarkFavs();}
document.addEventListener("pp-favs",renderFavs);
function bySlug(slug){for(var i=0;i<PP_GAMES.length;i++)if(PP_GAMES[i].slug===slug)return PP_GAMES[i];return null;}
function surprise(){var g=PP_GAMES[Math.floor(Math.random()*PP_GAMES.length)];location.href="__BASE__/games/"+g.slug+"/";}
["surprise-btn","surprise-btn-2"].forEach(function(id){var b=document.getElementById(id);if(b)b.addEventListener("click",surprise);});
renderFavs();
if(location.hash==="#search"){setTimeout(function(){ppSearch();},300);}
var ff=document.getElementById("friday-form");
if(ff)ff.addEventListener("submit",function(e){e.preventDefault();
var em=document.getElementById("friday-email").value.trim();
location.href="mailto:?subject="+encodeURIComponent("Subscribe me to The Friday Post")+
"&body="+encodeURIComponent("Please add "+em+" to The Friday Post — the week's best daily games, every Friday.");});
var searchInput=document.getElementById("pp-search");
if(searchInput){searchInput.addEventListener("input",function(){
var q=searchInput.value.trim().toLowerCase();var box=document.getElementById("search-results");
if(!q){box.hidden=true;return;}
var hits=PP_GAMES.filter(function(g){return (g.name+" "+g.category+" "+g.description).toLowerCase().indexOf(q)>-1;});
box.hidden=false;
document.getElementById("search-note").textContent=hits.length?hits.length+" game"+(hits.length>1?"s":"")+" found":"No games match — try a category like word, geography or movies.";
document.getElementById("search-grid").innerHTML=hits.slice(0,12).map(cardHtml).join("");});
searchInput.addEventListener("keydown",function(e){if(e.key==="Enter"){var first=document.querySelector("#search-grid .card");if(first)location.href=first.href;}});}
try{var recent=JSON.parse(localStorage.getItem("pp_recent")||"[]");
var recentGames=recent.map(bySlug).filter(Boolean);
if(recentGames.length){document.getElementById("jumpback").hidden=false;
document.getElementById("jumpback-grid").innerHTML=recentGames.slice(0,4).map(cardHtml).join("");
var last=recentGames[0];
var similar=PP_GAMES.filter(function(g){return g.category===last.category&&recent.indexOf(g.slug)===-1;}).slice(0,4);
if(similar.length){document.getElementById("because").hidden=false;
document.getElementById("because-title").textContent="Because you played "+last.name;
document.getElementById("because-grid").innerHTML=similar.map(cardHtml).join("");}}}catch(e){}
var dd=dropDate();var seed=dd.getUTCFullYear()*10000+(dd.getUTCMonth()+1)*100+dd.getUTCDate();
var rnd=seedRand(seed);var pool=PP_GAMES.slice();
for(var i=pool.length-1;i>0;i--){var j=Math.floor(rnd()*(i+1));var t=pool[i];pool[i]=pool[j];pool[j]=t;}
var drop=pool.slice(0,5);
document.getElementById("drop-grid").innerHTML=drop.map(function(g){
return cardHtml(g);}).join("");
function tick(){var now=new Date();var p=pacificParts(now);
var ptNow=Date.UTC(+p.year,+p.month-1,+p.day,+p.hour,+p.minute,+p.second);
var offset=ptNow-now.getTime();
var next=Date.UTC(+p.year,+p.month-1,+p.day,6,0,0);
if(ptNow>=next)next+=864e5;
var diff=(next-offset)-now.getTime();
var h=Math.floor(diff/36e5),m=Math.floor(diff%36e5/6e4),sec=Math.floor(diff%6e4/1e3);
["drop-countdown","drop-countdown-2"].forEach(function(id){
var el=document.getElementById(id);if(el)el.textContent=h+"h "+m+"m "+sec+"s";});}
tick();setInterval(tick,1000);
// trending mosaic with filter + sort (real all-time counts, no fake time windows)
var tState={filter:"all",sort:"plays",counts:null,upcounts:null};
function mcardHtml(g,rank,big,sponsored){
return '<div class="mcard'+(big?" big":"")+'"><button type="button" class="favbtn" data-fav="'+g.slug+'" aria-label="Save '+g.name+' to favourites" style="left:auto;right:7px">♡</button>'+
'<a class="mthumb" href="__BASE__/games/'+g.slug+'/">'+(sponsored?'<span class="sponlabel">Sponsored</span>':'<span class="rankbadge">'+rank+'</span>')+
'<img src="__BASE__/assets/thumbs/'+g.slug+'.webp" width="640" height="400" loading="lazy" alt="'+g.name+' — daily game artwork"><span class="playpill">Play ↗</span></a>'+
'<a class="mname" href="__BASE__/games/'+g.slug+'/">'+g.name+'</a>'+
'<div class="mmeta"><span>'+((tState.counts&&tState.counts[g.slug])||0)+' plays</span><span>'+g.input+'</span>'+
'<button type="button" class="upvote" data-upvote="'+g.slug+'" aria-label="Upvote '+g.name+'">▲ <span data-upcount="'+g.slug+'">·</span></button></div></div>';}
function renderTrend(){
var ours=PP_GAMES.filter(function(g){return g.ours;})[0];
var pool=PP_GAMES.filter(function(g){return !g.ours&&(tState.filter==="all"||g.phone);});
var counts=tState.counts||{},ups=tState.upcounts||{};
pool.sort(function(a,b){
if(tState.sort==="upvotes")return (ups[b.slug]||0)-(ups[a.slug]||0)||(counts[b.slug]||0)-(counts[a.slug]||0);
if(tState.sort==="newest")return (b.added||"").localeCompare(a.added||"")||(b.pick-a.pick);
return (counts[b.slug]||0)-(counts[a.slug]||0)||(b.pick-a.pick);});
var top=pool.slice(0,9);
document.getElementById("trending-list").innerHTML=
(ours?mcardHtml(ours,null,true,true):"")+top.map(function(g,i){return mcardHtml(g,i+1,false,false);}).join("");
loadUpvotes(top.concat(ours?[ours]:[]).map(function(g){return g.slug;}));ppMarkFavs();}
function fetchCounts(suffix,cb){
var out={},done=0;
PP_GAMES.forEach(function(g){fetch("https://abacus.jasoncameron.dev/info/playpost-dharmesh/"+g.slug+suffix)
.then(function(r){return r.json()}).then(function(d){out[g.slug]=(d&&d.value>0)?d.value:0;})
.catch(function(){out[g.slug]=0;}).finally(function(){if(++done===PP_GAMES.length)cb(out);});});}
document.querySelectorAll("[data-tfilter]").forEach(function(b){b.addEventListener("click",function(){
document.querySelectorAll("[data-tfilter]").forEach(function(x){x.classList.remove("active");});
b.classList.add("active");tState.filter=b.getAttribute("data-tfilter");renderTrend();});});
document.querySelectorAll("[data-tsort]").forEach(function(b){b.addEventListener("click",function(){
document.querySelectorAll("[data-tsort]").forEach(function(x){x.classList.remove("active");});
b.classList.add("active");tState.sort=b.getAttribute("data-tsort");
if(tState.sort==="upvotes"&&!tState.upcounts){fetchCounts("-up",function(u){tState.upcounts=u;renderTrend();});}
else renderTrend();});});
var cache=null;try{cache=JSON.parse(sessionStorage.getItem("pp_counts")||"null");}catch(e){}
if(cache&&Date.now()-cache.t<6e5){tState.counts=cache.counts;renderTrend();}
else fetchCounts("",function(counts){tState.counts=counts;
try{sessionStorage.setItem("pp_counts",JSON.stringify({t:Date.now(),counts:counts}));}catch(e){}
renderTrend();});
})();
</script>
""".replace("__GAMES_JSON__", games_js).replace("__BASE__", BASE)
ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": "Playpost",
       "url": BASE + "/", "description": "Every daily game. One stop."},
      {"@context": "https://schema.org", "@type": "ItemList", "name": "Daily games on Playpost",
       "numberOfItems": len(GAMES),
       "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": g["name"],
                            "url": f'{BASE}/games/{g["slug"]}/'} for i, g in enumerate(GAMES)]},
      {"@context": "https://schema.org", "@type": "FAQPage",
       "mainEntity": [{"@type": "Question", "name": q,
                       "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
write("index.html", page("Playpost — Every Daily Game. One Stop.",
      f"{len(GAMES)} free daily games in one place: Wordle-style word puzzles, geography, rare-answer games, sports grids and more. One puzzle a day, each.",
      "/", body, ld))

# ---- game pages ----
for g in GAMES:
    similar = [x for x in GAMES if x["category"] == g["category"] and x["slug"] != g["slug"]][:4]
    ours = '<span class="ours-label">Our game</span>' if g.get("ours") else ""
    b = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / <a href="{BASE}/categories/{slugify(g['category'])}/">{esc(g['category'])}</a> / {esc(g['name'])}</div>
<div class="gamehead">{thumb_img(g, "game-thumb", eager=True)}<div>
<h1>{esc(g['name'])}{ours}</h1>
<p class="lede">{esc(g['description'])}</p>
<div class="chips"><span class="chip lime">{esc(g['category'])}</span><span class="chip">~{g['minutes']} min</span><span class="chip">{input_tag(g)}</span><span class="chip">{esc(g['free'])}</span></div>
<a class="btn big" href="{g['url']}" rel="noopener" data-play="{g['slug']}">▶ Play on {esc(g['url'].split('/')[2])}</a>
<button type="button" class="upvote" data-upvote="{g['slug']}" style="margin-left:10px;vertical-align:2px" aria-label="Upvote {esc(g['name'])}">▲ <span data-upcount="{g['slug']}">·</span></button>
<div class="meta" id="playcount"></div>
{sharebar(f"Today's daily game: {g['name']} — {g['description']}", BASE + '/games/' + g['slug'] + '/')}
</div></div>
<div class="facts">
<div><b>Section</b><span>{esc(g['category'])}</span></div>
<div><b>Time to play</b><span>About {g['minutes']} minutes</span></div>
<div><b>Plays best with</b><span>{input_tag(g)}</span></div>
<div><b>Cost</b><span>{esc(g['free'])}</span></div>
<div><b>New puzzle</b><span>Every day</span></div>
</div>
<div class="prose">
<h2>How {esc(g['name'])} works</h2>
<p>{esc(g['how'])}</p>
<p>{esc(g['name'])} is a daily game, which means everyone gets the same puzzle and it resets once a day. It plays free in your browser — no download, and the Play button above takes you straight to the game on its own site.</p>
<p>Looking for more like this? See our <a href="{BASE}/best-daily-games/">best daily games to play today</a>{' and <a href="' + BASE + '/games-like-krillion/">rare-answer games like Krillion</a>' if g['category'] == 'Rare answers' else ''}{' and <a href="' + BASE + '/games-like-wordle/">daily word games like Wordle</a>' if g['category'] == 'Word' else ''}.</p>
</div>
<script>loadUpvotes(["{g['slug']}"]);fetch("https://abacus.jasoncameron.dev/info/playpost-dharmesh/{g['slug']}").then(function(r){{return r.json()}}).then(function(d){{if(d&&d.value>0){{document.getElementById("playcount").textContent=d.value+" plays via Playpost so far";}}}}).catch(function(){{}});</script>
<h2 class="section">More {esc(g['category'].lower())} games</h2>
<div class="grid">{''.join(card(x) for x in similar)}</div>
"""
    ld = [{"@context": "https://schema.org", "@type": "VideoGame", "name": g["name"],
          "url": g["url"], "description": g["description"], "genre": g["category"],
          "gamePlatform": "Web browser", "isAccessibleForFree": True,
          "image": thumb_url(g),
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}},
          breadcrumbs([("Front page", "/"), (g["category"], f"/categories/{slugify(g['category'])}/"),
                       (g["name"], f"/games/{g['slug']}/")])]
    write(f"games/{g['slug']}/index.html",
          page(f"{g['name']} — Play the Daily Game Free | Playpost",
               f"{g['description']} Play {g['name']} free in your browser, one puzzle a day.",
               f"/games/{g['slug']}/", b, ld, og_image=thumb_url(g)))

# ---- category pages ----
CAT_BLURB = {
    "Rare answers": "Prompts where the obvious answer scores least. Think sideways, score big.",
    "Word": "Letters, clues and hidden words — the classic daily ritual.",
    "Logic": "Grids, queens, paths and equations. Pure reasoning, a few minutes a day.",
    "Geography": "Countries, flags, silhouettes and street corners from all over the map.",
    "Movies and music": "Name the film, name the song, name the face — from the smallest clue.",
    "Sports": "Grids and guessing games for people who know the roster by heart.",
    "Trivia and guessing": "Photos, prices, dishes and categories. How close can you get?",
    "Fandom": "Daily guessing games built around the worlds fans live in.",
}
for c in CATS:
    games = [g for g in GAMES if g["category"] == c]
    b = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / {esc(c)}</div>
<section class="hero"><h1>{esc(c)} daily games</h1><p>{esc(CAT_BLURB[c])}</p></section>
<div class="grid">{''.join(card(g) for g in games)}</div>
<h2 class="section">Other sections</h2>
<div class="catlinks">{''.join(f'<a href="{BASE}/categories/{slugify(x)}/">{esc(x)}</a>' for x in CATS if x != c)}</div>
"""
    write(f"categories/{slugify(c)}/index.html",
          page(f"{c} Daily Games — Free to Play | Playpost",
               f"{len(games)} free {c.lower()} daily games. {CAT_BLURB[c]}",
               f"/categories/{slugify(c)}/", b,
               breadcrumbs([("Front page", "/"), (c, f"/categories/{slugify(c)}/")])))

# ---- SEO listicle pages ----
BY_SLUG = {g["slug"]: g for g in GAMES}
LISTICLES = [
    {
        "slug": "best-daily-games",
        "title": "Best Daily Games to Play Today — Free, One Puzzle a Day | Playpost",
        "desc": "The best daily games to play today: Wordle, Krillion, Connections, Queens, Globle and more. Free in your browser, one puzzle a day, a few minutes each.",
        "h1": "The best daily games to play today",
        "intro": [
            "A daily game gives everyone the same puzzle once a day, then resets. That one rule turns a two-minute puzzle into a morning ritual: you can compare scores with friends, keep a streak alive, and never fall into a three-hour gaming hole.",
            "There are hundreds of daily games now, so we keep this list short. These are the ten we would hand to a friend first — a mix of word puzzles, rare-answer games, logic, geography, movies and sports. Every one is free, plays in the browser, and takes just a few minutes. Start at the top or pick the section that sounds like you.",
        ],
        "items": [
            ("milepost", "Our own game, so take the ranking with a pinch of salt — but it earns its place. Seven prompts, 25 seconds each, and the rarer your answer the further you drive across America, collecting postcard stamps from Chicago to the Pacific. If you like Krillion, this is the road-trip version."),
            ("wordle", "The game that started the daily craze. Guess the five-letter word in six tries, with coloured tiles telling you how close you are. Two minutes, every morning, still undefeated as a ritual."),
            ("krillion", "The rare-answer game that launched a wave of imitators. Seven prompts, and the deeper and rarer your answer, the further you sink. The obvious answer is the worst one — that twist is the whole fun."),
            ("connections", "Sixteen words, four hidden groups of four. It looks easy until the red herrings show up. The daily argument-starter: everyone thinks their grouping is the obvious one."),
            ("queens", "LinkedIn's logic gem. Place one queen in every row, column and colour region, with no two queens touching. Pure deduction, no guessing, deeply satisfying to crack."),
            ("globle", "Guess the mystery country and the globe heats up as your guesses get closer. A geography lesson disguised as a game — you will learn where countries actually are."),
            ("framed", "Name the movie from a single still. Wrong guesses reveal new frames. Film buffs finish in one; the rest of us enjoy the slow reveal."),
            ("immaculate-grid", "The baseball grid that took over sports group chats. Fill a three-by-three grid with players who match both the row and column clues — rarity scores reward the deep cuts."),
            ("boreen", "Ireland's answer to Krillion: seven questions a day, and rarer answers travel further down an Irish road. Warm, funny, and quietly competitive."),
            ("squaredle", "Find every word hiding in a daily letter grid, Boggle style. The most moreish word hunt on this list — clearing the whole grid feels great."),
        ],
        "faq": [
            ("What is the best daily game for beginners?", "Start with Wordle for words or Globle for geography — both take two minutes and explain themselves. If you want something with a twist, Milepost and Krillion reward unusual answers instead of correct ones, which makes them forgiving for beginners."),
            ("Are these daily games really free?", "Yes. Every game on this list plays free in your browser with no download. A few offer optional paid extras on their own sites, but the daily puzzle itself is free."),
            ("How long does a daily game take?", "Most take two to five minutes. That is the point of the format: one puzzle, a coffee, done until tomorrow."),
            ("When do daily games reset?", "Each game keeps its own schedule, usually midnight in its home timezone. In practice, a fresh puzzle is waiting every morning wherever you live."),
        ],
    },
    {
        "slug": "games-like-krillion",
        "title": "Games Like Krillion — Rare-Answer Daily Games | Playpost",
        "desc": "Love Krillion? Play more rare-answer daily games: Milepost, Boreen, Icillion, Carillion and Noillirk. Free in your browser, one set of prompts a day.",
        "h1": "Games like Krillion: rare-answer daily games",
        "intro": [
            "Krillion flipped trivia on its head: seven prompts a day, and the rarer your valid answer, the deeper you sink. The obvious answer everyone thinks of scores almost nothing, so the game rewards the strange corner of your brain.",
            "A whole family of games now plays with that idea — road trips, icebergs, Irish lanes, car trivia, and one that runs the scoring in reverse. If Krillion is part of your morning, these five belong next to it. Playpost is not affiliated with Krillion; we just list the games we play.",
        ],
        "items": [
            ("milepost", "Our game, and the closest cousin on this list: seven prompts, 25 seconds each, and rarer answers drive you further across America — past Chicago and the Grand Canyon toward the Pacific. A Passenger of the Day doubles one category, and landmarks you reach become postcard stamps. Full disclosure: we made it, and we play it daily."),
            ("boreen", "Ireland's rare-answer drive. Seven questions a day, and the rarer your answer the further you travel down a country road, from robin to golden eagle. The prompts have a lovely Irish flavour without ever locking out the rest of us."),
            ("icillion", "Rare answers slide you down an iceberg, one prompt at a time. The cold, clean presentation makes every deep answer feel like a dive — a great pick if you like Krillion's sense of depth."),
            ("carillion", "The rare-answer formula aimed at car people. Daily prompts about models, makers and motoring, where knowing the obscure trim level finally pays off."),
            ("noillirk", "Krillion spelled backwards, and played that way too: here the most common answer wins, survey-show style. After a week of thinking rare, guessing what everyone else said is a delightful change of gears."),
        ],
        "faq": [
            ("What is a rare-answer game?", "A daily trivia game where prompts have many valid answers, and you score more for answers fewer people give. Naming a pizza topping everyone names scores little; naming one almost nobody thinks of scores big."),
            ("Which game is most like Krillion?", "Milepost and Boreen are the closest: seven prompts a day, a timer, and rarity tiers that move you further the rarer you answer. Icillion keeps the depth theme, Carillion narrows the topic to cars, and Noillirk reverses the scoring."),
            ("Are games like Krillion free?", "Yes — every game on this page plays free in your browser, one set of prompts a day, with no download."),
        ],
    },
    {
        "slug": "games-like-wordle",
        "title": "Games Like Wordle — Daily Word Games to Play Free | Playpost",
        "desc": "Finished today's Wordle? Play more daily word games: Connections, Strands, Squaredle, Waffle, Octordle, Semantle and Contexto. Free, one puzzle a day.",
        "h1": "Games like Wordle: daily word games",
        "intro": [
            "Wordle's five letters take two minutes — and then what? The good news is that Wordle started an entire shelf of daily word games, each bending letters a different way: grouping them, hunting them in grids, swapping them into place, or guessing by meaning instead of spelling.",
            "These eight are the ones worth your morning. All free, all in the browser, all one puzzle a day. Playpost is not affiliated with Wordle or The New York Times; we just keep the list.",
        ],
        "items": [
            ("connections", "The natural next stop after Wordle. Sixteen words hide four groups of four, and the traps are the fun — words that seem to belong together usually don't. Expect one argument per household per day."),
            ("strands", "Find the themed words snaking through a letter grid until every letter is used. Gentler than Connections, with a satisfying moment when the theme clicks."),
            ("squaredle", "A daily letter grid with words hiding in every direction, Boggle style. Finding the last few words is the best feeling in daily word games."),
            ("waffle", "A waffle of crossing words with its letters scrambled — swap letters into place to unscramble the whole grid in as few moves as you can. Tactile and clever."),
            ("octordle", "Eight Wordles at the same time, thirteen guesses to solve them all. For anyone who finds one grid a day nowhere near enough."),
            ("semantle", "Guess the secret word by meaning, not spelling. Every guess is scored by how semantically close it is, so you navigate by warmth — 'dog' gets you near 'wolf'. A completely different muscle."),
            ("contexto", "Semantle's friendlier sibling: guesses are ranked by closeness to the hidden word, so you can feel yourself homing in. Great for players who found Semantle too hard."),
            ("squardle", "Wordle on a five-by-five board: guess words across and down, and every letter you place gives clues for both directions. A crossword and Wordle had a baby."),
        ],
        "faq": [
            ("What should I play after Wordle?", "Connections if you like categorising, Squaredle if you like hunting words in a grid, and Semantle or Contexto if you want to guess by meaning instead of letters. All take just a few minutes."),
            ("Are these Wordle alternatives free?", "Yes. Every game on this page plays free in your browser with one new puzzle a day and no download."),
            ("Which daily word game is hardest?", "Semantle has the reputation — guessing a word purely by meaning can take dozens of tries. Octordle is the busiest, with eight grids at once. Waffle and Strands are the gentlest starts."),
        ],
    },
]
for L in LISTICLES:
    items_html = ""
    for i, (slug, why) in enumerate(L["items"], 1):
        g = BY_SLUG[slug]
        items_html += (f'<div class="rank"><div class="num">{i}</div>{card(g)}</div>'
                       f'<p class="why">{esc(why)}</p>')
    b = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / {esc(L['h1'])}</div>
<section class="hero"><h1>{esc(L['h1'])}</h1></section>
<div class="prose">{''.join(f'<p>{esc(p)}</p>' for p in L['intro'])}</div>
{items_html}
<h2 class="section">Questions, answered</h2>
<div class="faq">{''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in L['faq'])}</div>
<div class="feature"><div>
<h2>Want the full edition?</h2>
<p>Playpost lists {len(GAMES)} free daily games across word, geography, logic, sports and more.</p>
<a class="btn" href="{BASE}/">Browse all daily games</a>
</div></div>
"""
    ld = [{"@context": "https://schema.org", "@type": "ItemList", "name": L["h1"],
           "numberOfItems": len(L["items"]),
           "itemListElement": [{"@type": "ListItem", "position": i + 1,
                                "name": BY_SLUG[s]["name"],
                                "url": f"{BASE}/games/{s}/"}
                               for i, (s, _) in enumerate(L["items"])]},
          {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q,
                           "acceptedAnswer": {"@type": "Answer", "text": a}}
                          for q, a in L["faq"]]},
          breadcrumbs([("Front page", "/"), (L["h1"], f"/{L['slug']}/")])]
    write(f"{L['slug']}/index.html", page(L["title"], L["desc"], f"/{L['slug']}/", b, ld))

# ---- submit + about ----
issue = ("https://github.com/dharmeshtal85-blip/playpost/issues/new"
         "?title=New+game+submission%3A+GAME+NAME"
         "&body=Game+name%3A%0APlay+link%3A%0AOne-line+description%3A%0ACategory%3A%0A"
         "Minutes+to+play%3A%0APhone-friendly%3F%3A%0A")
b = f"""
<section class="hero"><h1>Submit your daily game</h1>
<p>Listing on Playpost is free. If your game gives everyone one puzzle a day and plays free in the browser, it belongs in the edition.</p></section>
<div class="prose">
<h2>What we list</h2>
<ul>
<li>One puzzle a day (or a daily set), the same for every player</li>
<li>Free to play in the browser, no download</li>
<li>Works on phones, or honestly labelled if it does not</li>
<li>Your own game, or one you have the right to submit</li>
</ul>
<h2>How to submit</h2>
<p>Open a submission on our GitHub and fill in the game's name, play link, a one-line description, its category, roughly how many minutes it takes, and whether it is phone-friendly. We check every link by hand before it goes in.</p>
<p><a class="btn" href="{issue}" rel="noopener">Submit via GitHub</a></p>
<h2>Getting more players</h2>
<p>Every listed game gets its own page on Playpost and a place in its section. Featured and sponsored placements are coming as the readership grows — list now and you will be first to hear.</p>
</div>
"""
write("submit/index.html", page("Submit Your Daily Game — Free Listing | Playpost",
      "List your daily game on Playpost for free and reach people who play a puzzle every morning.",
      "/submit/", b))

b = f"""
<section class="hero"><h1>About Playpost</h1>
<p>Every daily game. One stop.</p></section>
<div class="prose">
<p>Daily games are the best habit the internet has produced in years: one puzzle, a few minutes, the same challenge for everyone, then done until tomorrow. The trouble is keeping track of them. There are hundreds now, scattered across the web, and the good ones are easy to miss.</p>
<p>Playpost is a directory of {len(GAMES)} free daily games, organised like a morning paper — sections for word games, geography, rare-answer games, sports grids and more, with a new edition every day. We link out to each game on its own site; the games themselves belong to their makers, and Playpost is not affiliated with them.</p>
<p>Game makers: if your game is listed here and you would like the listing updated, claimed or removed, open an issue on our <a href="https://github.com/dharmeshtal85-blip/playpost/issues" rel="noopener">GitHub page</a> and we will sort it out quickly. All game names belong to their respective owners.</p>
<p>Playpost is made by the team behind <a href="https://dharmeshtal85-blip.github.io/milepost-game/" rel="noopener">Milepost</a>, a daily rare-answer road trip game. If you make a daily game, <a href="{BASE}/submit/">list it here for free</a>.</p>
</div>
"""
write("about/index.html", page("About Playpost — Every Daily Game. One Stop.",
      "Playpost is a directory of free daily games, organised like a morning paper. One puzzle a day, each.",
      "/about/", b))

# ---- collections, SEO lists, advertise, spotlight, DE/ES, feed ----
def list_page(path, title, desc, h1, intro, games, faq_items, why=None):
    items = ""
    for i, g in enumerate(games, 1):
        items += f'<div class="rank"><div class="num">{i}</div>{card(g)}</div>'
        if why and g["slug"] in why:
            items += f'<p class="why">{esc(why[g["slug"]])}</p>'
    b = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / {esc(h1)}</div>
<section class="hero"><h1>{esc(h1)}</h1></section>
<div class="prose">{''.join(f'<p>{esc(p)}</p>' for p in intro)}</div>
{items}
<h2 class="section">Questions, answered</h2>
<div class="faq">{''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faq_items)}</div>
<div class="feature"><div><h2>Want the full edition?</h2>
<p>Playpost lists {len(GAMES)} free daily games. New games drop daily at 6 AM Pacific.</p>
<a class="btn" href="{BASE}/">Browse all daily games</a></div></div>
"""
    ld = [{"@context": "https://schema.org", "@type": "ItemList", "name": h1,
           "numberOfItems": len(games),
           "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": g["name"],
                                "url": f"{BASE}/games/{g['slug']}/"} for i, g in enumerate(games)]},
          {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q,
                           "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq_items]},
          breadcrumbs([("Front page", "/"), (h1, path)])]
    write(path.strip("/") + "/index.html", page(title, desc, path, b, ld))
    return path

new_urls = []
five = sorted([g for g in GAMES if g["minutes"] <= 5],
              key=lambda g: (not g.get("pick"), g["minutes"]))[:15]
new_urls.append(list_page(
    "/collections/five-minute-games/",
    "Five-Minute Daily Games — Quick Puzzles, Free | Playpost",
    "Daily games you can finish in five minutes or less: Wordle, Queens, Globle, Framed and more. Free in your browser, one puzzle a day.",
    "Five-minute daily games",
    ["Some mornings you have two minutes, not twenty. These daily games respect that: one puzzle, five minutes or less, done until tomorrow.",
     "Every game here is free, plays in the browser, and resets daily. Most work beautifully on a phone, so the bus stop counts as a gaming session."],
    five,
    [("What is the quickest daily game?", "Framed One Frame and Pinpoint take about a minute or two. Wordle, Queens and Globle are the classic three-minute trio."),
     ("Are five-minute games free?", "Yes — every game in this collection plays free in your browser with no download."),
     ("When do new puzzles arrive?", "Each game resets once a day on its own schedule, and Playpost's own drop of new listings lands daily at 6 AM Pacific.")]))

winter_slugs = ["boreen", "strands", "waffle", "tango", "queens", "milepost",
                "framed", "birdle", "spelling-bee", "globle"]
new_urls.append(list_page(
    "/collections/christmas-daily-games/",
    "Christmas & Winter Daily Games — December Picks | Playpost",
    "Cozy daily games for December mornings: winter picks from Playpost's catalogue, free in your browser, one puzzle a day.",
    "Christmas & winter daily games",
    ["Honest label first: our catalogue does not list a genuinely Christmas-themed daily game yet — if you make one, submit it and it will headline this page. Until then, these are our December picks: the coziest daily games for dark mornings, hot drinks and a few quiet minutes.",
     "Slow word hunts, gentle logic, an Irish country road and a road trip across America. All free, all one puzzle a day."],
    [BY_SLUG[s] for s in winter_slugs],
    [("Are these Christmas games?", "Not themed ones — this is our honest winter collection of cozy daily games for December. Makers of real Christmas daily games can submit free and get listed here."),
     ("What makes a good winter daily game?", "Short, gentle and warm: a puzzle that pairs with coffee and does not punish a sleepy brain. Strands, Waffle and Tango are the softest starts."),
     ("Are they free?", "Yes, every pick plays free in your browser.")]))

phone_games = sorted([g for g in GAMES if g.get("input") == "both"],
                     key=lambda g: (not g.get("pick"), g["minutes"]))[:15]
new_urls.append(list_page(
    "/phone-daily-games/",
    "Best Daily Games for Your Phone — Free, No Download | Playpost",
    "The best daily games to play on your phone: tap-friendly puzzles that run in the browser, no app, no download, one puzzle a day.",
    "Daily games for your phone",
    ["No app store, no download, no account — these daily games run right in your phone's browser and were made for thumbs: tapping, dragging and swiping instead of typing.",
     "Each one is a single daily puzzle of a few minutes, which makes them perfect for queues, commutes and coffee. Bookmark this page and your morning ritual is sorted."],
    phone_games,
    [("Do I need to install an app?", "No. Every game here plays in your phone browser. Add the page to your home screen if you want it to feel like an app."),
     ("Which phone daily game should I start with?", "Queens for logic, Connections for words, Globle for geography — or Milepost if you want the rare-answer twist. All take under five minutes."),
     ("Are phone daily games free?", "Yes, the daily puzzle is free in every game listed here.")]))

chrome_slugs = ["wordle", "connections", "strands", "the-mini", "spelling-bee",
                "queens", "tango", "zip", "pips", "mini-sudoku", "nerdle",
                "mathler", "globle", "worldle", "flagle", "squaredle", "pinpoint"]
new_urls.append(list_page(
    "/chromebook-daily-games/",
    "Daily Games for Chromebook — School-Safe Puzzles | Playpost",
    "Keyboard-friendly daily games that run on a Chromebook: Wordle, Queens, Globle, Nerdle and more. Free in the browser, nothing to install.",
    "Daily games for Chromebook",
    ["Chromebooks and daily games are a natural pair: everything here runs in the browser, loves a real keyboard, and installs nothing. These are the picks we would hand to a classroom or an office lunch break — clean, quick and genuinely good puzzles.",
     "Word games, logic grids, maths and geography, each one puzzle a day. School-safe, work-safe, and finished in minutes."],
    [BY_SLUG[s] for s in chrome_slugs],
    [("Do these games work on a school Chromebook?", "They run in the browser with nothing to install, so they work wherever the sites themselves are not blocked by school policy. That part is up to your school."),
     ("Which Chromebook daily game is best for a class?", "Wordle and Globle are the classroom classics — everyone plays the same puzzle, so scores compare fairly. Queens and Nerdle suit maths-minded groups."),
     ("Are they free?", "Yes, every game here plays free in the browser.")]))

ai_games = [g for g in GAMES if g.get("ai")]
new_urls.append(list_page(
    "/ai-made-daily-games/",
    "AI-Made Daily Games — Makers Who Disclose It | Playpost",
    "Daily games whose makers openly disclose AI assistance, starting with Milepost and Krillion. Free to play, one puzzle a day.",
    "AI-made daily games",
    ["Plenty of new daily games are built with AI help — the honest ones say so. This list only includes games whose makers disclose it, and we say exactly what the AI does in each case. If we are not sure, the game stays off this page.",
     "Made a daily game with AI assistance and happy to disclose it? Submit it free and tell us how AI was used — transparency earns the listing."],
    ai_games,
    [("What counts as AI-made here?", "Only games whose makers disclose AI assistance. Milepost was built with AI help and says so; Krillion's maker discloses that a language model helps rate answers, with manual review."),
     ("Why only two games?", "Because disclosure is still rare. We would rather keep this list short and true than guess about other makers' tools."),
     ("Can I get my AI-made game listed?", "Yes — submit it free and describe how AI was used. Honest disclosure is the only requirement for this page.")],
    why={g["slug"]: g.get("ai_note", "") for g in ai_games}))

# advertise
reserve = ("https://github.com/dharmeshtal85-blip/playpost/issues/new"
           "?title=Reserve+a+Boost%3A+GAME+NAME"
           "&body=Game+name%3A%0APlay+link%3A%0APlan+(Boost%2FBoost+Plus%2FLaunch)%3A%0A")
b = f"""
<section class="hero"><h1>Advertise on Playpost</h1>
<p>Listing is free, forever. Boost is how a listed game buys counted plays from Playpost readers — the people who play a puzzle every single morning.</p></section>
<div class="plans">
<div class="plan"><h3>Boost</h3><div class="price">$5</div><p><b>20 counted plays</b> from a sponsored spot, labelled Sponsored. A first taste of Playpost traffic.</p></div>
<div class="plan"><h3>Boost Plus</h3><div class="price">$15</div><p><b>75 counted plays</b>, sponsored spots on the homepage and your game's section page.</p></div>
<div class="plan"><h3>Launch</h3><div class="price">$39</div><p><b>250 counted plays</b> plus the homepage sponsored slot and a Creator Spotlight feature.</p></div>
</div>
<div class="prose">
<h2>How it works</h2>
<ul>
<li>Your game is listed free first — <a href="{BASE}/submit/">submit it here</a>.</li>
<li>A Boost puts it in sponsored spots, always labelled <b>Sponsored</b>, until it has received the plays you bought. A play is a reader clicking Play from Playpost, counted once per reader per day.</li>
<li>Plays not delivered are refunded. No fake counts, ever — our trending chart runs on the same honest counter.</li>
</ul>
<h2>Payments opening soon</h2>
<p>Playpost is young and growing, so card payments are not switched on yet. Reserve a Boost now and you will be first in line — and first to hear the launch price — when payments open. Reserving costs nothing.</p>
<p><a class="btn" href="{reserve}" rel="noopener">Reserve a Boost</a></p>
</div>
"""
write("advertise/index.html", page("Advertise on Playpost — Boost Your Daily Game",
      "Boost plans for daily game makers: counted plays from sponsored spots on Playpost. Listing stays free.",
      "/advertise/", b, breadcrumbs([("Front page", "/"), ("Advertise", "/advertise/")])))
new_urls.append("/advertise/")

# spotlight
b = f"""
<section class="hero"><h1>Creator spotlight</h1>
<p>The makers behind the morning ritual — and how to join them.</p></section>
<div class="feature">{thumb_img(BY_SLUG["milepost"], "feature-thumb")}<div>
<h2>Dharmesh Talpada — Milepost</h2>
<p>Dharmesh is the maker of Milepost, the daily rare-answer road trip, and of Playpost itself. He built both around one rule: one puzzle a day, free in the browser, no download. Milepost sends rare answers further across America — past Chicago, the Grand Canyon and Route 66 — and collects a postcard stamp at every landmark you reach.</p>
<a class="btn" href="{BY_SLUG['milepost']['url']}" rel="noopener" data-play="milepost">Play Milepost</a>
</div></div>
<div class="prose">
<h2>Get featured</h2>
<p>Every week the spotlight turns to a maker whose daily game is listed on Playpost. While Playpost grows, the spotlight is <b>free</b> — no Boost required.</p>
<ul>
<li>List your game free via the <a href="{BASE}/submit/">submit page</a>.</li>
<li>Tell us your story in the submission: who you are, why you made it, what players should know.</li>
<li>We feature one maker at a time on the homepage and this page, with a link straight to your game.</li>
</ul>
<p>Want more reach on top? <a href="{BASE}/advertise/">Boost plans</a> put your game in sponsored spots with counted plays.</p>
</div>
"""
write("spotlight/index.html", page("Creator Spotlight — Daily Game Makers | Playpost",
      "Meet the makers behind the daily games on Playpost, starting with Dharmesh Talpada of Milepost. Get featured free.",
      "/spotlight/", b, breadcrumbs([("Front page", "/"), ("Creator spotlight", "/spotlight/")])))
new_urls.append("/spotlight/")

# DE / ES homepages
def lang_home(lang, t):
    picks_html = "".join(card(g) for g in picks)
    cats_html = "".join(f'<a href="{BASE}/categories/{slugify(c)}/">{esc(c)} ({sum(1 for g in GAMES if g["category"]==c)})</a>' for c in CATS)
    faq_html = "".join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in t["faq"])
    b = f"""
<section class="hero"><h1>{esc(t['h1'])}</h1><p>{esc(t['hero'])}</p>
<div class="postmark">DAILY<br>EDITION<br>EST. 2026</div></section>
<div class="feature">{thumb_img(BY_SLUG["milepost"], "feature-thumb")}<div>
<h2>{esc(BY_SLUG['milepost']['name'])}<span class="ours-label">{esc(t['ours'])}</span></h2>
<p>{esc(BY_SLUG['milepost']['description'])}</p>
<a class="btn" href="{BY_SLUG['milepost']['url']}" rel="noopener" data-play="milepost">{esc(t['play'])}</a>
</div></div>
<h2 class="section">{esc(t['picks'])}</h2>
<p class="section-note">{esc(t['note'])}</p>
<div class="grid">{picks_html}</div>
<h2 class="section">{esc(t['browse'])}</h2>
<div class="catlinks">{cats_html}</div>
<h2 class="section">{esc(t['faq_h'])}</h2>
<div class="faq">{faq_html}</div>
<div class="feature"><div><h2>{esc(t['submit_h'])}</h2><p>{esc(t['submit_p'])}</p>
<a class="btn" href="{BASE}/submit/">{esc(t['submit_btn'])}</a></div></div>
"""
    write(f"{lang}/index.html", page(t["title"], t["desc"], f"/{lang}/", b, None, lang=lang))
    return f"/{lang}/"

new_urls.append(lang_home("de", {
    "title": "Playpost — Alle täglichen Spiele. Ein Ort.",
    "desc": f"{len(GAMES)} kostenlose tägliche Spiele an einem Ort: Worträtsel, Geografie, seltene Antworten und mehr. Ein Rätsel pro Tag.",
    "h1": "Alle täglichen Spiele für deine Kaffeepause, in einer Ausgabe",
    "hero": f"Playpost sammelt {len(GAMES)} kostenlose tägliche Spiele — Worträtsel, Geografie, Spiele mit seltenen Antworten, Sport und mehr. Ein Rätsel pro Tag. Neue Spiele erscheinen täglich um 6 Uhr Pacific Time. Die Spielbeschreibungen sind derzeit auf Englisch.",
    "ours": "Gesponsert — unser Spiel", "play": "Milepost heute spielen",
    "picks": "Auswahl der Redaktion",
    "note": "Die täglichen Spiele, die wir Freunden zuerst empfehlen würden.",
    "browse": "Nach Rubrik stöbern", "faq_h": "Fragen und Antworten",
    "faq": [("Was ist ein tägliches Spiel?", "Ein tägliches Spiel gibt allen jeden Tag dasselbe Rätsel und startet dann neu. Wordle ist das berühmte Beispiel. Weil alle dasselbe Rätsel spielen, lassen sich Punktzahlen leicht vergleichen."),
            ("Sind alle Spiele auf Playpost kostenlos?", "Ja. Jedes hier gelistete Spiel kann kostenlos im Browser gespielt werden, ohne Download."),
            ("Brauche ich ein Konto?", "Nicht für Playpost. Einige gelistete Spiele verlangen auf ihrer eigenen Seite ein kostenloses Konto."),
            ("Wie lasse ich mein Spiel eintragen?", "Der Eintrag ist kostenlos. Sende uns über die Einreichungsseite den Link, eine kurze Beschreibung und die Kategorie deines Spiels.")],
    "submit_h": "Hast du ein tägliches Spiel gemacht?",
    "submit_p": "Trage es kostenlos auf Playpost ein und zeige es Menschen, die jeden Morgen ein Rätsel spielen.",
    "submit_btn": "Spiel einreichen",
}))
new_urls.append(lang_home("es", {
    "title": "Playpost — Todos los juegos diarios. Un solo lugar.",
    "desc": f"{len(GAMES)} juegos diarios gratuitos en un solo lugar: palabras, geografía, respuestas raras y más. Un puzle al día.",
    "h1": "Todos los juegos diarios para tu pausa de café, en una edición",
    "hero": f"Playpost reúne {len(GAMES)} juegos diarios gratuitos: puzles de palabras, geografía, juegos de respuestas raras, deportes y más. Un puzle al día. Los juegos nuevos llegan cada día a las 6 a. m. hora del Pacífico. Las descripciones están por ahora en inglés.",
    "ours": "Patrocinado — nuestro juego", "play": "Jugar a Milepost hoy",
    "picks": "Selección de la redacción",
    "note": "Los juegos diarios que recomendaríamos primero a un amigo.",
    "browse": "Explorar por sección", "faq_h": "Preguntas frecuentes",
    "faq": [("¿Qué es un juego diario?", "Un juego diario da a todo el mundo el mismo puzle una vez al día y luego se reinicia. Wordle es el ejemplo famoso. Como todos juegan el mismo puzle, las puntuaciones se comparan fácilmente."),
            ("¿Todos los juegos de Playpost son gratis?", "Sí. Todos los juegos de esta lista se pueden jugar gratis en el navegador, sin descargar nada."),
            ("¿Necesito una cuenta?", "No para Playpost. Algunos juegos de la lista piden su propia cuenta gratuita en su sitio."),
            ("¿Cómo incluyo mi juego diario?", "La inclusión es gratuita. Envíanos el enlace, una descripción breve y la categoría de tu juego desde la página de envío.")],
    "submit_h": "¿Has creado un juego diario?",
    "submit_p": "Inclúyelo gratis en Playpost y muéstralo a personas que juegan un puzle cada mañana.",
    "submit_btn": "Enviar tu juego",
}))

# RSS feed (The Friday Post)
from email.utils import format_datetime
from datetime import datetime, timezone
items = ""
for g in sorted(GAMES, key=lambda x: x.get("added", ""), reverse=True)[:30]:
    d = datetime.fromisoformat(g.get("added", "2026-12-11")).replace(tzinfo=timezone.utc)
    items += (f"<item><title>{esc(g['name'])} — new on Playpost</title>"
              f"<link>{BASE}/games/{g['slug']}/</link>"
              f"<guid>{BASE}/games/{g['slug']}/</guid>"
              f"<pubDate>{format_datetime(d)}</pubDate>"
              f"<description>{esc(g['description'])}</description></item>")
write("feed.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
      '<rss version="2.0"><channel><title>The Friday Post — Playpost</title>'
      f"<link>{BASE}/</link><description>The week's best daily games, every Friday. "
      "New games drop daily at 6 AM Pacific.</description>"
      f"{items}</channel></rss>")

# ---- sitemap, robots, css ----
urls = ["/", "/submit/", "/about/", "/best-daily-games/", "/games-like-krillion/",
        "/games-like-wordle/"] + new_urls + [f"/games/{g['slug']}/" for g in GAMES] + \
       [f"/categories/{slugify(c)}/" for c in CATS]
today = date.today().isoformat()
sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in urls:
    sm.append(f"<url><loc>{BASE}{u}</loc><lastmod>{today}</lastmod></url>")
sm.append("</urlset>")
write("sitemap.xml", "\n".join(sm))
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
write("manifest.json", json.dumps({
    "name": "Playpost — Every Daily Game. One Stop.",
    "short_name": "Playpost",
    "description": "Every daily game worth your coffee break, in one edition.",
    "start_url": "/playpost/",
    "scope": "/playpost/",
    "display": "standalone",
    "background_color": "#070b14",
    "theme_color": "#070b14",
    "icons": [{"src": "/playpost/icon-512.png", "sizes": "512x512",
               "type": "image/png", "purpose": "any"},
              {"src": "/playpost/apple-touch-icon.png", "sizes": "180x180",
               "type": "image/png", "purpose": "any"}],
}, indent=2))
write("style.css", CSS.strip() + "\n")
print(f"Built {len(urls)} pages, {len(GAMES)} games, {len(CATS)} categories")
