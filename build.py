#!/usr/bin/env python3
"""Playpost static site generator. Add a game to games.json, run this, push."""
import json, html, os, re, urllib.parse
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://dharmeshtal85-blip.github.io/playpost"
GA = "G-YPFSQHQY8Q"
# (code, native name, og:locale) — homepage languages; "" path = English root
LANGS_META = [("en", "English", "en_US"), ("de", "Deutsch", "de_DE"),
              ("es", "Español", "es_ES"), ("hi", "हिन्दी", "hi_IN"),
              ("pt", "Português", "pt_BR"), ("fr", "Français", "fr_FR"),
              ("it", "Italiano", "it_IT"), ("nl", "Nederlands", "nl_NL"),
              ("ja", "日本語", "ja_JP")]
def lang_path(code):
    return "/" if code == "en" else f"/{code}/"
GAMES = json.load(open(os.path.join(ROOT, "games.json")))
CAT_COLORS = {
    "Rare answers": "#b33a2b", "Word": "#2e5e4e", "Logic": "#31597f",
    "Geography": "#7a5c1e", "Movies and music": "#6b3a6e", "Sports": "#1e6b6b",
    "Trivia and guessing": "#8a4b1f", "Fandom": "#4a4a8a", "Arcade": "#7a2e5e", "Action": "#9a3412",
}
CATS = []
for g in GAMES:
    if g["category"] not in CATS:
        CATS.append(g["category"])
DAILY_GAMES = [g for g in GAMES if g.get("daily", True)]
DAILY_COUNT = len(DAILY_GAMES)
def cat_count(c):
    return sum(1 for g in GAMES if g["category"] == c)

# Tags (itch.io-style discovery): slug -> (label, blurb). Every tag used in
# games.json must have an entry here; tag pages are generated from these.
TAG_INFO = {
    "wordle-like": ("Wordle-like", "Guess the hidden word (or equation) in a handful of tries, with clues after every guess."),
    "word-hunt": ("Word hunt", "Hunt, group and build words hiding in letters, grids and clues."),
    "crossword": ("Crossword", "Clue-and-answer grids in miniature — a crossword fix in minutes."),
    "rare-answer": ("Rare answers", "Prompts where the obvious answer scores least. Think sideways, score big."),
    "grid": ("Grid puzzles", "Boards, tiles and crossings — fill the grid, obey the clues."),
    "logic-puzzle": ("Logic puzzles", "Pure deduction, no guessing: place, path and balance your way out."),
    "maths": ("Maths", "Equations, domino totals and number grids for arithmetic brains."),
    "geography-map": ("Maps & geography", "Countries, flags, silhouettes and street corners from all over the map."),
    "movies": ("Movies", "Name the film or the face from the smallest possible clue."),
    "music": ("Music", "Name the song or artist from a sliver of sound."),
    "sports": ("Sports", "Grids and guessing games for people who know the roster by heart."),
    "pokemon": ("Pokémon", "Daily Pokémon puzzles for trainers who know their types and generations."),
    "fandom-characters": ("Fandom characters", "Guess the character from the worlds fans live in — anime, games and more."),
    "video-games": ("Video games", "Name the game, hero or champion from screenshots and clues."),
    "guessing": ("Guessing games", "One hidden answer, a trail of clues, and a limited number of guesses."),
    "trivia": ("Trivia", "Questions, clues and deep cuts across every topic imaginable."),
    "history": ("History", "Date the photo, order the events — the past as a daily puzzle."),
    "food": ("Food", "Dishes, prices and stadium snacks: tasty daily guessing."),
    "mystery": ("Mystery", "A hidden culprit, category or footballer — crack it from the clues."),
    "five-minute": ("Five minutes or less", "One puzzle, five minutes or less, done until tomorrow."),
    "phone-friendly": ("Phone-friendly", "Tap, drag and swipe — made for thumbs, no app to install."),
    "arcade": ("Arcade", "Jump, run and react: daily skill challenges with a fresh layout every morning."),
    "keyboard": ("Keyboard", "Typing games that love a real keyboard, Chromebook included."),
    "action": ("Action", "Browser action games — drive, chase and fight, linked to the maker's own page."),
}
TAGS = []
for g in GAMES:
    for t in g.get("tags", []):
        if t not in TAGS:
            TAGS.append(t)
_missing = [t for t in TAGS if t not in TAG_INFO]
assert not _missing, f"tags missing TAG_INFO: {_missing}"
def tag_label(t):
    return TAG_INFO[t][0]
def tag_games(t):
    return [g for g in GAMES if t in g.get("tags", [])]
def tag_chips(g):
    return "".join(f'<a class="chip tagchip" href="{BASE}/tags/{t}/">#{esc(tag_label(t))}</a>'
                   for t in g.get("tags", []))
def liked_sort_script(slugs):
    """Client-side: reorder .liked-grid cards by real plays+upvotes (Abacus).
    Honest fallback: if counts are zero/unreachable, server order stays."""
    if not slugs or len(slugs) > 24:
        return ""
    return ("<script>(function(){var slugs=" + json.dumps(slugs) + ";"
            "var grid=document.querySelector('.liked-grid');if(!grid)return;"
            "var score={},done=0,total=slugs.length*2;"
            "function fin(){if(++done<total)return;"
            "var cards=[].slice.call(grid.children);"
            "if(!cards.some(function(c){return (score[c.getAttribute('data-slug')]||0)>0;}))return;"
            "cards.sort(function(a,b){return (score[b.getAttribute('data-slug')]||0)-(score[a.getAttribute('data-slug')]||0);});"
            "cards.forEach(function(c){grid.appendChild(c);});}"
            "slugs.forEach(function(slug){['','-up'].forEach(function(suf){"
            "ppAbacus(slug+suf,2).then(function(n){"
            "score[slug]=(score[slug]||0)+n;}).finally(fin);});});})();</script>")

def slugify(s):
    import unicodedata
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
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
--text:#f2f5fa;--muted:#9fb0c7;--faint:#8498b5;--lime:#a3e635;--lime-dark:#84cc16;--on-lime:#16260a;--purple:#a64acf;--purple-soft:rgba(166,74,207,.55)}
*{box-sizing:border-box;margin:0;padding:0}
body{background:radial-gradient(900px 420px at 50% -80px,#14264a 0,var(--bg) 60%);color:var(--text);
font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;min-height:100vh}
a{color:inherit}
.wrap{max-width:1280px;margin:0 auto;padding:0 18px}
.topbar{position:sticky;top:0;z-index:50;background:rgba(7,11,20,.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.topbar-in{display:flex;align-items:center;gap:16px;padding-top:11px;padding-bottom:11px}
.logo{display:inline-flex;align-items:center;gap:10px;text-decoration:none;color:#fff;white-space:nowrap}
.logo img{width:38px;height:38px;border-radius:50%;display:block;flex:0 0 auto;box-shadow:0 0 0 1px var(--line),0 4px 14px rgba(0,0,0,.45)}
.wm{display:inline-flex;align-items:center;gap:8px;line-height:1}
.wm-main{font:900 24px/1 inherit;letter-spacing:-.6px;text-transform:uppercase;color:#fff}
.wm-main::after{content:".";color:var(--lime)}
.wm-daily{background:linear-gradient(135deg,var(--lime),var(--lime-dark));color:var(--on-lime);font:800 11px/1 inherit;letter-spacing:.18em;text-transform:uppercase;padding:6px 8px 6px 10px;border-radius:999px;box-shadow:0 3px 10px rgba(163,230,53,.28);transform:translateY(-1px)}
.logo:hover .wm-daily{filter:brightness(1.08)}
nav.main{display:flex;gap:4px;align-items:center;margin-left:auto}
nav.main a{text-decoration:none;font-size:13.5px;font-weight:600;padding:11px 11px;border-radius:999px;color:var(--muted);white-space:nowrap}
nav.main a:hover{color:var(--lime)}
nav.main a.cta{color:var(--on-lime);background:var(--lime);font-weight:800}
.search-icon{background:var(--surface);border:1px solid var(--line);color:#fff;width:44px;height:44px;border-radius:50%;cursor:pointer;font-size:16px;line-height:1;flex:0 0 auto}
.search-icon:hover{border-color:var(--lime);color:var(--lime)}
.dateline{display:flex;justify-content:space-between;gap:10px;font:11px/1 ui-monospace,Menlo,monospace;color:var(--faint);padding:9px 0 0}
.hero{padding:30px 0 4px}
.hero-grid{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:34px;align-items:center}
.hero h1{font-size:clamp(38px,5.2vw,66px);font-weight:850;line-height:1.04;letter-spacing:-1.5px;color:#fff}
.hero h1 .lime{color:var(--lime)}
.hero p{color:var(--muted);max-width:520px;margin:12px 0 0;font-size:16.5px}
.hero-collage{position:relative;min-height:330px}
.hero-collage a{position:absolute;display:block;width:62%;border-radius:16px;overflow:hidden;border:2px solid var(--lime);box-shadow:0 18px 44px rgba(0,0,0,.5);transition:transform .18s}
.hero-collage a:hover{transform:rotate(0) scale(1.03)!important;z-index:5}
.hero-collage img{width:100%;height:auto;display:block;aspect-ratio:8/5;object-fit:cover;object-position:center;background:#0b1220}
.hero-collage a:nth-child(1){left:0;top:26px;transform:rotate(-4deg)}
.hero-collage a:nth-child(2){right:0;top:0;transform:rotate(3deg);z-index:2}
.hero-collage a:nth-child(3){left:19%;bottom:0;transform:rotate(-1.5deg);z-index:3}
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
.grid{display:grid;grid-template-columns:repeat(6,1fr);gap:18px 14px}
@media(max-width:1100px){.grid{grid-template-columns:repeat(4,1fr)}}
@media(max-width:860px){.grid{grid-template-columns:repeat(3,1fr)}}
.card{position:relative;background:transparent;border:0;border-radius:0;overflow:visible;
display:flex;flex-direction:column;transition:transform .15s;content-visibility:auto;contain-intrinsic-size:none}
.card:hover{transform:translateY(-2px)}
.thumbwrap{position:relative;display:block}
.cardbody-link{text-decoration:none;color:inherit;display:flex;flex-direction:column;flex:none}
.favbtn{position:absolute;top:0;left:0;z-index:3;width:44px;height:44px;border-radius:50%;border:0;
background:radial-gradient(circle,rgba(4,8,16,.55) 0 15px,transparent 16px);color:#fff;font-size:15px;line-height:1;cursor:pointer;padding:0}
.favbtn:hover{color:#fb7185}
.favbtn.faved{color:#fb7185}
.card img.thumb{width:100%;height:auto;display:block;aspect-ratio:8/5;object-fit:cover;object-position:center;background:#0b1220;transition:transform .25s}
.card:hover img.thumb{transform:scale(1.045)}
.thumbwrap{overflow:hidden;background:#0b1220;border:1px solid var(--line);border-radius:12px}
.thumbbox{position:relative}
.playpill{position:absolute;right:6px;bottom:6px;background:rgba(4,8,16,.78);color:#fff;z-index:2;
font-weight:700;font-size:11px;padding:3px 9px;border-radius:999px;text-decoration:none}
.card .cardbody{padding:7px 0 1px;display:flex;flex-direction:column;flex:1}
.card h3{font-size:14.5px;font-weight:750;color:#fff;line-height:1.25;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.card p{font-size:13.5px;color:var(--muted);margin-top:4px}
.meta{font-size:12px;color:var(--faint);margin-top:auto;padding-top:10px}
.chips{display:flex;gap:6px;flex-wrap:wrap;margin-top:10px}
.chip{font-size:11.5px;font-weight:700;padding:7px 11px;border-radius:999px;background:var(--surface2);
border:1px solid var(--line);color:var(--muted)}
.chip.lime{color:var(--lime);border-color:#3a5216}
a.chip{text-decoration:none}
a.chip:hover{color:var(--lime);border-color:var(--lime)}
.tagcloud{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.tagcloud a{border:1px solid var(--line);background:var(--surface);border-radius:999px;padding:8px 16px;
text-decoration:none;font-size:14px;font-weight:650;color:var(--muted)}
.tagcloud a:hover{color:var(--lime);border-color:var(--lime)}
.tagcloud a small{color:var(--lime);font-weight:800}
.diary-entry{border:1px solid var(--line);background:var(--surface);border-radius:16px;padding:20px;margin:18px 0}
.diary-entry h2{font-size:22px;font-weight:800;color:#fff}
.diary-entry .when{color:var(--lime);font:700 12.5px ui-monospace,Menlo,monospace;text-transform:uppercase;letter-spacing:.6px}
.diary-entry p{color:var(--muted);margin:8px 0 14px}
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
.cattile .catlabel small{display:block;font-weight:600;font-size:12px;color:var(--lime)}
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
padding:11px 16px;font:650 13.5px inherit;cursor:pointer}
.fpill:hover{color:#fff;border-color:var(--lime)}
.fpill.active{background:#fff;color:#0b1220;border-color:#fff;font-weight:800}
.mosaic{display:grid;grid-template-columns:repeat(5,1fr);gap:14px}
.mcard{position:relative;min-width:0}
.mcard.big{grid-column:span 2;grid-row:span 2}
.mcard .mthumb{position:relative;display:block;border-radius:14px;overflow:hidden;border:1px solid var(--line)}
.mcard .mthumb img{width:100%;height:auto;display:block;aspect-ratio:8/5;object-fit:cover;object-position:center;background:#0b1220}
.mcard.big .thumbbox{height:100%}
.mcard.big .mthumb,.mcard.big .mthumb img{height:100%}
.mcard.big .mthumb img{aspect-ratio:auto;min-height:100%}
.rankbadge{position:absolute;top:7px;left:7px;z-index:3;background:rgba(4,8,16,.72);color:#fff;
font-weight:800;font-size:12px;min-width:22px;height:22px;line-height:22px;text-align:center;border-radius:50%;padding:0 4px}
.sponlabel{position:absolute;top:8px;left:8px;z-index:3;background:rgba(4,8,16,.72);color:#fff;
font-size:11px;font-weight:700;padding:3px 10px;border-radius:999px}
.mcard .mname{display:block;font-size:13.5px;font-weight:700;color:#fff;text-decoration:none;margin-top:3px;padding:5px 0;
white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.mcard .mmeta{display:flex;align-items:center;gap:8px;font-size:12px;color:var(--faint);margin-top:3px}
.mcard .mmeta .upvote,.mcard .mmeta .savebtn{min-width:0;padding:8px 11px;font-size:12px;border-radius:999px;margin-left:auto}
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
.prose a.btn{color:var(--on-lime);text-decoration:none}
.rank{display:flex;gap:16px;align-items:flex-start;margin:18px 0}
.rank .num{flex:0 0 40px;font-size:32px;font-weight:850;color:var(--lime);text-align:center;padding-top:8px}
.rank .card{flex:1;max-width:560px}
.rank .why{color:#c8d4e6;max-width:720px;margin:8px 0 0 56px}
@media(max-width:640px){.rank .why{margin-left:0}}
footer{border-top:1px solid var(--line);margin-top:64px;padding:26px 0 38px;color:var(--muted);font-size:14px;background:var(--bg2)}
footer .cols{display:flex;gap:40px;flex-wrap:wrap;justify-content:space-between}
footer .cols>div{min-width:0;overflow-wrap:break-word}
@media(max-width:640px){footer .cols{display:grid;grid-template-columns:1fr 1fr;gap:24px 18px}footer .cols>div:first-child{grid-column:1/-1}}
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
.trend .t-thumbwrap img{display:block}
.trend .t-thumbwrap .playpill{right:5px;bottom:5px;font-size:11px;padding:3px 9px}
.trend .plays{font-size:13px;font-weight:700;color:var(--muted);white-space:nowrap;text-align:right}
.upvote{background:var(--surface2);border:1px solid var(--line);color:var(--muted);border-radius:12px;
padding:8px 12px;font-weight:800;cursor:pointer;font-size:14px;min-width:64px}
.upvote:hover{border-color:var(--lime);color:var(--lime)}
.upvote.voted{background:var(--lime);color:var(--on-lime);border-color:var(--lime)}
.card>.upvote{margin:0 12px 12px;padding:6px 12px;font-size:13px;min-width:58px}
@media(max-width:640px){.card>.upvote{margin:0 8px 8px;padding:5px 9px;font-size:12px;min-width:50px}}
/* Card swap (Dharmesh 2026-12-22): ❤️ vote pill top-left on photo, ♡ Save below. */
.votepill{position:absolute;top:6px;left:6px;z-index:3;background:rgba(4,8,16,.78);color:#fff;
border:1px solid rgba(255,255,255,.28);border-radius:999px;padding:4px 8px;font:800 11.5px inherit;cursor:pointer;line-height:1.2}
.votepill:hover{border-color:var(--lime)}
.votepill.voted{background:var(--lime);color:var(--on-lime);border-color:var(--lime)}
.savebtn{background:var(--surface2);border:1px solid var(--line);color:var(--muted);border-radius:12px;
padding:8px 12px;font-weight:800;cursor:pointer;font-size:14px}
.savebtn:hover{border-color:#fb7185;color:#fb7185}
.savebtn.faved{color:#fb7185;border-color:#fb7185}
.card>.savebtn{align-self:flex-start;margin:5px 0 0;padding:5px 10px;font-size:12px;border-radius:999px}
@media(max-width:640px){.card>.savebtn{margin:4px 0 0;padding:4px 8px;font-size:11px}}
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
.cookiebar{position:fixed;left:12px;right:12px;bottom:12px;z-index:90;max-width:640px;margin:0 auto;background:var(--surface2);border:1px solid var(--line);border-radius:16px;padding:16px 18px;box-shadow:0 12px 40px rgba(0,0,0,.5);display:none}
.cookiebar.show{display:block}
.cookiebar p{color:#c8d4e6;font-size:14px;margin:0 0 12px}
.cookiebar .row{display:flex;gap:10px;flex-wrap:wrap}
.cookiebar button{border-radius:999px;padding:10px 20px;font:700 14px inherit;cursor:pointer;border:1px solid var(--line);background:transparent;color:#fff}
.cookiebar button.accept{background:var(--lime);color:var(--on-lime);border-color:var(--lime)}
.hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.langs{font-size:13px;line-height:2}.langs a{color:var(--lime);font-weight:700}
.langsel{background:var(--surface);border:1px solid var(--line);color:#fff;border-radius:999px;
padding:10px 8px;min-height:44px;font:600 12.5px inherit;cursor:pointer;max-width:104px}
.stamp{display:none}
.postmark{display:none}
[hidden]{display:none!important}
@media(max-width:640px){.logo{gap:7px}.logo img{width:30px;height:30px}.wm{gap:6px}.wm-main{font-size:17px;letter-spacing:-.4px}.wm-daily{font-size:9px;padding:5px 6px 5px 8px}nav.main a{padding:6px 7px;font-size:12.5px}
nav.main a.hide-m{display:none}.hero{padding-top:20px}.gamehead h1{font-size:32px}
.dateline{font-size:10px}.grid{grid-template-columns:repeat(3,1fr);gap:8px}
.card h3{font-size:12px}.card .cardbody{padding:5px 0 0}
.card .playpill{font-size:10px;padding:2px 7px;right:4px;bottom:4px}
.card .votepill{top:4px;left:4px;padding:3px 6px;font-size:10.5px}
.favbtn{width:44px;height:44px;font-size:13px;top:0;left:0;background:radial-gradient(circle,rgba(4,8,16,.55) 0 12px,transparent 13px)}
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

.sponshow{margin:30px 0 8px}
.sponshow-head{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;margin-bottom:12px}
.sponshow-head h2{font-size:13px;letter-spacing:.16em;text-transform:uppercase;color:var(--lime)}
.sponshow-head span{color:var(--faint);font-size:13px}
.sponshow-head a{margin-left:auto;color:var(--lime);font-weight:800;font-size:14px;text-decoration:none}
.spongrid{display:grid;grid-template-columns:2.3fr 1fr;gap:14px;align-items:stretch}
.sponbig{position:relative;display:grid;grid-template-columns:1.55fr 1fr;border-radius:22px;overflow:hidden;border:1px solid #3a5216;min-height:360px;text-decoration:none;background:var(--surface);box-shadow:0 18px 50px rgba(163,230,53,.08)}
.sponbig img{width:100%;height:100%;min-height:360px;object-fit:cover;object-position:center;display:block;background:#0b1220}
.sponbig .shade{display:none}
.sponbig .sponbody{display:flex;flex-direction:column;justify-content:center;align-items:flex-start;padding:28px}
.sponbig .sponkicker{font-size:11.5px;font-weight:900;letter-spacing:.18em;text-transform:uppercase;color:var(--lime)}
.sponbig h3{font-size:clamp(28px,3vw,40px);line-height:1.08;color:#fff;letter-spacing:-1px;margin-top:10px}
.sponbig p{color:var(--muted);margin-top:10px;font-size:15.5px}
.sponbtns{display:flex;gap:10px;flex-wrap:wrap;margin-top:20px}.detailsbtn{display:inline-block;border:1.5px solid var(--line);color:#fff;font-weight:800;padding:12px 24px;border-radius:999px;font-size:15.5px;text-decoration:none}.detailsbtn:hover{border-color:var(--lime);color:var(--lime)}
.sponbig .playbig{display:inline-block;text-decoration:none;background:var(--lime);color:var(--on-lime);font-weight:900;padding:13px 26px;border-radius:999px;font-size:16px}
.sponlabel.big{font-size:13px;padding:6px 14px;top:16px;left:16px;background:var(--lime);color:var(--on-lime);font-weight:900}
.sponside{display:grid;grid-template-rows:1fr 1fr;gap:14px}
.sponbuy{position:relative;display:flex;flex-direction:column;justify-content:flex-end;border-radius:22px;padding:22px;text-decoration:none;overflow:hidden;border:2px dashed #4a6b1f;background:linear-gradient(140deg,#16260a,#101a2e 70%)}
.sponbuy.alt{background:linear-gradient(140deg,#2a1230,#101a2e 70%);border-color:#5b3a6e}
.sponbuy h3{font-size:26px;color:#fff;line-height:1.12}
.sponbuy p{color:var(--muted);margin-top:7px;font-size:14.5px}
.sponbuy .price{color:var(--lime);font-weight:900;font-size:19px;margin-top:12px}
.sponbuy.v2{padding:0;border:1.5px solid #3a5216;background:var(--surface);justify-content:flex-start;transition:border-color .15s,transform .15s,box-shadow .15s}
.sponbuy.v2:hover{border-color:var(--lime);transform:translateY(-2px);box-shadow:0 14px 34px rgba(163,230,53,.12)}
.sponbuy .sponvisual{position:relative;display:flex;align-items:center;justify-content:center;gap:14px;min-height:118px;padding:46px 16px 18px;background:radial-gradient(circle at 85% 15%,rgba(163,230,53,.28),transparent 55%),linear-gradient(140deg,#1c2f0d,#101a2e 75%)}
.sponbuy.alt .sponvisual{background:radial-gradient(circle at 85% 15%,rgba(192,132,252,.30),transparent 55%),linear-gradient(140deg,#2a1230,#101a2e 75%)}
.sponbuy .sponvisual .sponlabel{top:12px;left:12px}
.sponplus{display:flex;align-items:center;justify-content:center;width:52px;height:52px;flex:0 0 52px;border:2px dashed var(--lime);border-radius:50%;color:var(--lime);font-size:32px;font-weight:900;line-height:1}
.sponbuy.alt .sponplus{border-color:#c084fc;color:#c084fc}
.sponvisual-text{color:#fff;font-size:25px;font-weight:900;line-height:1.08;letter-spacing:-.5px}
.sponbuy-body{display:flex;flex-direction:column;padding:16px 20px 18px;flex:1}
.sponbuy-body h3{font-size:21px}
.sponbuy-body p{flex:1}
.sponbuy .price{align-self:flex-start;background:var(--lime);color:var(--on-lime);padding:8px 16px;border-radius:999px;font-size:16px}
.sponbuy.alt .price{background:#c084fc;color:#1c0a2e}
@media(max-width:640px){.sponbuy .sponvisual{min-height:96px;padding:40px 10px 12px;gap:9px}.sponplus{width:38px;height:38px;flex-basis:38px;font-size:24px}.sponvisual-text{font-size:17px}.sponbuy-body{padding:12px 14px 14px}.sponbuy-body h3{font-size:16px;margin-top:0}.sponbuy-body p{display:block;font-size:12.5px;margin-top:5px}.sponbuy .price{font-size:13.5px;padding:6px 12px}}
@media(max-width:900px){.hero-grid{grid-template-columns:1fr;gap:18px}.hero-collage{min-height:0;display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.hero-collage a{position:static;width:auto;transform:none!important;border-width:1.5px;border-radius:12px}}
@media(max-width:860px){.spongrid{grid-template-columns:1fr}.sponside{grid-template-rows:none;grid-template-columns:1fr 1fr}}
@media(max-width:640px){
.wrap{padding:0 14px}
.dateline{display:none}
.topbar-in{gap:8px;padding-top:9px;padding-bottom:9px}
.logo{gap:7px}.logo img{width:30px;height:30px}.wm{gap:6px}.wm-main{font-size:17px}.wm-daily{font-size:9px;padding:5px 6px 5px 8px}
@media(max-width:400px){.logo{gap:6px}.logo img{width:26px;height:26px}.wm{gap:5px}.wm-main{font-size:15px}.wm-daily{font-size:8.5px;letter-spacing:.14em;padding:4px 5px 4px 7px}.langsel{max-width:64px}}
nav.main{gap:2px}nav.main a{padding:6px 6px;font-size:12.5px}
nav.main a[href$="/submit/"]{display:none}
.langsel{max-width:74px;padding:5px 4px;font-size:11.5px}
.search-icon{width:32px;height:32px}
.hero{padding:16px 0 2px}
.statstrip{margin-bottom:12px;padding:6px 12px;font-size:12px;max-width:100%}
.hero h1{font-size:37px;line-height:1.05}
.hero p{font-size:14.5px;margin-top:8px}
.searchbar{margin-top:14px}.searchbar input{padding:12px 18px;font-size:15px}
.hero-btns{flex-wrap:nowrap;margin-top:10px;gap:8px}
.hero-btns .btn{flex:1;text-align:center;padding:12px 8px;font-size:14.5px;white-space:nowrap}
.hero-collage{display:block;position:relative;min-height:215px;margin-top:6px}.hero-collage a{position:absolute;width:60%}.hero-collage a:nth-child(1){left:0;top:22px;transform:rotate(-4deg)!important}.hero-collage a:nth-child(2){right:0;top:0;transform:rotate(3deg)!important}.hero-collage a:nth-child(3){left:20%;bottom:0;transform:rotate(-1.5deg)!important}
.sponshow{margin:20px 0 4px}
.sponshow-head{margin-bottom:9px}.sponshow-head span{display:none}
.sponbig{grid-template-columns:1fr;min-height:0;border-radius:18px}
.sponbig img{min-height:0;height:185px}
.sponbig .sponbody{padding:16px 18px 18px}
.sponbig h3{font-size:27px;margin-top:6px}
.sponbig p{font-size:14px;margin-top:6px}
.sponbtns{margin-top:14px}.sponbig .playbig{padding:11px 24px;font-size:15px}.detailsbtn{padding:10px 20px;font-size:14.5px}
.sponside{grid-template-columns:1fr 1fr;gap:9px}
.sponbuy{padding:14px;border-radius:16px}
.sponbuy h3{font-size:16.5px;margin-top:10px}
.sponbuy p{display:none}
.sponbuy .price{font-size:14.5px;margin-top:8px}
.sponlabel.big{font-size:10.5px;padding:4px 10px;top:10px;left:10px}
.section-head{margin:26px 0 4px}.section-head h2{font-size:20px}
h2.section{font-size:20px;margin:26px 0 4px}
.section-note{font-size:13px}
.mosaic{grid-template-columns:repeat(3,1fr);gap:8px}
.mcard .mmeta span:nth-child(2){display:none}
.grid{grid-template-columns:repeat(3,1fr)}
}
.promote{margin:18px 0 4px;border:1px solid var(--line);border-radius:20px;padding:20px;background:linear-gradient(135deg,var(--surface2),var(--surface))}
.promote-head{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap}
.promote-head h2{font-size:22px;font-weight:850;color:#fff;letter-spacing:-.5px}
.promote-head span{color:var(--muted);font-size:13.5px}
.promote-head a{margin-left:auto;color:var(--lime);font-weight:800;font-size:14px;text-decoration:none}
.pricegrid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:16px}
.pricecard{display:block;border:1px solid var(--line);border-radius:16px;padding:18px;text-decoration:none;background:rgba(7,11,20,.45);transition:border-color .15s,transform .15s}
.pricecard:hover{border-color:var(--lime);transform:translateY(-2px)}
.pricecard.hot{border:2px solid var(--lime);background:linear-gradient(150deg,#1c2f0d,#101a2e 75%)}
.pricecard .pname{font-size:12px;font-weight:900;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
.pricecard.hot .pname{color:var(--lime)}
.pricecard .pprice{font-size:38px;font-weight:850;color:#fff;line-height:1.1;margin-top:6px}
.pricecard .pplays{color:var(--lime);font-weight:800;font-size:14.5px}
.pricecard p{color:var(--muted);font-size:13.5px;margin-top:6px}
@media(max-width:640px){.promote{padding:16px}.promote-head h2{font-size:19px}.promote-head span{display:none}
.pricegrid{gap:8px}.pricecard{padding:13px 11px;border-radius:14px}.pricecard .pprice{font-size:27px}
.pricecard p{display:none}.pricecard .pplays{font-size:12.5px}.pricecard .pname{font-size:10.5px}}
.quickbar{position:sticky;top:61px;z-index:45;display:flex;gap:8px;align-items:center;overflow-x:auto;scrollbar-width:none;padding:9px 0;margin-top:14px;background:rgba(7,11,20,.94);backdrop-filter:blur(10px);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.quickbar::-webkit-scrollbar{display:none}
.quickbar input{flex:0 0 190px;background:var(--surface);border:1.5px solid var(--line);border-radius:999px;padding:10px 15px;color:#fff;font-size:14px;outline:none}
.quickbar input:focus{border-color:var(--lime)}
.quickbar a{flex:0 0 auto;border:1px solid var(--line);background:var(--surface);border-radius:999px;padding:11px 14px;text-decoration:none;font-size:13.5px;font-weight:750;color:var(--muted)}
.quickbar a:hover,.quickbar a.hot{color:var(--on-lime);background:var(--lime);border-color:var(--lime)}
.scrollrow{flex-wrap:nowrap;overflow-x:auto;padding-bottom:8px;scrollbar-width:none}
.scrollrow::-webkit-scrollbar{display:none}.scrollrow a{flex:0 0 auto}
[id^="cat-"],#browse,#trending{scroll-margin-top:122px}
@media(max-width:640px){.quickbar{top:51px;margin:8px -14px 0;padding:8px 14px}.quickbar input{flex-basis:158px;padding:9px 13px}.quickbar a{padding:8px 12px;font-size:13px}
.hero{padding-top:12px}.hero h1{font-size:34px}.hero p{font-size:14px}.searchbar{margin-top:11px}.searchbar input{padding:11px 16px}
.hero-collage{min-height:168px;margin-top:2px}.hero-btns .btn{padding:10px 8px}
.section-head{margin:22px 0 3px}h2.section{margin:22px 0 3px}.section-note{margin-bottom:10px}
.catpreview-note{display:none}.sponshow{margin-top:18px}.sponbig img{height:150px}.promote{margin-top:12px;padding:14px}
.shelf{padding:15px;margin:18px 0}.playlist{padding:15px;margin:16px 0}.banner{padding:17px;margin-top:16px}
.dropmail{padding:18px;margin-top:22px}.feature{padding:15px;margin-top:16px}footer{margin-top:40px}}
@media(max-width:640px){.hero{padding-top:10px}.statstrip{margin-bottom:8px}.hero h1{font-size:32px;line-height:1.02}.hero p,.hero .searchbar,.hero-btns,.hero-collage{display:none}.quickbar{margin-top:10px}.section-head#trending{margin-top:16px}.section-head#trending+.section-note{display:none}.filterrow{flex-wrap:nowrap;overflow-x:auto;padding-bottom:6px;scrollbar-width:none}.filterrow::-webkit-scrollbar{display:none}.filterrow .fpill{flex:0 0 auto}}
.footsocial{margin-top:12px;display:flex;gap:8px;flex-wrap:wrap}
.footsocial a{border:1px solid var(--line);border-radius:999px;padding:7px 14px;text-decoration:none;font-size:13px;font-weight:700;color:var(--muted)}
.footsocial a:hover{color:var(--lime);border-color:var(--lime)}
.shelf{background:linear-gradient(120deg,#101f38,#0d2a1a);border:1px solid var(--line);border-radius:18px;padding:20px;margin:26px 0}
.shelf h2{font-size:24px;color:#fff}.shelf .stats{display:flex;gap:10px;flex-wrap:wrap;margin:14px 0}
.shelf .stat{background:rgba(7,11,20,.55);border:1px solid var(--line);border-radius:14px;padding:10px 16px;min-width:118px}
.shelf .stat b{display:block;font-size:24px;color:var(--lime);line-height:1.15}
.shelf .stat span{font-size:12px;color:var(--muted)}
.shelf .checks{display:flex;gap:8px;flex-wrap:wrap;margin:12px 0}
.shelf .check{border:1.5px solid var(--line);border-radius:999px;padding:7px 14px;font-size:14px;font-weight:650;color:var(--muted);text-decoration:none}
.shelf .check.done{border-color:var(--lime);color:var(--lime)}
.progress{height:10px;background:var(--surface);border:1px solid var(--line);border-radius:999px;overflow:hidden;margin:10px 0}
.progress i{display:block;height:100%;background:var(--lime);border-radius:999px;transition:width .4s}
.pickgrid{display:flex;gap:8px;flex-wrap:wrap;margin:16px 0}
.pickgrid button{border:1.5px solid var(--line);background:var(--surface);color:var(--text);border-radius:999px;padding:8px 14px;font:650 14px inherit;cursor:pointer}
.pickgrid button.on{border-color:var(--lime);color:var(--on-lime);background:var(--lime)}
.setrow{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-top:14px}
.setrow input[type=text]{background:var(--surface);border:1.5px solid var(--line);color:#fff;border-radius:999px;padding:11px 16px;font:inherit;min-width:220px}
.ratebox{margin:14px 0;padding:14px 16px;border:1.5px solid var(--line);border-radius:16px;background:var(--surface)}
.ratebox b{color:#fff}
.stars{display:inline-flex;gap:2px;vertical-align:middle;margin:0 8px}
.stars button{background:none;border:0;cursor:pointer;font-size:30px;line-height:1;padding:4px 2px;color:var(--faint)}
.stars button.on{color:#facc15}
.stars button:disabled{cursor:default;opacity:.85}
.rate-note{color:var(--muted);font-size:14px}
.newstrip{display:flex;align-items:flex-start;gap:10px;overflow-x:auto;padding:4px 2px 12px;scroll-snap-type:x mandatory}
.newstrip .card{min-width:230px;max-width:230px;scroll-snap-align:start}@media(max-width:640px){.newstrip .card{min-width:39vw;max-width:39vw}}
.playlist{margin:22px 0;padding:18px;border:1.5px solid var(--line);border-radius:18px;background:linear-gradient(120deg,#101a2e,#12261a)}
.playlist .checks{display:flex;gap:8px;flex-wrap:wrap;margin:12px 0}
.playlist .check{border:1.5px solid var(--line);border-radius:999px;padding:8px 14px;font-size:14px;font-weight:650;color:var(--muted);text-decoration:none}
.playlist .check.done{border-color:var(--lime);color:var(--lime)}
.statstrip{display:inline-flex;gap:8px;flex-wrap:wrap;align-items:center;margin:0 0 16px;border:1px solid var(--line);background:var(--surface);border-radius:999px;padding:7px 15px;font-size:13px;color:var(--muted)}
.statstrip .dot{width:8px;height:8px;border-radius:50%;background:var(--lime);flex:0 0 auto}
.statstrip a{color:var(--lime);font-weight:800;text-decoration:none}
.statstrip b{color:#fff}
@media(max-width:640px){.statstrip .hide-m{display:none}}
.browsebar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:18px 0 6px}
.browsebar input,.browsebar select{background:var(--surface);border:1.5px solid var(--line);color:#fff;border-radius:999px;padding:11px 16px;font:inherit;min-width:0}
.browsebar input{flex:1 1 220px}.browsebar input:focus,.browsebar select:focus{border-color:var(--lime);outline:none}
.claimrow{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}
.claimrow a{border:1px solid var(--line);background:var(--surface);border-radius:999px;padding:7px 13px;font-size:13px;font-weight:650;color:var(--muted);text-decoration:none}
.claimrow a:hover{color:var(--lime);border-color:var(--lime)}
.leveline{color:var(--muted);font-size:14px;margin-top:12px}.leveline b{color:#fff}
.prose ol{margin:0 0 12px 20px;color:#c8d4e6}.prose h3{font-size:18px;font-weight:750;color:#fff;margin:20px 0 6px}
.prose input,.prose select,.prose textarea{background:var(--surface);border:1.5px solid var(--line);color:#fff;font:inherit}
.prose input:focus,.prose select:focus,.prose textarea:focus{border-color:var(--lime);outline:none}
.fine{font-size:13px;color:var(--faint)}
.skiplink{position:absolute;left:-9999px;top:0;background:var(--lime);color:var(--on-lime);font-weight:800;padding:12px 20px;border-radius:0 0 12px 0;z-index:99}
.skiplink:focus{left:0}
:focus-visible{outline:3px solid var(--lime);outline-offset:2px}
.prose a,.section-note a,footer p a{text-decoration:underline;text-underline-offset:3px}
footer .cols a{display:inline-block;padding:5px 0}
.section-head a,.crumbs a,.statstrip a{padding:6px 2px;display:inline-block}
/* Engagement: today's-drop progress strip + back-for-more banner (2026-12-19) */
.dropstrip{display:flex;gap:14px;align-items:center;background:linear-gradient(120deg,#101f38,#0d2a1a);border:1px solid var(--line);border-radius:16px;padding:12px 16px;margin-top:14px}
.ringwrap{position:relative;flex:0 0 52px;width:52px;height:52px}
.ringwrap svg{width:52px;height:52px;transform:rotate(-90deg)}
.ringwrap circle{fill:none;stroke-width:5}
.ring-bg{stroke:var(--surface)}
.ring-fg{stroke:var(--lime);stroke-linecap:round;stroke-dasharray:113.1;stroke-dashoffset:113.1;transition:stroke-dashoffset .5s}
.ringwrap b{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:#fff;font-size:14px}
.dropstrip-main{flex:1;min-width:0}
.dropstrip-main>b{display:block;color:#fff;font-size:16.5px}
.dropstrip-main>span{display:block;color:var(--muted);font-size:13.5px;margin:1px 0 7px}
.dropchips{display:flex;gap:7px;overflow-x:auto;scrollbar-width:none;padding-bottom:2px}
.dropchips::-webkit-scrollbar{display:none}
.dropchip{flex:0 0 auto;border:1.5px solid var(--line);border-radius:999px;padding:6px 12px;font-size:13px;font-weight:650;color:var(--muted);text-decoration:none;white-space:nowrap}
.dropchip:hover{color:#fff;border-color:var(--lime)}
.dropchip.done{border-color:var(--lime);color:var(--lime)}
.dropnext{flex:0 0 auto;background:var(--lime);color:var(--on-lime);font-weight:800;text-decoration:none;border-radius:999px;padding:11px 16px;font-size:14px;white-space:nowrap}
.returnbanner{display:flex;gap:12px;align-items:center;flex-wrap:wrap;background:linear-gradient(120deg,#2a1a4a,#0d2a1a);border:1.5px solid var(--lime);border-radius:16px;padding:12px 16px;margin-top:14px}
.rb-text{flex:1;min-width:220px;color:var(--muted);font-size:15px}
.rb-text b{color:#fff}
.rb-meta{color:var(--faint);font-size:13px}
.rb-btns{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.rb-play{background:var(--lime);color:var(--on-lime);font-weight:800;text-decoration:none;border-radius:999px;padding:10px 16px;font-size:14px}
.rb-details{border:1.5px solid var(--line);color:var(--muted);font-weight:700;text-decoration:none;border-radius:999px;padding:9px 14px;font-size:14px}
.rb-close{background:none;border:none;color:var(--faint);font-size:16px;cursor:pointer;padding:6px}
@media(max-width:640px){.dropstrip{gap:10px;padding:10px 12px;margin-top:10px}.ringwrap{flex-basis:46px;width:46px;height:46px}.ringwrap svg{width:46px;height:46px}.dropstrip-main>b{font-size:15px}.dropnext{display:none}.returnbanner{padding:11px 13px}.rb-text{font-size:14px}}
/* Micro-interactions (Dharmesh, 2026-12-19): click par turant feedback —
   premium feel chhoti cheezon se aata hai. Halka rakha hai, koi delay nahi. */
.btn,.fpill,.playbig,.dropnext,.rb-play,.sharebar a,.sharebar button,.upvote,.chip{transition:transform .12s ease,background-color .15s,border-color .15s,color .15s}
.btn:active,.fpill:active,.playbig:active,.dropnext:active,.rb-play:active,.sharebar a:active,.sharebar button:active,.upvote:active,.search-icon:active{transform:scale(.96)}
.card:active{transform:scale(.995)}
@keyframes pp-pop{0%{transform:scale(1)}40%{transform:scale(1.45)}70%{transform:scale(.9)}100%{transform:scale(1)}}
.pp-pop{animation:pp-pop .38s ease}
@keyframes pp-spin{to{transform:rotate(360deg)}}
.pp-spinner{display:inline-block;width:13px;height:13px;margin-right:7px;vertical-align:-2px;border:2px solid rgba(22,38,10,.35);border-top-color:var(--on-lime);border-radius:50%;animation:pp-spin .6s linear infinite}
.pp-opening{opacity:.85;pointer-events:none}
@keyframes pp-fadeup{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
.pp-fade>*{animation:pp-fadeup .32s ease both}
.pp-fade>*:nth-child(2){animation-delay:.03s}.pp-fade>*:nth-child(3){animation-delay:.06s}
.pp-fade>*:nth-child(4){animation-delay:.09s}.pp-fade>*:nth-child(5){animation-delay:.12s}
.pp-fade>*:nth-child(6){animation-delay:.15s}
.card.pp-removing{transition:opacity .28s ease,transform .28s ease;opacity:0;transform:translateX(46px) scale(.96)}
.pp-toast{position:fixed;left:50%;bottom:22px;transform:translate(-50%,16px);z-index:80;display:flex;gap:14px;align-items:center;background:#16233c;color:#fff;border:1px solid var(--lime);border-radius:999px;padding:11px 12px 11px 18px;font-size:14px;font-weight:650;box-shadow:0 14px 38px rgba(0,0,0,.55);opacity:0;pointer-events:none;transition:opacity .25s ease,transform .25s ease;max-width:calc(100vw - 28px)}
.pp-toast.show{opacity:1;transform:translate(-50%,0);pointer-events:auto}
.pp-toast button{background:var(--lime);color:var(--on-lime);border:0;border-radius:999px;padding:7px 15px;font:800 13.5px inherit;cursor:pointer}
.pp-toast button:active{transform:scale(.95)}
.pp-toast span{white-space:nowrap}
@media(max-width:640px){.pp-toast{font-size:13.5px;padding:10px 10px 10px 15px;gap:10px}}
.sharebar button.pp-copied{background:var(--lime);color:var(--on-lime);border-color:var(--lime)}
.stars button{transition:transform .15s ease,color .15s}
.stars button:hover{transform:scale(1.18)}
@media(prefers-reduced-motion:reduce){.pp-pop,.pp-fade>*,.pp-spinner{animation:none!important}
.btn,.fpill,.playbig,.dropnext,.rb-play,.sharebar a,.sharebar button,.upvote,.card,.pp-toast{transition:none!important}
.card.pp-removing{transition:none!important}}
/* Style 1 side menu (Dharmesh, 2026-12-21) */
.menu-btn{background:var(--surface);border:1px solid var(--line);color:#fff;width:44px;height:44px;border-radius:50%;cursor:pointer;font-size:19px;line-height:1;flex:0 0 auto}
.menu-btn:hover{border-color:var(--lime);color:var(--lime)}
.side-scrim{position:fixed;inset:0;background:rgba(2,6,14,.62);z-index:70;opacity:0;pointer-events:none;transition:opacity .22s}
.side-scrim.open{opacity:1;pointer-events:auto}
.side-menu{position:fixed;top:0;left:0;bottom:0;width:min(340px,88vw);z-index:71;background:#0b1426;border-right:1px solid var(--line);box-shadow:24px 0 60px rgba(0,0,0,.5);transform:translateX(-105%);visibility:hidden;transition:transform .24s ease,visibility 0s .24s;overflow-y:auto;padding:16px 16px 22px}
.side-menu.open{transform:none;visibility:visible;transition:transform .24s ease}
.side-head{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:8px}
.side-head b{color:#fff;font-size:17px}
.side-close{background:var(--surface);border:1px solid var(--line);color:#fff;width:40px;height:40px;border-radius:50%;cursor:pointer;font-size:17px}
.side-sec{font-size:11px;font-weight:850;letter-spacing:.15em;text-transform:uppercase;color:var(--lime);margin:18px 2px 8px}
.side-link{display:flex;align-items:center;gap:11px;text-decoration:none;padding:10px 10px;border-radius:13px;color:var(--text)}
.side-link:hover{background:var(--surface)}
.side-ico{width:38px;height:38px;border-radius:11px;display:grid;place-items:center;font-size:18px;flex:0 0 auto;background:var(--surface2);border:1px solid var(--line)}
.side-link b{display:block;color:#fff;font-size:14.5px;line-height:1.2}
.side-link small{display:block;color:var(--faint);font-size:12px;margin-top:2px}
.side-new{margin-left:auto;background:var(--lime);color:var(--on-lime);font-size:10px;font-weight:900;letter-spacing:.08em;padding:3px 7px;border-radius:999px}
.side-count{margin-left:auto;color:var(--lime);font-weight:800;font-size:12.5px}
.side-boost{display:block;text-decoration:none;margin-top:18px;padding:15px;border-radius:16px;background:linear-gradient(135deg,#1d3310,#10251d);border:1px solid #3a5216;color:#fff}
.side-boost b{display:block;font-size:16px}.side-boost span{color:var(--muted);font-size:13px}
.side-submit{display:block;text-align:center;text-decoration:none;margin-top:12px;padding:14px;border-radius:999px;background:var(--lime);color:var(--on-lime);font-weight:900}
.side-note{text-align:center;color:var(--faint);font-size:12px;margin-top:8px}
body.menu-open{overflow:hidden}
@media(max-width:640px){.topbar-in{gap:7px}.menu-btn{width:40px;height:40px}}
/* Foundplay-type trending rows */
.trend .t-main{min-width:0;flex:1}
.trend .t-name{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.trend .t-meta{display:block;margin-top:2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.trend .plays{min-width:76px}
.trend .plays b{display:block;color:#fff;font-size:14px}
.trend .plays span{font-size:11px;color:var(--faint)}
.trend .spon-mini{display:inline-block;background:rgba(163,230,53,.14);color:var(--lime);border:1px solid #3a5216;border-radius:999px;padding:1px 7px;font-size:10.5px;font-weight:800;margin-left:6px;vertical-align:2px}
@media(max-width:640px){.trend .plays{display:block;min-width:46px}.trend .plays b{font-size:12px}.trend .upvote{display:block;min-width:52px;padding:7px 6px;font-size:12.5px}.trend .t-name{font-size:14px}}
/* Speed/CLS (2026-12-21): reserve space so JS updates never push the page */
.dateline{min-height:20px}
.dropchips{min-height:34px}
.dropstrip-main>span{min-height:20px}
.newstrip{min-height:218px}
.trend-row{min-height:82px}
.trend .upvote{min-width:58px}
@media(max-width:640px){.newstrip{min-height:calc(39vw*.625 + 70px)}.trend-row{min-height:66px}}

/* ===== New UI v6 (Dharmesh haan, 2026-12-26): PC sidebar + mobile app ===== */
.pp-searchrow{display:flex;gap:12px;align-items:center;margin-top:16px}
.pp-searchrow .searchbar{flex:1;max-width:none;margin:0}
.pp-searchrow .searchbar input{height:52px;border-radius:14px;font-size:16px}
.pp-surprise{height:52px;padding:0 20px;border-radius:14px;border:1px solid var(--line);background:var(--surface);color:#fff;font-weight:800;cursor:pointer;white-space:nowrap}
.pp-surprise:hover{border-color:var(--lime);color:var(--lime)}
.pp-wow{position:relative;overflow:hidden;border:1px solid rgba(166,74,207,.45);border-radius:24px;margin:16px 0 14px;background:radial-gradient(560px 300px at 12% -40%,rgba(163,230,53,.24),transparent 60%),radial-gradient(640px 340px at 92% -20%,rgba(166,74,207,.34),transparent 62%),linear-gradient(120deg,#16260c,#0d1428 55%,#160f2b);box-shadow:0 24px 60px rgba(0,0,0,.5),0 18px 54px -18px rgba(166,74,207,.55),inset 0 1px 0 rgba(255,255,255,.06)}
.pp-wowgrid{display:grid;grid-template-columns:1.25fr .95fr;gap:22px;padding:26px 28px 18px;align-items:center;position:relative;z-index:2}
.pp-livechips{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:14px}
.pp-livechip{display:inline-flex;align-items:center;gap:7px;background:rgba(5,8,15,.72);border:1px solid #33511c;border-radius:99px;padding:7px 13px;font-size:13px;font-weight:800;color:#fff}
.pp-livechip b{color:var(--lime)}
.pp-wow h1{font-size:47px;line-height:1.04;letter-spacing:-1.2px;font-weight:900;color:#fff}
.pp-wow h1 .num{color:var(--lime);text-shadow:0 0 26px rgba(163,230,53,.45)}
.pp-wow h1 .stop{color:var(--lime)}
.pp-wow .sub{color:#c3d2e8;font-size:16.5px;line-height:1.5;margin:12px 0 18px;max-width:520px}
.pp-cta{display:flex;gap:11px;flex-wrap:wrap;align-items:center}
.pp-playnow{background:linear-gradient(135deg,var(--lime),var(--lime-dark));color:var(--on-lime);border:0;font-weight:900;font-size:17px;padding:15px 26px;border-radius:14px;box-shadow:0 12px 30px rgba(132,204,22,.35);text-decoration:none}
.pp-browse{background:rgba(255,255,255,.06);color:#fff;border:1px solid var(--line);font-weight:800;font-size:15.5px;padding:15px 20px;border-radius:14px;text-decoration:none}
.pp-countdown{color:var(--muted);font-size:13.5px;font-weight:700}
.pp-countdown b{color:#fff;font-variant-numeric:tabular-nums}
.pp-heroshow{position:relative;overflow:hidden;border-radius:22px;min-width:0}
.pp-htrack{display:flex;transition:transform .9s cubic-bezier(.22,.8,.24,1);will-change:transform}
.pp-hslide{flex:0 0 100%;min-width:0;padding:4px}
.pp-featured{position:relative;border-radius:20px;overflow:hidden;border:1px solid rgba(166,74,207,.65);box-shadow:0 20px 44px rgba(0,0,0,.55),0 14px 40px -14px rgba(166,74,207,.7);height:100%}
.pp-fimg{display:block}.pp-fimg img{width:100%;height:238px;object-fit:cover;display:block;background:#0b1220}
.pp-fbadge{position:absolute;top:12px;left:12px;background:linear-gradient(135deg,#b45ce0,#8b3bb8);color:#fff;box-shadow:0 6px 18px rgba(166,74,207,.55);font-size:11px;font-weight:900;letter-spacing:1.2px;padding:6px 10px;border-radius:8px}
.pp-fvote{position:absolute;top:12px;right:12px;background:rgba(5,8,15,.85);color:#fff;border:1px solid rgba(255,255,255,.2);border-radius:99px;padding:7px 12px;font-weight:800;font-size:13.5px;cursor:pointer}
.pp-fvote.voted{background:var(--lime);color:var(--on-lime)}
.pp-fbar{position:absolute;left:0;right:0;bottom:0;display:flex;align-items:center;gap:12px;padding:44px 16px 14px;background:linear-gradient(transparent,rgba(4,7,13,.96) 42%);pointer-events:none}
.pp-fbar b{font-size:23px;display:block;line-height:1.1;color:#fff}
.pp-fbar span{color:#b9c9de;font-size:13.5px}
.pp-fplay{margin-left:auto;background:#05080f;color:#fff;border:1.5px solid rgba(255,255,255,.25);border-radius:99px;padding:13px 22px;font-weight:900;font-size:16px;box-shadow:0 10px 24px rgba(0,0,0,.6);text-decoration:none;pointer-events:auto;white-space:nowrap}
.pp-harrow{position:absolute;top:42%;transform:translateY(-50%);z-index:6;width:42px;height:42px;border-radius:50%;background:rgba(5,8,15,.85);color:#fff;border:1.5px solid rgba(163,230,53,.5);font-size:21px;font-weight:900;display:flex;align-items:center;justify-content:center;cursor:pointer}
.pp-harrow.prev{left:8px}.pp-harrow.next{right:8px}
.pp-dots{display:flex;gap:7px;justify-content:center;align-items:center;margin-top:12px}
.pp-dot{width:9px;height:9px;border-radius:99px;border:0;padding:0;background:#33465f;transition:all .35s;cursor:pointer}
.pp-dot.on{width:30px;background:var(--lime)}
.pp-dcount{color:var(--muted);font-size:12.5px;font-weight:800;margin-left:5px;font-variant-numeric:tabular-nums}
.pp-gameline{position:relative;z-index:1;border-top:1px solid rgba(163,230,53,.18);background:rgba(5,8,15,.5);overflow:hidden;padding:12px 0 14px;cursor:grab;touch-action:pan-y;-webkit-mask-image:linear-gradient(90deg,transparent,#000 5%,#000 95%,transparent);mask-image:linear-gradient(90deg,transparent,#000 5%,#000 95%,transparent)}
.pp-gameline:active{cursor:grabbing}
.pp-gltrack{display:flex;width:max-content;will-change:transform}
.pp-glitem{position:relative;flex:0 0 auto;width:150px;height:94px;margin-right:12px;border-radius:14px;overflow:hidden;border:1px solid var(--line);background:var(--surface);user-select:none;text-decoration:none}
.pp-glitem img{width:100%;height:100%;object-fit:cover;display:block;pointer-events:none}
.pp-glitem:hover{border-color:var(--lime)}
.pp-glname{position:absolute;left:0;right:0;bottom:0;padding:22px 10px 7px;font-size:13.5px;font-weight:800;color:#fff;background:linear-gradient(transparent,rgba(4,7,13,.94) 55%);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.pp-glplay{position:absolute;top:7px;right:7px;background:#05080f;color:#fff;border:1px solid rgba(255,255,255,.3);border-radius:99px;padding:4px 9px;font-size:11px;font-weight:900}
.pp-ny-strip{display:flex;gap:16px;align-items:center;background:linear-gradient(100deg,#233312,#171233 78%);border:1px solid rgba(166,74,207,.5);box-shadow:0 14px 38px -18px rgba(166,74,207,.65);border-radius:20px;padding:14px 18px;margin:14px 0}
.pp-ny-strip img{width:150px;height:92px;object-fit:cover;border-radius:14px}
.pp-ny-strip small{color:var(--lime);font-weight:900;letter-spacing:1.6px;font-size:11px}
.pp-ny-strip h2{font-size:23px;margin:3px 0;color:#fff}
.pp-ny-strip p{color:var(--muted);font-size:14px}
.pp-ny-strip .go{margin-left:auto;background:var(--lime);color:var(--on-lime);font-weight:900;padding:13px 20px;border-radius:13px;white-space:nowrap;text-decoration:none}
.pp-sponsor{margin:22px 0 4px}
.pp-sponhead{display:flex;align-items:baseline;justify-content:space-between;margin:0 2px 12px}
.pp-sponhead h2{font-size:22px;color:#fff}
.pp-sponhead a{color:var(--lime);font-weight:700;font-size:14px;text-decoration:none}
.pp-sponslider{position:relative;overflow:hidden;border-radius:20px;border:1px solid rgba(166,74,207,.5);box-shadow:0 16px 44px -18px rgba(166,74,207,.65)}
.pp-spontrack{display:flex;transition:transform .65s cubic-bezier(.22,.8,.24,1);will-change:transform}
.pp-sponslide{flex:0 0 100%;min-width:0}
.pp-heroslot{height:100%;min-height:168px;border:2px dashed #4a6b26;background:linear-gradient(120deg,#1c2f10,#0e1a30 72%);border-radius:20px;padding:22px 72px;display:flex;gap:18px;align-items:center}
.pp-sponslide.s2 .pp-heroslot{background:linear-gradient(120deg,#123324,#0e1a30 72%);border-color:#2f6b4a}
.pp-sponslide.s3 .pp-heroslot{background:linear-gradient(120deg,#2a1e4d,#0e1a30 72%);border-color:#5b4a8a}
.pp-sponslide.s4 .pp-heroslot{background:linear-gradient(120deg,#3a2a08,#141a2a 72%);border-color:#8a6d1f}
.pp-sponslide.s4 .pp-tag{background:#facc15}
.pp-plus{flex:0 0 auto;width:74px;height:74px;border-radius:50%;background:rgba(163,230,53,.14);border:2px dashed #4a6b26;color:var(--lime);font-size:40px;font-weight:900;display:flex;align-items:center;justify-content:center}
.pp-tag{display:inline-block;background:var(--lime);color:var(--on-lime);font-size:10.5px;font-weight:900;letter-spacing:1.4px;padding:4px 9px;border-radius:6px}
.pp-heroslot h3{font-size:27px;margin:8px 0 5px;letter-spacing:-.4px;color:#fff}
.pp-heroslot p{color:var(--muted);font-size:14.5px;line-height:1.5;max-width:520px}
.pp-sponbtns{display:flex;gap:10px;margin-top:14px;flex-wrap:wrap}
.pp-boost{background:var(--lime);color:var(--on-lime);font-weight:900;font-size:16px;padding:13px 22px;border-radius:13px;text-decoration:none}
.pp-plans{background:var(--surface2);color:#fff;border:1px solid var(--line);font-weight:800;padding:13px 18px;border-radius:13px;text-decoration:none}
.pp-sponarrow{position:absolute;top:50%;transform:translateY(-50%);z-index:5;width:44px;height:44px;border-radius:50%;background:rgba(5,8,15,.82);color:#fff;border:1.5px solid rgba(163,230,53,.45);font-size:22px;font-weight:900;display:flex;align-items:center;justify-content:center;cursor:pointer}
.pp-sponarrow.prev{left:12px}.pp-sponarrow.next{right:12px}
.pp-cols{display:grid;grid-template-columns:1.25fr 1fr;gap:26px;align-items:start}
.pp-makerbox{border:1px solid var(--line);background:var(--surface);border-radius:16px;padding:20px;margin-top:38px}
.pp-makerbox b{font-size:17px;color:#fff}
.pp-makerbox p{color:var(--muted);font-size:14px;line-height:1.55;margin:8px 0 14px}
.pp-makerbox .pp-mbtn{display:block;text-align:center;background:var(--lime);color:var(--on-lime);font-weight:900;padding:13px;border-radius:12px;text-decoration:none}
.pp-makerbox .pp-mbtn.ghost{margin-top:10px;background:var(--surface2);color:#fff;border:1px solid var(--line)}
.pp-side{display:none}
.pp-bottomnav{display:none}
.pp-askbtn{position:fixed;right:20px;bottom:20px;z-index:70;background:linear-gradient(135deg,#a3e635 0%,#7ac74f 38%,#a64acf 115%);color:#101a05;border:1px solid rgba(255,255,255,.22);font-weight:900;font-size:16px;padding:16px 22px;border-radius:99px;box-shadow:0 14px 34px rgba(0,0,0,.55),0 12px 30px -10px rgba(166,74,207,.75);cursor:pointer;text-shadow:0 1px 0 rgba(255,255,255,.25)}
.pp-askpanel{position:fixed;right:20px;bottom:88px;z-index:71;width:min(400px,calc(100vw - 28px));max-height:min(640px,calc(100dvh - 120px));display:flex;flex-direction:column;background:#0d1729;border:1px solid rgba(166,74,207,.5);border-radius:22px;box-shadow:0 24px 60px rgba(0,0,0,.65);overflow:hidden}
.pp-askpanel[hidden]{display:none}
.pp-askhead{display:flex;align-items:center;gap:10px;padding:15px 17px;border-bottom:1px solid var(--line);background:linear-gradient(120deg,#16260c,#0d1729)}
.pp-askhead b{color:#fff;font-size:16.5px;display:block;line-height:1.2}
.pp-askhead span{color:var(--muted);font-size:12.5px}
.pp-askclose{margin-left:auto;background:var(--surface2);color:#fff;border:1px solid var(--line);width:36px;height:36px;border-radius:50%;cursor:pointer;flex:0 0 auto}
.pp-askmsgs{padding:14px;overflow-y:auto;display:flex;flex-direction:column;gap:10px;min-height:180px}
.pp-msg{max-width:88%;padding:10px 13px;border-radius:16px;font-size:14.5px;line-height:1.45}
.pp-msg.bot{background:var(--surface2);color:var(--text);border-bottom-left-radius:5px;align-self:flex-start}
.pp-msg.me{background:var(--lime);color:var(--on-lime);font-weight:700;border-bottom-right-radius:5px;align-self:flex-end}
.pp-askcard{display:flex;gap:11px;background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:10px;align-self:stretch}
.pp-askcard img{width:96px;height:60px;object-fit:cover;border-radius:11px;flex:0 0 auto}
.pp-askcard b{color:#fff;font-size:15px;display:block}
.pp-askcard span{color:var(--muted);font-size:12.5px;display:block;margin:2px 0 7px}
.pp-askcard .pp-acbtns{display:flex;gap:7px}
.pp-askcard .pp-acplay{background:#05080f;color:#fff;border:1px solid rgba(255,255,255,.3);border-radius:99px;padding:6px 13px;font-weight:900;font-size:12.5px;text-decoration:none}
.pp-askcard .pp-acdet{color:var(--lime);font-weight:800;font-size:12.5px;padding:6px 4px;text-decoration:none}
.pp-askchips{display:flex;gap:8px;padding:0 14px 10px;flex-wrap:wrap}
.pp-askchip{background:var(--surface);border:1px solid var(--line);color:var(--text);font-weight:750;padding:9px 14px;border-radius:99px;cursor:pointer;font-size:13.5px}
.pp-askchip:hover{border-color:var(--lime);color:var(--lime)}
.pp-askform{display:flex;gap:8px;padding:12px 14px calc(12px + env(safe-area-inset-bottom));border-top:1px solid var(--line)}
.pp-askform input{flex:1;min-width:0;background:var(--surface);border:1.5px solid var(--line);border-radius:99px;padding:12px 16px;color:#fff;font-size:15px;outline:none}
.pp-askform input:focus{border-color:var(--lime)}
.pp-askform button{background:var(--lime);color:var(--on-lime);border:0;font-weight:900;padding:12px 18px;border-radius:99px;cursor:pointer}
@media(min-width:1100px){
body:has(.pp-side) .wrap{margin-left:238px}
body:has(.pp-side) footer .wrap{margin-left:238px}
body:has(.pp-side) .topbar .logo,body:has(.pp-side) .menu-btn{display:none}
.pp-side{display:flex;flex-direction:column;gap:4px;position:fixed;left:0;top:0;bottom:0;width:238px;z-index:60;padding:20px 16px;border-right:1px solid var(--line);background:var(--bg2);overflow-y:auto}
.pp-side .pp-slogo{display:flex;align-items:center;gap:10px;padding:2px 6px 18px;text-decoration:none}
.pp-side .pp-slogo img{width:44px;height:44px;border-radius:50%}
.pp-side .pp-slogo b{font-size:19px;letter-spacing:.4px;color:#fff}
.pp-side .pp-slogo b i{color:var(--lime);font-style:normal}
.pp-side .pp-daily{background:var(--lime);color:var(--on-lime);font-weight:900;font-size:11px;padding:3px 8px;border-radius:99px;letter-spacing:1px}
.pp-side>a.pp-slink{display:flex;justify-content:space-between;align-items:center;padding:11px 12px;border-radius:12px;color:var(--muted);font-weight:600;font-size:15px;text-decoration:none}
.pp-side>a.pp-slink em{font-style:normal;font-size:12px;background:var(--surface2);padding:2px 8px;border-radius:99px}
.pp-side>a.pp-slink:hover{background:var(--surface);color:#fff}
.pp-boostbox{margin-top:auto;background:linear-gradient(150deg,#1a2b12,#101a2e);border:1px solid #33511c;border-radius:16px;padding:16px}
.pp-boostbox b{display:block;font-size:16px;color:#fff}
.pp-boostbox p{color:var(--muted);font-size:13px;margin:6px 0 12px;line-height:1.45}
.pp-boostbox a{display:block;text-align:center;background:var(--lime);color:var(--on-lime);font-weight:900;padding:12px;border-radius:12px;text-decoration:none}
.pp-boostbox a.pp-submitfree{margin-top:10px;background:var(--surface2);color:#fff;border:1px solid var(--line)}
}
@media(max-width:1099px){.pp-cols{grid-template-columns:1fr}.pp-makerbox{margin-top:14px}}
@media(max-width:760px){
.pp-surprise{display:none}
.pp-searchrow{margin-top:12px}
.pp-wow{background:none;border:0;border-radius:0;box-shadow:none;margin:8px 0 4px;overflow:visible}
.pp-wowgrid{display:block;padding:4px 0 0}
.pp-livechips{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;margin:2px -18px 10px;padding:0 18px}
.pp-livechips::-webkit-scrollbar{display:none}
.pp-livechip{flex:0 0 auto}
.pp-wow h1{font-size:31px;line-height:1.08}
.pp-wow .sub{font-size:14px;margin:8px 0 12px}
.pp-cta{gap:9px}
.pp-playnow{flex:1.4;padding:15px 10px;font-size:16px;border-radius:16px;text-align:center}
.pp-browse{flex:1;padding:15px 8px;border-radius:16px;text-align:center}
.pp-countdown{width:100%;text-align:center;padding:2px 0 4px}
.pp-heroshow{margin:12px -18px 0}
.pp-hslide{padding:0 18px}
.pp-featured{border-radius:22px}
.pp-fimg img{height:218px}
.pp-harrow{display:none}
.pp-gameline{margin:14px -18px 2px;padding:11px 0 13px;border-bottom:1px solid rgba(163,230,53,.14);background:rgba(16,26,46,.55)}
.pp-glitem{width:132px;height:86px;margin-right:10px;border-radius:13px}
.pp-glname{font-size:13px}
.pp-ny-strip{padding:12px;gap:12px;border-radius:18px}
.pp-ny-strip img{width:104px;height:76px}
.pp-ny-strip h2{font-size:18px}
.pp-ny-strip .go{display:none}
.pp-heroslot{min-height:172px;padding:15px 54px;gap:12px;border-radius:18px}
.pp-plus{display:none}
.pp-heroslot h3{font-size:20px;margin:6px 0 3px}
.pp-heroslot p{font-size:13px;line-height:1.42}
.pp-sponbtns{margin-top:10px;flex-wrap:nowrap}
.pp-boost{padding:11px 13px;font-size:14px;white-space:nowrap}
.pp-plans{padding:11px 12px;font-size:13.5px;white-space:nowrap}
.pp-sponarrow{width:38px;height:38px;font-size:19px}
.pp-sponarrow.prev{left:7px}.pp-sponarrow.next{right:7px}
body:has(.pp-bottomnav){padding-bottom:76px}
body:has(.pp-bottomnav) .cookiebar{bottom:86px}
.pp-bottomnav{display:grid;grid-template-columns:repeat(4,1fr);position:fixed;left:0;right:0;bottom:0;z-index:65;background:rgba(10,17,31,.97);border-top:1px solid var(--line);padding:8px 6px calc(8px + env(safe-area-inset-bottom))}
.pp-bottomnav a{text-align:center;color:var(--muted);font-size:12px;font-weight:700;padding:6px 0;border-radius:12px;text-decoration:none}
.pp-bottomnav a span{display:block;font-size:21px;margin-bottom:2px}
.pp-bottomnav a.on{color:var(--lime)}
.pp-askbtn{right:14px;bottom:92px;padding:15px 20px}
.pp-askpanel{left:0;right:0;bottom:0;width:100%;max-height:82dvh;border-radius:24px 24px 0 0;border-left:0;border-right:0;border-bottom:0}
body:has(.pp-bottomnav) .grid{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
}
@media(prefers-reduced-motion:reduce){.pp-htrack,.pp-spontrack{transition:none}}
.pp-side .pp-slogo{gap:7px}.pp-side .pp-slogo b{font-size:16.5px}
.pp-side>a.pp-slink{white-space:nowrap;font-size:14.5px}
@media(max-width:760px){body:has(.pp-bottomnav) nav.main a[href$="#browse"]{display:none}
body:has(.pp-bottomnav) .langsel{max-width:92px}
body:has(.pp-bottomnav) .cookiebar{bottom:152px}}

/* Mobile overlap fix (Dharmesh video, 2026-12-26): koi section dusre par na chadhe */
html,body{overflow-x:clip;max-width:100%}
img{max-width:100%}
@media(max-width:760px){
.pp-cols{grid-template-columns:minmax(0,1fr)}
.pp-cols>*{min-width:0}
.quickbar{position:static}
[id^="cat-"],#browse,#trending,#shelf{scroll-margin-top:76px}
.section-head{flex-wrap:wrap}
.pp-askbtn{padding:12px 16px;font-size:14px;bottom:88px}
}
@media(max-width:640px){
.wrap{padding:0 14px}
nav.main{display:none}
.topbar-in{justify-content:flex-start}
.langsel{margin-left:auto}
.pp-livechips{margin-left:-14px;margin-right:-14px;padding:0 14px}
.pp-heroshow{margin-left:-14px;margin-right:-14px}
.pp-hslide{padding:0 14px}
.pp-gameline{margin-left:-14px;margin-right:-14px}
.pp-fbar{padding:38px 12px 12px;gap:8px}
.pp-fbar b{font-size:19px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.pp-fbar>div{min-width:0}
.pp-fbar span{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.pp-fplay{padding:10px 15px;font-size:14px}
.grid{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:14px 10px}
.card h3{font-size:13.5px}
.card .playpill{font-size:11px;padding:4px 9px;right:6px;bottom:6px}
.card .votepill{top:6px;left:6px;padding:4px 8px;font-size:11.5px}
.mosaic{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12px 10px}
.mcard.big{grid-column:span 2;grid-row:auto}
.mcard .mname{font-size:13.5px}
.cattiles{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:10px}
.cattile .catlabel{font-size:15px;font-weight:800;padding:30px 12px 10px;line-height:1.25}
.cattile .catlabel small{font-size:12px;margin-top:2px}
.newstrip .card{min-width:44vw;max-width:44vw}
.newstrip{min-height:0}
.shelf{padding:16px 14px}
.shelf h2{font-size:21px}
.shelf .stats{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:9px}
.shelf .stat{min-width:0;padding:10px 12px}
.shelf .stat b{font-size:20px}
.badges{display:flex;flex-wrap:wrap;gap:6px 10px;line-height:1.7}
.sharebar a,.sharebar button{font-size:13.5px}
.promote{padding:14px 12px}
.pricegrid{grid-template-columns:repeat(3,minmax(0,1fr));gap:7px}
.pricecard{padding:12px 8px;min-width:0}
.pricecard .pprice{font-size:23px}
.pricecard .pplays{font-size:11.5px}
.trend-row{padding:10px 8px;gap:8px}
.trend img.t-thumb,.trend .t-thumbwrap{flex-basis:56px;width:56px}
.trend .rank-num{flex-basis:18px;font-size:17px}
.trend .upvote{min-width:50px;padding:7px 5px;font-size:12px}
.pp-heroslot{padding:15px 46px}
.pp-sponbtns{flex-wrap:wrap}
footer .cols{grid-template-columns:1fr 1fr}
}

/* Categories + slider saaf (Dharmesh dusra video, 2026-12-26) */
.pp-htrack{transition-duration:.5s}
.pp-spontrack{transition-duration:.45s}
.cattile .catlabel{background:linear-gradient(transparent,rgba(4,7,13,.92) 45%);text-shadow:0 1px 6px rgba(0,0,0,.8)}
@media(min-width:641px){.cattile .catlabel{font-size:16px;font-weight:800}}
@media(max-width:640px){
.cattile img{aspect-ratio:4/3}
.cattile .catlabel{padding-top:44px}
.pp-gameline{-webkit-mask-image:none;mask-image:none}
.pp-glitem{width:142px;height:90px}
body:has(.pp-bottomnav){padding-bottom:104px}
.pp-hslide{padding:0 14px}
}
"""


def side_menu_html():
    def link(href, icon, name, small, badge=""):
        return (f'<a class="side-link" href="{href}"><span class="side-ico" aria-hidden="true">{icon}</span>'
                f'<span><b>{esc(name)}</b><small>{esc(small)}</small></span>{badge}</a>')
    new = '<span class="side-new">NEW</span>'
    def count(c):
        return f'<span class="side-count">{cat_count(c)}</span>'
    return f"""
<div class="side-scrim" id="side-scrim" hidden></div>
<aside class="side-menu" id="side-menu" aria-label="Game categories" aria-hidden="true" style="visibility:hidden">
<div class="side-head"><b>Game categories</b><button type="button" class="side-close" id="side-close" aria-label="Close menu">✕</button></div>
<div class="side-sec">New shelves</div>
{link(BASE + '/categories/action/', '💥', 'Action', 'Browser action · PC games', new)}
{link(BASE + '/submit/', '🏎️', 'Racing', 'Maker games coming — submit free', new)}
{link(BASE + '/submit/', '🎯', 'Shooting', 'Maker games coming — submit free', new)}
<div class="side-sec">Daily games</div>
{link(BASE + '/categories/word/', '🔤', 'Word', 'Letters, clues and hidden words', count('Word'))}
{link(BASE + '/categories/logic/', '🧩', 'Logic', 'Grids, queens and deduction', count('Logic'))}
{link(BASE + '/categories/geography/', '🌍', 'Geography', 'Countries, flags and maps', count('Geography'))}
{link(BASE + '/categories/trivia-and-guessing/', '❓', 'Trivia', 'Questions and deep cuts', count('Trivia and guessing'))}
{link(BASE + '/categories/movies-and-music/', '🎬', 'Movies & music', 'Name the film or song', count('Movies and music'))}
{link(BASE + '/categories/rare-answers/', '💎', 'Rare answers', 'Obvious answers score least', count('Rare answers'))}
{link(BASE + '/categories/sports/', '🏆', 'Sports', 'Rosters, grids and scores', count('Sports'))}
{link(BASE + '/categories/arcade/', '🕹️', 'Arcade', 'Jump, run and react', count('Arcade'))}
{link(BASE + '/categories/fandom/', '⭐', 'Fandom', 'Characters fans love', count('Fandom'))}
<a class="side-boost" href="{BASE}/advertise/"><b>Sponsored / Boost</b><span>Your game at the top — from $5</span></a>
<a class="side-submit" href="{BASE}/submit/">Submit your game — FREE</a>
<p class="side-note">Listing free forever</p>
</aside>"""

def page(title, desc, path, body, jsonld=None, lang="en", og_image=None, keywords=None, robots=None, extra_head=""):
    url = BASE + path
    if not keywords:
        keywords = "daily games, free daily games, daily puzzle games, daily games today, Playpost Daily"
    ld = ""
    if jsonld:
        ld = '<script type="application/ld+json">' + json.dumps(jsonld).replace("</", "<\\/") + "</script>"
    if path in [lang_path(c) for c, _, _ in LANGS_META]:
        hreflang = "".join(
            f'<link rel="alternate" hreflang="{c}" href="{BASE}{lang_path(c)}">'
            for c, _, _ in LANGS_META)
        hreflang += f'<link rel="alternate" hreflang="x-default" href="{BASE}/">' 
    else:
        hreflang = (f'<link rel="alternate" hreflang="en" href="{url}">'
                    f'<link rel="alternate" hreflang="x-default" href="{url}">')
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline' https://www.googletagmanager.com; style-src 'self' 'unsafe-inline'; img-src 'self' data: https://*.google-analytics.com; font-src 'self' data:; connect-src 'self' https://abacus.jasoncameron.dev https://*.google-analytics.com https://analytics.google.com https://www.googletagmanager.com; media-src 'self'; worker-src 'self'; manifest-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self' mailto:; upgrade-insecure-requests">
<script>window.ppEsc=function(v){{return String(v==null?"":v).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;").replace(/'/g,"&#39;");}};
/* Abacus limit 30 req/10s per visitor: every count fetch goes through this
   paced queue (burst 12, then ~2.2/s, 6 parallel) so card votes cannot eat
   the budget before Trending plays. Lower prio runs first: 0 plays,
   1 trending votes, 2 card votes, 3 ratings. 429s requeue, never fake 0. */
(function(){{var q=[],tokens=12,last=Date.now(),active=0,timer=null,seq=0;
function pump(){{var now=Date.now();tokens=Math.min(12,tokens+(now-last)/450);last=now;
while(tokens>=1&&active<6&&q.length){{tokens--;active++;(function(job){{
fetch("https://abacus.jasoncameron.dev/info/playpost-dharmesh/"+job.key)
.then(function(r){{if(!r.ok)throw new Error(r.status);return r.json();}})
.then(function(d){{job.res((d&&d.value>0)?d.value:0);}})
.catch(function(){{if(job.tries<3){{job.tries++;setTimeout(function(){{q.push(job);q.sort(byPrio);pump();}},4000*job.tries);}}
else job.res(0);}})
.finally(function(){{active--;pump();}});}})(q.shift());}}
if(q.length&&!timer)timer=setTimeout(function(){{timer=null;pump();}},460);}}
function byPrio(a,b){{return (a.prio-b.prio)||(a.seq-b.seq);}}
window.ppAbacus=function(key,prio){{return new Promise(function(res){{
q.push({{key:key,prio:prio==null?2:prio,res:res,tries:0,seq:seq++}});q.sort(byPrio);pump();}});}};}})();</script>
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{'<meta name="keywords" content="' + esc(keywords) + '">' if keywords else ''}
<link rel="canonical" href="{url}">
{hreflang}
<meta name="robots" content="{robots or 'index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1'}">
<meta name="author" content="Playpost Daily">
<meta name="application-name" content="Playpost Daily">
<meta name="apple-mobile-web-app-title" content="Playpost Daily">
<meta name="theme-color" content="#070b14">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Playpost Daily">
<meta property="og:locale" content="{dict((c, loc) for c, _, loc in LANGS_META).get(lang, 'en_US')}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_image or BASE + '/og-image-daily.png'}">
<meta property="og:image:width" content="{640 if og_image else 1200}">
<meta property="og:image:height" content="{400 if og_image else 630}">
<meta property="og:image:alt" content="Playpost Daily — every daily game, one stop">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{og_image or BASE + '/og-image-daily.png'}">
<link rel="apple-touch-icon" href="{BASE}/apple-touch-icon.png">
<link rel="manifest" href="{BASE}/manifest.json">
<link rel="alternate" type="application/rss+xml" title="Playpost Daily — new daily games" href="{BASE}/feed.xml">
<link rel="icon" type="image/png" sizes="32x32" href="{BASE}/favicon-32.png">
<link rel="icon" type="image/png" sizes="192x192" href="{BASE}/icon-192.png">
{extra_head}
<link rel="stylesheet" href="{BASE}/style.css?v=20261227p">
<script>(function(){{var done=false;function load(){{if(done)return;done=true;var s=document.createElement("script");s.async=true;s.src="https://www.googletagmanager.com/gtag/js?id={GA}";document.head.appendChild(s);}}
["pointerdown","keydown","touchstart"].forEach(function(e){{addEventListener(e,load,{{once:true,passive:true}});}});
if("requestIdleCallback" in window)requestIdleCallback(load,{{timeout:4000}});else addEventListener("load",function(){{setTimeout(load,2500);}});}})();</script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}
gtag('consent','default',{{'ad_storage':'denied','ad_user_data':'denied','ad_personalization':'denied','analytics_storage':'granted'}});
gtag('consent','default',{{'ad_storage':'denied','ad_user_data':'denied','ad_personalization':'denied','analytics_storage':'denied','region':['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IE','IT','LV','LT','LU','MT','NL','PL','PT','RO','SK','SI','ES','SE','IS','LI','NO','GB','CH']}});
try{{var ppC=localStorage.getItem('pp_consent');if(ppC==='granted'||ppC==='denied')gtag('consent','update',{{'analytics_storage':ppC}});}}catch(e){{}}
gtag('js',new Date());gtag('config','{GA}');</script>
{ld}
</head>
<body>
<a class="skiplink" href="#main">Skip to games</a>
<header class="topbar"><div class="wrap topbar-in">
<button type="button" class="menu-btn" id="menu-btn" aria-label="Open game categories" aria-controls="side-menu" aria-expanded="false">☰</button>
<a class="logo" href="{BASE}/" aria-label="Playpost Daily — home"><img src="{BASE}/assets/logo-emblem-96.webp" alt="Playpost Daily logo" width="38" height="38"><span class="wm"><span class="wm-main">Playpost</span> <span class="wm-daily">Daily</span></span></a>
<nav class="main"><a href="{BASE}/#browse">Browse</a><a class="hide-m" href="{BASE}/advertise/">Advertise</a><a href="{BASE}/submit/">Submit</a><a class="cta hide-m" href="{BASE}/submit/">Submit your game</a>
<button type="button" class="search-icon" aria-label="Search daily games" onclick="ppSearch()">⌕</button><select class="langsel" aria-label="Language / Sprache / Idioma" onchange="if(this.value)location.href=this.value">{''.join(f'<option value="{BASE}{lang_path(c)}"{" selected" if c == lang else ""}>{name}</option>' for c, name, _ in LANGS_META)}</select></nav>
</div></header>
{side_menu_html()}
<div class="wrap"><div class="dateline"><span id="dateline">Today's edition</span><span id="edition"></span></div></div>
<main class="wrap" id="main">
{body}
</main>
<footer><div class="wrap cols">
<div><a class="logo" href="{BASE}/" aria-label="Playpost Daily — home"><img src="{BASE}/assets/logo-emblem-96.webp" alt="Playpost Daily logo" width="38" height="38" loading="lazy"><span class="wm"><span class="wm-main">Playpost</span> <span class="wm-daily">Daily</span></span></a>
<p style="margin-top:8px">Playpost Daily — every daily game. One stop.<br>Free to play in your browser.<br>Playpost Daily is not affiliated with the games it lists.</p>
<p class="langs" style="margin-top:10px">{' · '.join(f'<a href="{BASE}{lang_path(c)}">{name}</a>' for c, name, _ in LANGS_META)}</p>
<div class="footsocial"><a href="https://x.com/DharmeshTay87" rel="noopener noreferrer">𝕏 @DharmeshTay87</a><a href="https://www.threads.com/@sherplay.gamer.free" rel="noopener noreferrer">Threads @sherplay.gamer.free</a></div></div>
<div><b style="color:#fff">Discover</b><br><a href="{BASE}/games/">All games</a><br><a href="{BASE}/trending/">Trending games</a><br><a href="{BASE}/best-daily-games/">Best daily games</a><br><a href="{BASE}/daily-word-games/">Daily word games</a><br><a href="{BASE}/daily-puzzle-games/">Daily puzzle games</a><br><a href="{BASE}/games-like-wordle/">Games like Wordle</a><br><a href="{BASE}/games-like-krillion/">Games like Krillion</a><br><a href="{BASE}/games-like-connections/">Games like Connections</a><br><a href="{BASE}/games-like-worldle/">Games like Worldle</a><br><a href="{BASE}/linkedin-games-alternatives/">LinkedIn Games alternatives</a><br><a href="{BASE}/no-sign-up-daily-games/">No sign-up daily games</a><br><a href="{BASE}/collections/two-minute-games/">2-minute daily games</a><br><a href="{BASE}/phone-daily-games/">Phone games</a><br><a href="{BASE}/chromebook-daily-games/">Chromebook games</a><br><a href="{BASE}/ai-made-daily-games/">AI-made games</a><br><a href="{BASE}/faq/">Daily games FAQ</a><br><a href="{BASE}/today/">Daily games today</a><br><a href="{BASE}/tags/">Browse by tag</a><br><a href="{BASE}/diary/">Drop Diary</a><br><a href="{BASE}/drops/">Drops by date</a><br><a href="{BASE}/daily-puzzle-games-directory/">Daily puzzle games directory</a><br><a href="{BASE}/daily-word-games-hub/">Daily word games hub</a><br><a href="{BASE}/free-browser-daily-games/">Free browser daily games</a><br><a href="{BASE}/games-to-play-when-bored/">Games to play when bored</a><br><a href="{BASE}/daily-geography-games/">Daily geography games</a><br><a href="{BASE}/daily-trivia-games/">Daily trivia games</a><br><a href="{BASE}/daily-sports-games/">Daily sports games</a><a href="{BASE}/daily-crossword-games/">Daily crossword games</a><br><a href="{BASE}/challenge/">Daily Challenge</a><br><a href="{BASE}/chart/">Weekly 25 chart</a><br><a href="{BASE}/creators/">Game makers</a></div>
<div><b style="color:#fff">Collections</b><br><a href="{BASE}/collections/five-minute-games/">Five-minute games</a><br><a href="{BASE}/collections/christmas-daily-games/">Christmas &amp; winter picks</a><br><a href="{BASE}/collections/new-year-daily-games/">New Year daily games</a><br><a href="{BASE}/bundles/">Game bundles</a><br><a href="{BASE}/collection/">Make your collection</a><br><a href="{BASE}/spotlight/">Creator spotlight</a><br><a href="{BASE}/feed.xml">RSS — The Friday Post</a><br><a href="{BASE}/sitemap/">Sitemap — every page</a></div>
<div><b style="color:#fff">Makers</b><br><a href="{BASE}/submit/">Submit your game — free</a><br><a href="{BASE}/submit-your-daily-game/">Submit your daily game</a><br><a href="{BASE}/makers/">Maker promotion kit</a><br><a href="{BASE}/badge/">Listed on Playpost Daily badge</a><br><a href="{BASE}/widget/">Embed widget</a><br><a href="{BASE}/share-kit/">Share kit</a><br><a href="{BASE}/refer/">Referral link</a><br><a href="{BASE}/press-kit/">Press kit</a><br><a href="{BASE}/advertise/">Advertise / Boost</a><br><a href="{BASE}/about/">About Playpost Daily</a><br><a href="{BASE}/privacy/">Privacy policy</a><br><a href="{BASE}/terms/">Terms of use</a><br><a href="#" onclick="ppCookieSettings();return false">Cookie settings</a><br>Made by the Playpost Daily team — makers of <a href="https://dharmeshtal85-blip.github.io/milepost-game/" rel="noopener noreferrer">Milepost</a></div>
</div></footer>
<div class="cookiebar" id="cookiebar" role="dialog" aria-label="Cookie consent">
<p>Analytics cookies count visitors. <a href="{BASE}/privacy/" style="color:var(--lime)">Privacy</a></p>
<div class="row"><button type="button" class="accept" data-consent="granted">Accept</button>
<button type="button" data-consent="denied">Decline</button></div></div>
<script>
(function(){{var d=new Date();var days=["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"];
var months=["January","February","March","April","May","June","July","August","September","October","November","December"];
document.getElementById("dateline").textContent=days[d.getDay()]+", "+months[d.getMonth()]+" "+d.getDate()+", "+d.getFullYear();
var ed=Math.floor((d-new Date(2026,0,1))/864e5)+1;
document.getElementById("edition").textContent="Edition No. "+ed;}})();
window.ppHourKey=function(){{try{{var f=new Intl.DateTimeFormat("en-CA",{{timeZone:"America/Los_Angeles",year:"numeric",month:"2-digit",day:"2-digit",hour:"2-digit",hour12:false}});var o={{}};f.formatToParts(new Date()).forEach(function(x){{o[x.type]=x.value;}});return o.year+o.month+o.day+String(+o.hour%24).padStart(2,"0");}}catch(e){{var d=new Date();return d.toISOString().slice(0,10).replace(/-/g,"")+String(d.getUTCHours()).padStart(2,"0");}}}};
(function(){{var btn=document.getElementById("menu-btn"),menu=document.getElementById("side-menu"),scrim=document.getElementById("side-scrim"),close=document.getElementById("side-close");if(!btn||!menu||!scrim)return;
function set(open){{if(open)menu.style.visibility="visible";menu.classList.toggle("open",open);if(!open)setTimeout(function(){{if(!menu.classList.contains("open"))menu.style.visibility="hidden";}},260);scrim.classList.toggle("open",open);scrim.hidden=!open;menu.setAttribute("aria-hidden",open?"false":"true");btn.setAttribute("aria-expanded",open?"true":"false");document.body.classList.toggle("menu-open",open);if(open&&close)close.focus();}}
btn.addEventListener("click",function(){{set(true);}});if(close)close.addEventListener("click",function(){{set(false);btn.focus();}});
scrim.addEventListener("click",function(){{set(false);}});menu.addEventListener("click",function(e){{if(e.target.closest("a"))set(false);}});
document.addEventListener("keydown",function(e){{if(e.key==="Escape"&&menu.classList.contains("open")){{set(false);btn.focus();}}}});}})();
window.ppPop=function(el){{if(!el)return;el.classList.remove("pp-pop");void el.offsetWidth;el.classList.add("pp-pop");
setTimeout(function(){{el.classList.remove("pp-pop");}},420);}};
window.ppToast=function(msg,undoFn){{var old=document.querySelector(".pp-toast");if(old)old.remove();
var t=document.createElement("div");t.className="pp-toast";t.setAttribute("role","status");
var s=document.createElement("span");s.textContent=msg;t.appendChild(s);
var timer=setTimeout(function(){{t.classList.remove("show");setTimeout(function(){{t.remove();}},300);}},4200);
if(undoFn){{var b=document.createElement("button");b.type="button";b.textContent="Undo";
b.addEventListener("click",function(){{clearTimeout(timer);t.remove();undoFn();}});t.appendChild(b);}}
document.body.appendChild(t);requestAnimationFrame(function(){{t.classList.add("show");}});}};
var ppVoteCache={{}},ppVoteSeen={{}};
function ppMarkVoted(){{var voted=[];try{{voted=JSON.parse(localStorage.getItem("pp_upvoted")||"[]");}}catch(e){{}}
voted.forEach(function(slug){{document.querySelectorAll('[data-upvote="'+slug+'"]').forEach(function(b){{b.classList.add("voted");b.setAttribute("aria-pressed","true");}});}});}}
function ppFetchVotes(slug){{if(ppVoteCache[slug]!==undefined){{document.querySelectorAll('[data-upcount="'+slug+'"]').forEach(function(el){{el.textContent=ppVoteCache[slug];}});return;}}
if(ppVoteSeen[slug])return;ppVoteSeen[slug]=1;
ppAbacus(slug+"-up",2).then(function(n){{ppVoteCache[slug]=n;
document.querySelectorAll('[data-upcount="'+slug+'"]').forEach(function(el){{el.textContent=n;}});}});}}
window.loadUpvotes=function(slugs){{ppMarkVoted();(slugs||[]).forEach(ppFetchVotes);}};
/* Vote counts load only when a card nears the screen: real counts, no speed load. */
(function(){{function scan(){{ppMarkVoted();var btns=document.querySelectorAll("[data-upvote]:not([data-vseen])");
if(!("IntersectionObserver" in window)){{btns.forEach(function(b){{b.setAttribute("data-vseen","1");ppFetchVotes(b.getAttribute("data-upvote"));}});return;}}
var io=window.__ppVoteIO||(window.__ppVoteIO=new IntersectionObserver(function(es){{es.forEach(function(en){{if(en.isIntersecting){{io.unobserve(en.target);ppFetchVotes(en.target.getAttribute("data-upvote"));}}}});}},{{rootMargin:"300px"}}));
btns.forEach(function(b){{b.setAttribute("data-vseen","1");io.observe(b);}});}}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",scan);else scan();
var t=null;new MutationObserver(function(){{clearTimeout(t);t=setTimeout(scan,250);}}).observe(document.documentElement,{{childList:true,subtree:true}});}})();
document.addEventListener("click",function(e){{var up=e.target.closest("[data-upvote]");
if(up){{var slug=up.getAttribute("data-upvote");var voted=[];try{{voted=JSON.parse(localStorage.getItem("pp_upvoted")||"[]");}}catch(err){{}}
if(voted.indexOf(slug)===-1){{up.dataset.justVoted="1";voted.push(slug);try{{localStorage.setItem("pp_upvoted",JSON.stringify(voted));}}catch(err){{}}
fetch("https://abacus.jasoncameron.dev/hit/playpost-dharmesh/"+slug+"-up").then(function(r){{return r.json()}})
.then(function(d){{if(d&&d.value>0){{ppVoteCache[slug]=d.value;document.querySelectorAll('[data-upcount="'+slug+'"]').forEach(function(el){{el.textContent=d.value;}});}}}}).catch(function(){{}});}}
document.querySelectorAll('[data-upvote="'+slug+'"]').forEach(function(b){{b.classList.add("voted");b.setAttribute("aria-pressed","true");}});
ppPop(up);if(window.ppToast)ppToast(up.dataset.justVoted==="1"?"Vote counted ✓":"Already voted — one vote per browser");delete up.dataset.justVoted;return;}}
var a=e.target.closest("[data-play]");if(!a)return;
try{{if(!a.classList.contains("pp-opening")&&!a.querySelector("img")){{var orig=a.innerHTML;
a.classList.add("pp-opening");a.innerHTML='<span class="pp-spinner" aria-hidden="true"></span>Opening…';
setTimeout(function(){{a.classList.remove("pp-opening");a.innerHTML=orig;}},2600);}}}}catch(_e){{}}
try{{var recent=JSON.parse(localStorage.getItem("pp_recent")||"[]");
recent=[a.getAttribute("data-play")].concat(recent.filter(function(x){{return x!==a.getAttribute("data-play");}})).slice(0,8);
localStorage.setItem("pp_recent",JSON.stringify(recent));
var played=ppPlayed();var dk=ppDayKey();played[dk]=played[dk]||[];
if(played[dk].indexOf(a.getAttribute("data-play"))===-1)played[dk].push(a.getAttribute("data-play"));
localStorage.setItem("pp_played",JSON.stringify(played));}}catch(err){{}}
try{{localStorage.setItem("pp_last_out",JSON.stringify({{slug:a.getAttribute("data-play"),
name:a.getAttribute("data-play-name")||a.getAttribute("data-play"),ts:Date.now()}}));}}catch(err){{}}
try{{if(window.gtag)gtag("event","play_click",{{game_slug:a.getAttribute("data-play"),
game_name:a.getAttribute("data-play-name")||a.getAttribute("data-play"),
link_url:a.href,transport_type:"beacon"}});}}catch(_e){{}}
var u="https://abacus.jasoncameron.dev/hit/playpost-dharmesh/"+a.getAttribute("data-play");
var u2=u+"-d"+ppDayKey().replace(/-/g,"");
var u3=u+"-h"+ppHourKey();
[u,u2,u3].forEach(function(x){{try{{fetch(x,{{keepalive:true,mode:"no-cors"}});}}catch(_){{
try{{fetch(x,{{keepalive:true,mode:"no-cors"}});}}catch(__){{}}}}}});}});
window.ppSearch=function(){{var i=document.getElementById("pp-search");
if(i){{i.scrollIntoView({{behavior:"smooth",block:"center"}});setTimeout(function(){{i.focus();}},350);}}
else location.href="{BASE}/#search";}};
window.ppDayKey=function(){{try{{var f=new Intl.DateTimeFormat("en-CA",{{timeZone:"America/Los_Angeles",year:"numeric",month:"2-digit",day:"2-digit",hour:"2-digit",hour12:false}});
var o={{}};f.formatToParts(new Date()).forEach(function(x){{o[x.type]=x.value;}});
var d=new Date(Date.UTC(+o.year,+o.month-1,+o.day));if(+o.hour<6)d.setUTCDate(d.getUTCDate()-1);
return d.toISOString().slice(0,10);}}catch(e){{return new Date().toISOString().slice(0,10);}}}};
window.ppPlayed=function(){{try{{return JSON.parse(localStorage.getItem("pp_played")||"{{}}");}}catch(e){{return{{}};}}}};
window.ppStreak=function(){{var days={{}};try{{JSON.parse(localStorage.getItem("pp_visit_days")||"[]").forEach(function(d){{days[d]=1;}});}}catch(e){{}}
Object.keys(ppPlayed()).forEach(function(d){{if(ppPlayed()[d].length)days[d]=1;}});
var d=new Date(ppDayKey()+"T12:00:00Z");if(!days[d.toISOString().slice(0,10)])d.setUTCDate(d.getUTCDate()-1);
var n=0;while(days[d.toISOString().slice(0,10)]){{n++;d.setUTCDate(d.getUTCDate()-1);}}return n;}};
try{{var vd=JSON.parse(localStorage.getItem("pp_visit_days")||"[]");var tk=ppDayKey();
if(vd.indexOf(tk)===-1){{vd.push(tk);localStorage.setItem("pp_visit_days",JSON.stringify(vd.slice(-400)));}}}}catch(e){{}}
window.ppShareSet=function(slugs,name){{var url="{BASE}/collection/?list="+slugs.join(",");
if(name)url+="&name="+encodeURIComponent(name);
url+="&utm_source=playpost_share&utm_medium=social&utm_campaign=daily_game_share";
var text="My daily games set on Playpost — "+slugs.length+" free puzzles a day:";
return {{url:url,wa:"https://wa.me/?text="+encodeURIComponent(text+" "+url),
x:"https://twitter.com/intent/tweet?text="+encodeURIComponent(text)+"&url="+encodeURIComponent(url)}};}};
window.ppBestStreak=function(){{var days={{}};try{{JSON.parse(localStorage.getItem("pp_visit_days")||"[]").forEach(function(d){{days[d]=1;}});}}catch(e){{}}
Object.keys(ppPlayed()).forEach(function(d){{if(ppPlayed()[d].length)days[d]=1;}});
var keys=Object.keys(days).sort();var best=0,run=0,prev=null;
keys.forEach(function(k){{var t=Date.parse(k+"T12:00:00Z");run=(prev!==null&&t-prev===864e5)?run+1:1;prev=t;if(run>best)best=run;}});
return best;}};
window.ppBadges=function(){{var best=Math.max(ppStreak(),ppBestStreak());var total=0;
Object.keys(ppPlayed()).forEach(function(d){{total+=ppPlayed()[d].length;}});
var defs=[["🌱","First play","Play 1 game",total>=1],["🔥","3-day streak","Come back 3 days in a row",best>=3],
["🏅","7-day streak","A full week of daily games",best>=7],["⭐","14-day streak","Two weeks, no misses",best>=14],
["🏆","30-day streak","A month of morning puzzles",best>=30],["👑","100-day streak","Daily games royalty",best>=100]];
return defs.map(function(d){{return {{icon:d[0],label:d[1],hint:d[2],earned:d[3]}};}});}};
window.ppShareText=function(text,url){{url+=(url.indexOf("?")===-1?"?":"&")+"utm_source=playpost_share&utm_medium=social&utm_campaign=daily_game_share";
return {{url:url,wa:"https://wa.me/?text="+encodeURIComponent(text+" "+url),
x:"https://twitter.com/intent/tweet?text="+encodeURIComponent(text)+"&url="+encodeURIComponent(url)}};}};
window.ppReminder=function(){{var f=new Intl.DateTimeFormat("en-CA",{{timeZone:"America/Los_Angeles",year:"numeric",month:"2-digit",day:"2-digit",hour:"2-digit",hour12:false}});
var o={{}};f.formatToParts(new Date()).forEach(function(x){{o[x.type]=x.value;}});
var d=new Date(Date.UTC(+o.year,+o.month-1,+o.day));if(+o.hour>=6)d.setUTCDate(d.getUTCDate()+1);
var ds=d.toISOString().slice(0,10).replace(/-/g,"");
var ics=["BEGIN:VCALENDAR","VERSION:2.0","PRODID:-//Playpost//Daily Drop//EN","BEGIN:VTIMEZONE","TZID:America/Los_Angeles",
"BEGIN:DAYLIGHT","TZOFFSETFROM:-0800","TZOFFSETTO:-0700","TZNAME:PDT","DTSTART:19700308T020000","RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=2SU","END:DAYLIGHT",
"BEGIN:STANDARD","TZOFFSETFROM:-0700","TZOFFSETTO:-0800","TZNAME:PST","DTSTART:19701101T020000","RRULE:FREQ=YEARLY;BYMONTH=11;BYDAY=1SU","END:STANDARD","END:VTIMEZONE",
"BEGIN:VEVENT","UID:playpost-daily-drop@playpost","DTSTAMP:"+ds+"T140000Z","DTSTART;TZID=America/Los_Angeles:"+ds+"T060000",
"DTEND;TZID=America/Los_Angeles:"+ds+"T061500","RRULE:FREQ=DAILY","SUMMARY:Playpost — morning drop is in",
"DESCRIPTION:Fresh daily puzzles on Playpost: {BASE}/today/","URL:{BASE}/today/","END:VEVENT","BEGIN:VEVENT","UID:playpost-evening-drop@playpost","DTSTAMP:"+ds+"T140000Z","DTSTART;TZID=America/Los_Angeles:"+ds+"T180000","DTEND;TZID=America/Los_Angeles:"+ds+"T181500","RRULE:FREQ=DAILY","SUMMARY:Playpost — evening drop is in","DESCRIPTION:Fresh daily games on Playpost: {BASE}/today/","URL:{BASE}/today/","END:VEVENT","END:VCALENDAR"].join(String.fromCharCode(13,10));
var a=document.createElement("a");a.href=URL.createObjectURL(new Blob([ics],{{type:"text/calendar"}}));
a.download="playpost-daily-drop.ics";document.body.appendChild(a);a.click();a.remove();}};
window.ppFavs=function(){{try{{return JSON.parse(localStorage.getItem("pp_favs")||"[]");}}catch(e){{return[];}}}};
window.ppMarkFavs=function(){{var f=ppFavs();
document.querySelectorAll("[data-fav]").forEach(function(b){{
b.classList.toggle("faved",f.indexOf(b.getAttribute("data-fav"))>-1);
var on=f.indexOf(b.getAttribute("data-fav"))>-1;
b.textContent=b.classList.contains("savebtn")?(on?"♥ Saved":"♡ Save"):(on?"♥":"♡");}});}};
document.addEventListener("click",function(e){{var b=e.target.closest("[data-fav]");if(!b)return;
e.preventDefault();e.stopPropagation();var slug=b.getAttribute("data-fav");var f=ppFavs();
var removing=f.indexOf(slug)>-1;
f=removing?f.filter(function(x){{return x!==slug;}}):[slug].concat(f);
try{{localStorage.setItem("pp_favs",JSON.stringify(f));}}catch(err){{}}
ppMarkFavs();ppPop(b);
var card=b.closest("#favourites-grid .card");
if(removing&&card){{card.classList.add("pp-removing");
setTimeout(function(){{document.dispatchEvent(new CustomEvent("pp-favs"));}},290);
ppToast("Removed from favourites",function(){{var f2=ppFavs();
if(f2.indexOf(slug)===-1){{f2=[slug].concat(f2);
try{{localStorage.setItem("pp_favs",JSON.stringify(f2));}}catch(err){{}}}}
ppMarkFavs();document.dispatchEvent(new CustomEvent("pp-favs"));}});}}
else document.dispatchEvent(new CustomEvent("pp-favs"));}});
document.addEventListener("DOMContentLoaded",ppMarkFavs);
window.ppRatings=function(){{try{{return JSON.parse(localStorage.getItem("pp_ratings")||"{{}}");}}catch(e){{return{{}};}}}};
window.ppPaintStars=function(slug,n){{document.querySelectorAll('[data-star-slug="'+slug+'"]').forEach(function(b){{
var v=+b.getAttribute("data-star");b.classList.toggle("on",v<=n);b.textContent=v<=n?"★":"☆";}});}};
window.ppLoadRating=function(slug){{var note=document.getElementById("rate-note-"+slug);if(!note)return;
var mine=ppRatings()[slug]||0;if(mine){{ppPaintStars(slug,mine);
document.querySelectorAll('[data-star-slug="'+slug+'"]').forEach(function(b){{b.disabled=true;}});}}
var counts=[0,0,0,0,0],done=0;
[1,2,3,4,5].forEach(function(v){{ppAbacus(slug+"-r"+v,3)
.then(function(n){{counts[v-1]=n;}})
.finally(function(){{if(++done<5)return;
var total=counts.reduce(function(a,b){{return a+b;}},0);
var sum=counts.reduce(function(a,c,i){{return a+c*(i+1);}},0);
if(total>0){{var avg=(sum/total).toFixed(1);
if(!mine)ppPaintStars(slug,Math.round(sum/total));
note.textContent="★ "+avg+" average from "+total+" rating"+(total>1?"s":"")+" by Playpost readers"+(mine?" — you gave "+mine+"★. Thanks!":". Tap a star to rate it.");}}
else note.textContent=mine?"You gave "+mine+"★ — thanks for rating!":"No ratings yet — be the first to rate it.";}});}});}};
document.addEventListener("click",function(e){{var b=e.target.closest("[data-star-slug]");if(!b||b.disabled)return;
var slug=b.getAttribute("data-star-slug"),v=+b.getAttribute("data-star");var r=ppRatings();
if(r[slug])return;r[slug]=v;try{{localStorage.setItem("pp_ratings",JSON.stringify(r));}}catch(err){{}}
ppPaintStars(slug,v);
document.querySelectorAll('[data-star-slug="'+slug+'"]').forEach(function(x,i){{
if(+x.getAttribute("data-star")<=v)setTimeout(function(){{ppPop(x);}},i*55);x.disabled=true;}});
var note=document.getElementById("rate-note-"+slug);if(note)note.textContent="You gave "+v+"★ — thanks for rating!";
fetch("https://abacus.jasoncameron.dev/hit/playpost-dharmesh/"+slug+"-r"+v).catch(function(){{}});}});
window.ppDropCard=function(){{var drop=window.PP_DROP||[];if(!drop.length)return;
var c=document.createElement("canvas");c.width=1080;c.height=1080;var x=c.getContext("2d");
x.fillStyle="#070b14";x.fillRect(0,0,1080,1080);
var grad=x.createLinearGradient(0,0,1080,420);grad.addColorStop(0,"#14264a");grad.addColorStop(1,"#070b14");
x.fillStyle=grad;x.fillRect(0,0,1080,420);
function rr(a,b,w,h,r){{x.beginPath();x.moveTo(a+r,b);x.arcTo(a+w,b,a+w,b+h,r);x.arcTo(a+w,b+h,a,b+h,r);
x.arcTo(a,b+h,a,b,r);x.arcTo(a,b,a+w,b,r);x.closePath();}}
function finish(){{x.fillStyle="#a3e635";x.font="800 44px Arial";x.fillText("PLAYPOST",64,110);
x.fillStyle="#ffffff";x.font="800 62px Arial";x.fillText("Today's 5 daily games",64,190);
x.fillStyle="#9fb0c7";x.font="400 34px Arial";
x.fillText(new Date().toLocaleDateString("en-US",{{weekday:"long",month:"long",day:"numeric",year:"numeric"}}),64,248);
x.fillStyle="#a3e635";x.font="700 32px Arial";
x.fillText("Free · one puzzle a day · no sign-up",64,1018);
x.fillStyle="#ffffff";x.font="700 30px Arial";x.fillText("dharmeshtal85-blip.github.io/playpost",64,1062-18);
c.toBlob(function(blob){{if(!blob)return;var file=new File([blob],"playpost-todays-5.png",{{type:"image/png"}});
if(navigator.canShare&&navigator.canShare({{files:[file]}})){{
navigator.share({{files:[file],title:"Today's 5 daily games on Playpost",
text:"Today's 5 free daily games on Playpost: "+drop.map(function(g){{return g.name;}}).join(", ")}}).catch(function(){{}});
}}else{{var a=document.createElement("a");a.href=URL.createObjectURL(blob);
a.download="playpost-todays-5.png";document.body.appendChild(a);a.click();a.remove();}}}},"image/png");}}
var loaded=0,total=drop.length+1;
function one(){{if(++loaded>=total)finish();}}
var logo=new Image();logo.onload=function(){{x.save();rr(880,44,140,140,28);x.clip();
x.drawImage(logo,880,44,140,140);x.restore();one();}};logo.onerror=one;
logo.src="{BASE}/assets/logo-emblem.webp";
drop.forEach(function(g,i){{var y=300+i*140;
x.fillStyle="#101a2e";rr(64,y,952,120,24);x.fill();
x.strokeStyle="#1f2d4a";x.lineWidth=2;rr(64,y,952,120,24);x.stroke();
x.fillStyle="#a3e635";x.font="800 40px Arial";x.fillText(String(i+1),92,y+74);
x.fillStyle="#ffffff";x.font="800 44px Arial";x.fillText(g.name,150,y+62);
x.fillStyle="#9fb0c7";x.font="400 30px Arial";
x.fillText(g.category+" · ~"+g.minutes+" min",150,y+102);
var img=new Image();img.onload=function(){{x.save();rr(824,y+12,176,96,16);x.clip();
x.drawImage(img,824,y+12,176,96);x.restore();one();}};img.onerror=one;
img.src="{BASE}/assets/thumbs/"+g.slug+".webp";}});}};
/* Maker referral: ?ref=<game-slug> counted once per browser per day, and
   only after a human signal (page visible for a few seconds, or a first
   tap/keypress), so link scanners that just fetch the page do not count.
   Abacus total only, no identity; remembered locally so a later submission
   can credit the maker who invited them. */
try{{var ppRef=new URLSearchParams(location.search).get("ref");
if(ppRef&&/^[a-z0-9][a-z0-9-]{{1,59}}$/.test(ppRef)){{
try{{localStorage.setItem("pp_ref",ppRef);}}catch(e){{}}
var ppRefDay=new Date(),ppRefKey="pp_ref_counted_"+ppRef;
ppRefDay=ppRefDay.getFullYear()+"-"+String(ppRefDay.getMonth()+1).padStart(2,"0")+"-"+String(ppRefDay.getDate()).padStart(2,"0");
var ppRefDone=false;
try{{ppRefDone=localStorage.getItem(ppRefKey)===ppRefDay;}}catch(e){{}}
if(!ppRefDone){{
var ppRefCount=function(){{if(ppRefDone||document.visibilityState!=="visible")return;ppRefDone=true;
try{{localStorage.setItem(ppRefKey,ppRefDay);}}catch(e){{}}
fetch("https://abacus.jasoncameron.dev/hit/playpost-dharmesh/ref-"+ppRef).catch(function(){{}});
if(window.gtag)gtag("event","maker_referral",{{ref:ppRef}});}};
var ppRefArm=function(){{if(document.visibilityState==="visible")setTimeout(ppRefCount,4000);
else document.addEventListener("visibilitychange",function ppRefVis(){{if(document.visibilityState==="visible"){{document.removeEventListener("visibilitychange",ppRefVis);setTimeout(ppRefCount,4000);}}}});}};
ppRefArm();
["pointerdown","keydown","touchstart"].forEach(function(ev){{document.addEventListener(ev,ppRefCount,{{once:true,passive:true}});}});
}}}}}}catch(e){{}}
window.ppCookieSettings=function(){{try{{localStorage.removeItem("pp_consent");}}catch(e){{}}var b=document.getElementById("cookiebar");if(b)b.classList.add("show");}};
(function(){{var choice=null;try{{choice=localStorage.getItem("pp_consent");}}catch(e){{}}
var bar=document.getElementById("cookiebar");if(!bar)return;
if(!choice)bar.classList.add("show");
bar.addEventListener("click",function(e){{var v=e.target.getAttribute("data-consent");if(!v)return;
try{{localStorage.setItem("pp_consent",v);}}catch(err){{}}
if(window.gtag)gtag("consent","update",{{"analytics_storage":v}});
bar.classList.remove("show");}});}})();
window.ppInstallPrompt=null;
window.addEventListener("beforeinstallprompt",function(e){{e.preventDefault();window.ppInstallPrompt=e;
var b=document.getElementById("install-btn");if(b)b.hidden=false;}});
window.ppInstall=function(){{if(!window.ppInstallPrompt)return;window.ppInstallPrompt.prompt();
window.ppInstallPrompt.userChoice.finally(function(){{window.ppInstallPrompt=null;
var b=document.getElementById("install-btn");if(b)b.hidden=true;}});}};
if("serviceWorker" in navigator&&location.protocol==="https:"){{
window.addEventListener("load",function(){{navigator.serviceWorker.register("{BASE}/sw.js").catch(function(){{}});}});}}
function copyShare(btn){{var t=btn.getAttribute("data-copy");var orig=btn.textContent;
function done(){{btn.textContent="Copied ✓";btn.classList.add("pp-copied");ppPop(btn);
setTimeout(function(){{btn.textContent=orig;btn.classList.remove("pp-copied");}},2200);}}
if(navigator.clipboard){{navigator.clipboard.writeText(t).then(done).catch(function(){{}});}}}}
</script>
</body>
</html>"""

def stamp(g):
    color = CAT_COLORS[g["category"]]
    return f'<div class="stamp" style="background:{color}" aria-hidden="true">{esc(g["name"][0])}</div>'

def thumb_url(g):
    return f'{BASE}/assets/thumbs/{g["slug"]}.webp'

def thumb_img(g, cls="thumb", eager=False, sizes="(max-width:640px) 46vw, 320px"):
    # srcset: phones/small cards get the 320w copy of the game's own original
    # thumbnail (assets/thumbs-320/, auto-made below), big/retina the 640w.
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img class="{cls}" src="{thumb_url(g)}" '
            f'srcset="{BASE}/assets/thumbs-320/{g["slug"]}.webp 320w, {thumb_url(g)} 640w" '
            f'sizes="{sizes}" width="640" height="400" {load} decoding="async" '
            f'alt="{esc(g["name"])} — {esc(g["category"].lower())} {"daily game" if g.get("daily", True) else "browser game"} thumbnail">')

# Make any missing 320w thumbnail copies (new drops) from the originals.
try:
    from PIL import Image as _Img
    import os as _os
    for _w in (320, 192):
        _os.makedirs(f"assets/thumbs-{_w}", exist_ok=True)
        for _g in GAMES:
            _dst = f'assets/thumbs-{_w}/{_g["slug"]}.webp'
            if not _os.path.exists(_dst):
                with _Img.open(f'assets/thumbs/{_g["slug"]}.webp') as _t:
                    _t.convert("RGB").resize((_w, _w * 5 // 8), _Img.LANCZOS).save(_dst, quality=78, method=4)
except Exception as _e:
    print("thumb-320 generation skipped:", _e)

def input_tag(g):
    return {"phone": "Phone-friendly", "keyboard": "Keyboard",
            "both": "Phone + keyboard"}.get(g.get("input", "both"), "Phone + keyboard")

def sharebar(text, url):
    import urllib.parse as _u
    url += ("&" if "?" in url else "?") + "utm_source=playpost_share&utm_medium=social&utm_campaign=daily_game_share"
    t = _u.quote(text); u = _u.quote(url)
    return (f'<div class="sharebar"><a href="https://wa.me/?text={t}%20{u}" rel="noopener noreferrer">Share on WhatsApp</a>'
            f'<a href="https://twitter.com/intent/tweet?text={t}&url={u}" rel="noopener noreferrer">Share on X</a>'
            f'<button type="button" data-copy="{esc(text)} {esc(url)}" onclick="copyShare(this)">Copy link</button></div>')

def card(g, t=None):
    ours = ('<span class="ours-label">' + esc(t["sponsored_ours"]) + '</span>' if t
            else '<span class="ours-label">Our game</span>') if g.get("ours") else ""
    phone = t["input"].get(g.get("input", "both"), input_tag(g)) if t else input_tag(g)
    play_label = t["play"] if t else "Play ↗"
    cat_label = t["cats"].get(g["category"], g["category"]) if t else g["category"]
    min_label = t["min"] if t else "min"
    return (f'<div class="card" data-slug="{g["slug"]}" data-name="{esc(g["name"].lower())}" '
            f'data-category="{esc(g["category"])}" data-minutes="{g["minutes"]}" '
            f'data-input="{g.get("input", "both")}" data-added="{g.get("added", "")}" '
            f'data-search="{esc((g["name"] + " " + g["category"] + " " + g["description"] + " " + " ".join(g.get("tags", []))).lower())}"><button type="button" class="votepill" data-upvote="{g["slug"]}" '
            f'aria-label="Vote for {esc(g["name"])}">❤️ <span data-upcount="{g["slug"]}">·</span></button>'
            f'<div class="thumbbox"><a class="thumbwrap" href="{BASE}/games/{g["slug"]}/">{thumb_img(g)}</a>'
            f'<a class="playpill" href="{esc(g["url"])}" target="_blank" rel="noopener noreferrer" data-play="{g["slug"]}" data-play-name="{esc(g["name"])}" aria-label="Play {esc(g["name"])}">{esc(play_label)}</a></div>'
            f'<a class="cardbody-link" href="{BASE}/games/{g["slug"]}/"><div class="cardbody">'
            f'<h3>{esc(g["name"])}{ours}</h3></div></a><button type="button" class="savebtn" data-fav="{g["slug"]}" aria-label="Save {esc(g["name"])} to favourites">♡ Save</button></div>')

def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        f.write(content)

# ---- homepage ----
ours = next(g for g in GAMES if g.get("ours"))
picks = [g for g in GAMES if g.get("pick") and not g.get("ours")]
newest = sorted(DAILY_GAMES, key=lambda g: g.get("added",""), reverse=True)[:8]
faq = [
    ("What is Playpost Daily?", f"Playpost Daily is a free directory of {DAILY_COUNT} daily games — word, geography, logic, trivia and more — plus a growing Action shelf, in one place. Every daily game gives everyone the same puzzle once a day, plays free in the browser with no download and no sign-up on Playpost, and new games drop twice a day at 6 AM and 6 PM Pacific."),
    ("How many daily games are on Playpost Daily?", f"Playpost Daily lists {DAILY_COUNT} free daily games across word, trivia and guessing, logic, movies and music, fandom, geography, sports, rare-answer and arcade categories, plus browser Action games on their own shelf, with 20 new games added in each twice-daily drop."),
    ("Is Playpost Daily free?", "Yes. Browsing Playpost Daily and playing every listed daily game is free, with no download and no Playpost account. Listing a game is also always free for makers; only optional Boost promotion is paid."),
    ("What is a daily game?", "A daily game gives everyone the same puzzle once a day, then resets at midnight. Wordle is the famous example. Because everyone plays the same puzzle, scores are easy to compare and share — and because there is only one a day, it takes minutes, not hours."),
    ("Are all the games on Playpost free?", "Yes. Every game listed here can be played free in your browser with no download. A few offer optional paid extras on their own sites, and each listing says so."),
    ("Do I need an account?", "Not for Playpost — there is nothing to sign up for here. A handful of listed games (the LinkedIn and some New York Times ones) ask for their own free account on their site."),
    ("How do I get my daily game listed?", "Listing is always free. Head to the submit page and send us your game's link, a one-line description and its category. If it is a real daily game that plays free in the browser, it goes in."),
    ("When do the puzzles reset?", "Each game keeps its own schedule — most reset at midnight in their home timezone, so a fresh puzzle is usually waiting every morning wherever you are."),
    ("What time do daily games reset?", "Most daily games reset at midnight in the game's home timezone. New York Times games reset at midnight US Eastern, LinkedIn games follow your local midnight, and many indie games use midnight UTC or US Eastern. Playpost itself adds new listings twice a day, at 6 AM and 6 PM Pacific — those are the drop times, separate from each game's own puzzle reset."),
    ("Are daily games free?", "Yes — the daily puzzle is free in every game listed on Playpost, with no download. A few games sell optional extras such as archives or hints on their own sites, and each Playpost listing says what is free."),
    ("What are the best daily word games?", "Start with Wordle for the classic five-letter guess, Connections for grouping words, Strands for a themed letter hunt, and Squaredle for finding every word in a grid. Our games-like-Wordle list compares eight of the best daily word games, all free."),
    ("What free games are like Wordle?", "Connections, Strands, Squaredle, Waffle, Octordle, Semantle, Contexto and Squardle are all free daily word games in the Wordle spirit. Each gives one new puzzle a day in your browser — see the full games-like-Wordle list on Playpost."),
    ("What daily games can I play on my phone?", "Tap-friendly games like Queens, Connections, Globle and Milepost play beautifully on a phone browser with no app to install. Our phone daily games collection lists the best thumb-friendly picks."),
    ("What daily games work on a Chromebook?", "Keyboard-friendly browser games such as Wordle, Queens, Nerdle, Globle and Squaredle run well on Chromebooks with nothing to install. See our Chromebook daily games collection for school-safe picks."),
    ("How does Today's Drop work?", "Twice a day, at 6 AM and 6 PM Pacific, Playpost drops new listings, and every morning a fresh set of five picks on the homepage — the same five for every visitor that day — and adds newly listed games to the catalogue. The countdown on the homepage shows exactly when the next drop lands."),
    ("How long does a daily game take?", "Most daily games take two to five minutes. That is the charm of the format: one puzzle with your coffee, compare scores with friends, and you are done until tomorrow."),
]
def mcard(g, rank=None, big=False, sponsored=False, t=None):
    badge = ('<span class="sponlabel">' + esc(t["sponsored_ours"].split(" — ")[0] if t else "Sponsored") + '</span>' if sponsored
             else f'<span class="rankbadge">{rank}</span>')
    return (f'<div class="mcard{" big" if big else ""}">'
            f'<button type="button" class="votepill" data-upvote="{g["slug"]}" '
            f'aria-label="Vote for {esc(g["name"])}" style="left:auto;right:8px">❤️ <span data-upcount="{g["slug"]}">·</span></button>'
            f'<div class="thumbbox"><a class="mthumb" href="{BASE}/games/{g["slug"]}/">{badge}{thumb_img(g, eager=big)}</a>'
            f'<a class="playpill" href="{esc(g["url"])}" target="_blank" rel="noopener noreferrer" data-play="{g["slug"]}" data-play-name="{esc(g["name"])}" aria-label="Play {esc(g["name"])}">{esc(t["play"] if t else "Play ↗")}</a></div>'
            f'<a class="mname" href="{BASE}/games/{g["slug"]}/">{esc(g["name"])}</a>'
            f'<div class="mmeta"><span data-plays="{g["slug"]}"></span>'
            f'<span>{esc(t["input"].get(g.get("input", "both"), input_tag(g)) if t else input_tag(g))}</span>'
            f'<button type="button" class="savebtn" data-fav="{g["slug"]}" aria-label="Save {esc(g["name"])} to favourites">♡ Save</button></div></div>')
def trend_row(g, rank, sponsored=False):
    maker = f' · by {esc(g["maker"])}' if g.get("maker") else ""
    platform = f' · {esc(g["platform"])}' if g.get("platform") else f' · {esc(input_tag(g))}'
    spon = '<span class="spon-mini">Sponsored</span>' if sponsored else ""
    return (f'<div class="trend-row" data-slug="{g["slug"]}"><span class="rank-num">{rank}</span>'
            f'<span class="t-thumbwrap"><a href="{BASE}/games/{g["slug"]}/">'
            f'<img class="t-thumb" src="{BASE}/assets/thumbs-192/{g["slug"]}.webp" width="192" height="120" loading="lazy" alt="{esc(g["name"])} thumbnail"></a>'
            f'<a class="playpill" href="{esc(g["url"])}" target="_blank" rel="noopener noreferrer" data-play="{g["slug"]}" data-play-name="{esc(g["name"])}" aria-label="Play {esc(g["name"])}">Play ↗</a></span>'
            f'<a class="main-link" href="{BASE}/games/{g["slug"]}/"><span class="t-main"><span class="t-name">{esc(g["name"])}{spon}</span>'
            f'<span class="t-desc">{esc(g["description"])}</span>'
            f'<span class="t-meta">{esc(g["category"])}{maker}{platform}</span></span></a>'
            f'<span class="plays"><b data-trend-plays="{g["slug"]}">0 plays yet</b><span>in 48 hours</span></span>'
            f'<button type="button" class="upvote" data-upvote="{g["slug"]}" aria-label="Vote">❤️ Vote <span data-upcount="{g["slug"]}">·</span></button></div>')
_trend_seed = picks[:]
trend_fallback = "".join(trend_row(g, i + 1, sponsored=bool(g.get("ours"))) for i, g in enumerate(_trend_seed[:5]))

# Speed/CLS (2026-12-21): pre-render Today's-drop strip + New-this-week in
# HTML so JS filling them later never pushes the page down (was CLS 0.385).
# Drop picks replicate the JS seeded shuffle (float LCG, same as browser).
from zoneinfo import ZoneInfo as _ZI
from datetime import datetime as _dt, timedelta as _td
_pac = _dt.now(_ZI("America/Los_Angeles"))
_drop_day = _pac.date() - _td(days=1) if _pac.hour < 6 else _pac.date()
_seed = float(_drop_day.year * 10000 + _drop_day.month * 100 + _drop_day.day)
def _rnd():
    global _seed
    _seed = (_seed * 1103515245 + 12345) % 2147483648
    return _seed / 2147483648
_pool = [g for g in GAMES if g.get("daily", True) is not False]
for _i in range(len(_pool) - 1, 0, -1):
    _j = int(_rnd() * (_i + 1))
    _pool[_i], _pool[_j] = _pool[_j], _pool[_i]
_drop5 = _pool[:5]
drop_chips_html = "".join(
    f'<a class="dropchip" href="{BASE}/games/{g["slug"]}/">○ {esc(g["name"])}</a>' for g in _drop5)
drop_sub_html = f'Next up: {esc(_drop5[0]["name"])} · ~{_drop5[0]["minutes"]} min'
drop_next_html = (f'<a class="dropnext" id="drop-next" href="{BASE}/games/{_drop5[0]["slug"]}/">'
                  f'▶ {esc(_drop5[0]["name"])}</a>')
def _lean_card(g, sizes="(max-width:640px) 46vw, 320px"):
    return (f'<div class="card"><button type="button" class="votepill" data-upvote="{g["slug"]}" '
            f'aria-label="Vote for {esc(g["name"])}">❤️ <span data-upcount="{g["slug"]}">·</span></button>'
            f'<div class="thumbbox"><a class="thumbwrap" href="{BASE}/games/{g["slug"]}/">'
            f'<img class="thumb" src="{BASE}/assets/thumbs-320/{g["slug"]}.webp" '
            f'srcset="{BASE}/assets/thumbs-320/{g["slug"]}.webp 320w, {BASE}/assets/thumbs/{g["slug"]}.webp 640w" '
            f'sizes="{sizes}" width="640" height="400" loading="lazy" '
            f'alt="{esc(g["name"])} — {esc(g["category"].lower())} daily game thumbnail">'
            f'</a><a class="playpill" href="{esc(g["url"])}" target="_blank" rel="noopener noreferrer" data-play="{g["slug"]}" data-play-name="{esc(g["name"])}" aria-label="Play {esc(g["name"])}">Play ↗</a></div>'
            f'<a class="cardbody-link" href="{BASE}/games/{g["slug"]}/"><div class="cardbody">'
            f'<h3>{esc(g["name"])}</h3></div></a>'
            f'<button type="button" class="savebtn" data-fav="{g["slug"]}" aria-label="Save {esc(g["name"])} to favourites">♡ Save</button></div>')
_today_key = _drop_day.isoformat()
_cut_key = (_drop_day - _td(days=6)).isoformat()
_fresh = [g for g in DAILY_GAMES if g.get("added") and _cut_key <= g["added"] <= _today_key][::-1]
new_week_hidden = "" if _fresh else " hidden"
new_week_note = f"{len(_fresh)} new games this week." if _fresh else ""
new_week_cards = "".join(_lean_card(g, "(max-width:640px) 39vw, 230px") for g in _fresh[:6])

# Launch Week (2026-12-24): weekly ❤️ vote race for newly listed maker
# games. Eligibility is automatic from games.json — no config to maintain:
# daily games with a named maker (maker-submitted/claimed listings), added
# in the last 7 days (Pacific drop day), our own game excluded, newest
# first, capped at 20 entrants. If fewer than 5 qualify, the window widens
# to 14 days so the race never looks empty; the twice-daily drop rebuild
# rolls the cohort forward on its own as `added` dates age.
def _launch_cohort(days):
    cut = (_drop_day - _td(days=days - 1)).isoformat()
    # No upper bound: a game dated ahead of the Pacific drop day is already
    # listed in the catalogue, so it belongs in the race immediately.
    pool = [g for g in DAILY_GAMES if g.get("maker") and not g.get("ours")
            and g.get("added", "") >= cut]
    return sorted(pool, key=lambda g: g["added"], reverse=True)[:20]
LAUNCH_GAMES = _launch_cohort(7)
LAUNCH_WINDOW = 7
if len(LAUNCH_GAMES) < 5:
    LAUNCH_GAMES = _launch_cohort(14)
    LAUNCH_WINDOW = 14
launch_strip = (
    f'<a href="{BASE}/launch-week/" aria-label="Launch Week vote race" '
    'style="display:flex;gap:10px;align-items:center;justify-content:space-between;'
    'margin-top:12px;padding:10px 14px;border:1px solid var(--line);border-radius:14px;'
    'background:var(--surface);text-decoration:none">'
    '<span style="min-width:0;color:var(--muted);font-size:14px">'
    '<b style="color:#fff">🚀 Launch Week</b> · '
    f'{len(LAUNCH_GAMES)} newly listed maker games, ranked by ❤️ votes — '
    'play one, heart your favourite</span>'
    '<span style="flex:0 0 auto;color:var(--lime);font-weight:750;font-size:14px">Vote →</span></a>'
) if LAUNCH_GAMES else ""

# Christmas strip (Dharmesh, 2026-12-23): Advent of Puzzles ends Christmas Day,
# so surface it near the top only through 25 Dec; the 26 Dec drop rebuild
# removes it automatically. Lower Christmas banner stays untouched.
christmas_strip = (
    '<section aria-label="Christmas pick: Advent of Puzzles" '
    'style="display:flex;gap:14px;align-items:center;margin-top:14px;padding:12px;'
    'border:1px solid var(--line);border-radius:16px;'
    'background:linear-gradient(120deg,#3a1230,#123524)">'
    '<span style="position:relative;flex:0 0 38%;max-width:300px;min-width:0">'
    f'<a href="{BASE}/games/advent-of-puzzles/" aria-label="Advent of Puzzles details">'
    f'<img src="{BASE}/assets/thumbs-320/advent-of-puzzles.webp" width="320" height="200" '
    'loading="lazy" alt="Advent of Puzzles thumbnail" '
    'style="display:block;width:100%;height:auto;border-radius:10px"></a>'
    '<a href="https://adventofpuzzles.io/" target="_blank" rel="noopener noreferrer" '
    'data-play="advent-of-puzzles" data-play-name="Advent of Puzzles" '
    'aria-label="Play Advent of Puzzles" '
    'style="position:absolute;left:8px;bottom:8px;background:var(--lime);color:var(--on-lime);'
    'font-weight:800;font-size:13.5px;padding:7px 16px;border-radius:999px;text-decoration:none">Play ↗</a></span>'
    '<span style="min-width:0">'
    '<span style="display:block;color:#ffd84d;font-weight:800;font-size:12px;letter-spacing:.06em">CHRISTMAS · LAST DOORS</span>'
    '<span style="display:block;color:#fff;font-weight:850;font-size:clamp(19px,4.5vw,26px);line-height:1.15;margin-top:3px">Advent of Puzzles</span>'
    '<span style="display:block;color:var(--muted);font-size:14px;margin-top:3px">Ends Christmas Day — catch the last doors</span>'
    f'<a href="{BASE}/collections/christmas-daily-games/" '
    'style="display:inline-block;color:var(--lime);font-weight:750;font-size:14px;margin-top:5px;text-decoration:none">All Christmas picks →</a>'
    '</span></section>'
) if _today_key <= "2026-12-25" else ""

# New Year strip (Dharmesh haan 2026-12-24, live 27 Dec 08:00 IST =
# 26 Dec Pacific, isliye gate Pacific date par hai; 1 Jan ke baad khud band).
# Wordle top par, Milepost top par nahi (Dharmesh, 26 Dec).
newyear_strip = (
    '<section class="pp-ny-strip" aria-label="New Year daily games">'
    f'<a href="{BASE}/collections/new-year-daily-games/" aria-label="New Year daily games">'
    f'<img src="{BASE}/assets/thumbs-320/wordle.webp" width="320" height="200" '
    'loading="lazy" alt="Wordle thumbnail"></a>'
    '<div><small>NEW YEAR \u00b7 DAILY STREAK</small>'
    '<h2>New year, one puzzle a day</h2>'
    '<p>Pick one five-minute game and keep the streak alive through January.</p></div>'
    f'<a class="go" href="{BASE}/collections/new-year-daily-games/">Start your streak \u2192</a>'
    '</section>'
) if "2026-12-26" <= _today_key <= "2027-01-01" else ""

# New Year Boost sale (Dharmesh haan 2026-12-28, Foundplay sale dekhkar):
# price wahi $5/$15/$39, jhoothi discount nahi — sirf 1 Jan tak wali
# jaldi. Pacific date gate, 1 Jan ke baad rebuild me khud hat jayega.
NY_SALE = "2026-12-26" <= _today_key <= "2027-01-01"
ny_sale_banner = (
    '<section aria-label="New Year Boost for game makers" '
    'style="display:flex;gap:14px;align-items:center;flex-wrap:wrap;margin-top:14px;'
    'padding:16px 18px;border:1px solid #a855f7;border-radius:16px;'
    'background:linear-gradient(100deg,#3b1470,#6d28d9 45%,#365314);'
    'box-shadow:0 0 28px rgba(168,85,247,.35)">'
    '<div style="min-width:0">'
    '<span style="display:inline-block;background:#fff;color:#581c87;font-weight:900;'
    'font-size:11px;padding:4px 10px;border-radius:99px;letter-spacing:.5px">🎉 TILL JAN 1</span>'
    '<div style="color:#fff;font-size:20px;font-weight:900;margin-top:6px">'
    'New Year Boost — from <span style="color:#a3e635">$5</span></div>'
    '<p style="color:#e9d5ff;font-size:13.5px;margin:3px 0 0">Grab the homepage top spot '
    'for the New Year rush. Listing stays free, always.</p></div>'
    '<a href="https://www.paypal.com/ncp/payment/H4FX7BBWDV8N4" rel="noopener noreferrer" '
    'style="margin-left:auto;background:#a3e635;color:#16240a;font-weight:900;'
    'padding:12px 18px;border-radius:12px;white-space:nowrap;text-decoration:none">Boost — $5 →</a>'
    '</section>'
) if NY_SALE else ""

PP_UI_JS = r'''
<script>
/* New UI v6 sliders + Ask Playpost helper (2026-12-26, free in-site logic) */
(function(){
var reduced=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;
function slider(boxId,trackId,dotsId,prevId,nextId,ms,label){
var box=document.getElementById(boxId),track=document.getElementById(trackId),
dotsBox=document.getElementById(dotsId);
if(!box||!track||!dotsBox||!track.children.length)return;
var n=track.children.length,i=0,timer=null;
for(var k=0;k<n;k++){var d=document.createElement("button");d.type="button";
d.className="pp-dot";d.setAttribute("aria-label",label+" "+(k+1));
(function(k){d.onclick=function(){go(k);restart();};})(k);dotsBox.appendChild(d);}
var count=document.createElement("span");count.className="pp-dcount";dotsBox.appendChild(count);
function go(k){i=(k+n)%n;track.style.transform="translateX(-"+(i*100)+"%)";
for(var j=0;j<n;j++)dotsBox.children[j].classList.toggle("on",j===i);
count.textContent=(i+1)+" / "+n;}
function restart(){clearInterval(timer);if(reduced||document.hidden)return;
timer=setInterval(function(){go(i+1);},ms);}
var prev=document.getElementById(prevId),next=document.getElementById(nextId);
if(prev)prev.onclick=function(){go(i-1);restart();};
if(next)next.onclick=function(){go(i+1);restart();};
box.addEventListener("mouseenter",function(){clearInterval(timer);});
box.addEventListener("mouseleave",restart);
var x0=null;
box.addEventListener("touchstart",function(e){x0=e.touches[0].clientX;clearInterval(timer);},{passive:true});
box.addEventListener("touchend",function(e){if(x0===null)return;
var dx=e.changedTouches[0].clientX-x0;
if(Math.abs(dx)>42)go(i+(dx<0?1:-1));x0=null;restart();},{passive:true});
document.addEventListener("visibilitychange",function(){document.hidden?clearInterval(timer):restart();});
go(0);restart();
}
slider("pp-hero-show","pp-hero-track","pp-hero-dots","pp-hero-prev","pp-hero-next",4500,"Featured game");
slider("pp-spon-slider","pp-spon-track","pp-spon-dots","pp-spon-prev","pp-spon-next",4200,"Sponsored");
/* Game line: lagatar dheere slide, loop, hover/touch par ruke, swipe drag */
(function(){
var box=document.getElementById("pp-game-line"),track=document.getElementById("pp-game-line-track");
if(!box||!track||!track.children.length)return;
track.innerHTML+=track.innerHTML;
var items=track.children;
for(var c=items.length/2;c<items.length;c++){items[c].setAttribute("aria-hidden","true");items[c].setAttribute("tabindex","-1");}
var offset=0,paused=reduced,dragging=false,moved=0,startX=0,startOffset=0,resumeAt=0,last=performance.now();
function half(){return track.scrollWidth/2;}
function draw(){var h=half();if(h>0)offset=((offset%h)+h)%h;
track.style.transform="translate3d("+(-offset)+"px,0,0)";}
function tick(t){requestAnimationFrame(tick);
var dt=Math.min(50,t-last)/1000;last=t;
if(!paused&&!dragging&&!document.hidden&&performance.now()>resumeAt)offset+=30*dt;
draw();}
requestAnimationFrame(tick);
box.addEventListener("mouseenter",function(){paused=true;});
box.addEventListener("mouseleave",function(){paused=reduced;});
box.addEventListener("pointerdown",function(e){dragging=true;moved=0;startX=e.clientX;startOffset=offset;});
window.addEventListener("pointermove",function(e){if(!dragging)return;
var dx=e.clientX-startX;moved=Math.max(moved,Math.abs(dx));offset=startOffset-dx;draw();});
window.addEventListener("pointerup",function(){if(!dragging)return;dragging=false;
resumeAt=performance.now()+900;});
box.addEventListener("click",function(e){if(moved>8){e.preventDefault();e.stopPropagation();moved=0;}},true);
})();
/* Ask Playpost helper */
(function(){
var btn=document.getElementById("pp-ask-btn"),panel=document.getElementById("pp-ask-panel"),
msgs=document.getElementById("pp-ask-msgs"),form=document.getElementById("pp-ask-form"),
input=document.getElementById("pp-ask-input"),close=document.getElementById("pp-ask-close");
if(!btn||!panel||!msgs||!form)return;
var greeted=false,dataLoading=false;
function addMsg(text,me){var d=document.createElement("div");
d.className="pp-msg "+(me?"me":"bot");d.textContent=text;msgs.appendChild(d);
msgs.scrollTop=msgs.scrollHeight;return d;}
function ensureData(cb){
if(window.PP_GAMES&&window.PP_GAMES.length){cb();return;}
if(dataLoading){var iv=setInterval(function(){
if(window.PP_GAMES&&window.PP_GAMES.length){clearInterval(iv);cb();}},120);return;}
dataLoading=true;
var s=document.createElement("script");s.src="__BASE__/assets/games-data.js?v=__DATAV__";
s.onload=function(){cb();};
s.onerror=function(){dataLoading=false;addMsg("Games could not load — refresh the page and try again.");};
document.head.appendChild(s);}
var CATS=[["word","Word"],["letter","Word"],["crossword","Word"],["geography","Geography"],
["country","Geography"],["map","Geography"],["flag","Geography"],["logic","Logic"],
["grid","Logic"],["queens","Logic"],["trivia","Trivia and guessing"],["quiz","Trivia and guessing"],
["guess","Trivia and guessing"],["movie","Movies and music"],["film","Movies and music"],
["music","Movies and music"],["song","Movies and music"],["sport","Sports"],["football","Sports"],
["cricket","Sports"],["anime","Fandom"],["pokemon","Fandom"],["fandom","Fandom"],
["arcade","Arcade"],["action","Action"],["rare","Rare answers"],["hard","Logic"]];
function suggest(q){
ensureData(function(){
var t=" "+q.toLowerCase()+" ";
var cat=null;for(var i=0;i<CATS.length;i++){if(t.indexOf(CATS[i][0])>-1){cat=CATS[i][1];break;}}
var mins=null;
if(/2\s*min|two min|quick|fast|short/.test(t))mins=2;
else if(/5\s*min|five min/.test(t))mins=5;
var phone=/phone|mobile|tap/.test(t),kbd=/keyboard|typing|type/.test(t);
var surprise=/surprise|random|anything|kuch bhi/.test(t);
var pool=window.PP_GAMES.filter(function(g){return !g.ours;});
var scored=pool.map(function(g){
var s=0;
if(cat&&g.category===cat)s+=10;
if(mins&&g.minutes<=mins)s+=6;else if(mins&&g.minutes<=mins+1)s+=2;
if(phone&&g.phone)s+=4;
if(kbd&&g.inputKey==="keyboard")s+=4;
if(g.pick)s+=3;
if(g.daily===false&&cat!=="Action")s-=8;
s+=Math.random()*2;
return {g:g,s:s};});
scored.sort(function(a,b){return b.s-a.s;});
var top=scored.slice(0,3).map(function(x){return x.g;});
var intro=surprise?"Surprise! Try these three 🎲":
cat?("These "+cat+" games should suit you:"):
mins?("These quick games finish in about "+mins+" minutes:"):
"Here are three of today's best picks:";
addMsg(intro);
top.forEach(function(g){
var card=document.createElement("div");card.className="pp-askcard";
card.innerHTML='<img src="__BASE__/assets/thumbs-320/'+g.slug+'.webp" alt="" loading="lazy">'
+'<div><b>'+ppEsc(g.name)+'</b><span>'+ppEsc(g.category)+' · '+g.minutes+' min · '+ppEsc(g.input)+'</span>'
+'<div class="pp-acbtns"><a class="pp-acplay" href="'+ppEsc(g.url)+'" target="_blank" rel="noopener noreferrer" data-play="'+g.slug+'" data-play-name="'+ppEsc(g.name)+'">Play ↗</a>'
+'<a class="pp-acdet" href="__BASE__/games/'+g.slug+'/">Details</a></div></div>';
msgs.appendChild(card);});
msgs.scrollTop=msgs.scrollHeight;
if(window.gtag){try{gtag("event","ask_playpost",{query:q.slice(0,60)});}catch(e){}}
});}
function ask(q){q=(q||"").trim();if(!q)return;addMsg(q,true);suggest(q);}
btn.addEventListener("click",function(){
panel.hidden=!panel.hidden;
if(!panel.hidden){if(!greeted){greeted=true;
addMsg("Hi! I'm the Playpost helper 👋 Tell me what you feel like playing — like \"2 minute word game\" or \"geography game\".");}
setTimeout(function(){input.focus();},60);}});
if(close)close.addEventListener("click",function(){panel.hidden=true;btn.focus();});
form.addEventListener("submit",function(e){e.preventDefault();
var q=input.value;input.value="";ask(q);});
document.querySelectorAll("[data-ask]").forEach(function(chip){
chip.addEventListener("click",function(){ask(chip.getAttribute("data-ask"));});});
document.addEventListener("keydown",function(e){
if(e.key==="Escape"&&!panel.hidden){panel.hidden=true;btn.focus();}});
})();
})();
</script>
'''
# ---- New UI v6 (Dharmesh haan 2026-12-26): hero slideshow, game line,
# sponsored slider, PC sidebar, mobile bottom nav, Ask Playpost helper ----
def _by_slug(s):
    return next(g for g in GAMES if g["slug"] == s)
def _hero_slide(g, first=False):
    return ('<div class="pp-hslide"><article class="pp-featured">'
            f'<a class="pp-fimg" href="{BASE}/games/{g["slug"]}/" aria-label="{esc(g["name"])} details">'
            f'{thumb_img(g, "", eager=first, sizes="(max-width:760px) calc(100vw - 36px), 520px")}</a>'
            '<span class="pp-fbadge">⭐ FEATURED TODAY</span>'
            f'<button type="button" class="pp-fvote" data-upvote="{g["slug"]}" '
            f'aria-label="Vote for {esc(g["name"])}">❤️ <span data-upcount="{g["slug"]}">·</span></button>'
            f'<div class="pp-fbar"><div><b>{esc(g["name"])}</b>'
            f'<span>{esc(g["category"])} · {g["minutes"]} min · {esc(input_tag(g))}</span></div>'
            f'<a class="pp-fplay" href="{esc(g["url"])}" target="_blank" rel="noopener noreferrer" '
            f'data-play="{g["slug"]}" data-play-name="{esc(g["name"])}" '
            f'aria-label="Play {esc(g["name"])}">Play ↗</a></div></article></div>')
hero_slides_html = "".join(
    _hero_slide(_by_slug(s), first=(i == 0))
    for i, s in enumerate(("wordle", "connections", "globle", "framed", "queens")))
_line_seen, _line_games = set(), []
for _g in newest + picks:
    if _g["slug"] not in _line_seen and not _g.get("ours"):
        _line_seen.add(_g["slug"]); _line_games.append(_g)
    if len(_line_games) >= 10:
        break
gameline_html = "".join(
    f'<a class="pp-glitem" href="{esc(g["url"])}" target="_blank" rel="noopener noreferrer" '
    f'data-play="{g["slug"]}" data-play-name="{esc(g["name"])}" aria-label="Play {esc(g["name"])}">'
    f'<img src="{BASE}/assets/thumbs-320/{g["slug"]}.webp" width="320" height="200" loading="lazy" '
    f'alt="{esc(g["name"])} thumbnail" draggable="false">'
    f'<span class="pp-glplay">▶ Play</span><span class="pp-glname">{esc(g["name"])}</span></a>'
    for g in _line_games)
new_today_count = sum(1 for g in DAILY_GAMES if g.get("added") == _today_key)
_SPON_SLIDES = [
    ("s1", "SPONSORED · NEW YEAR TOP SPOT" if NY_SALE else "SPONSORED · TOP SPOT", "Your game here",
     "Top of the homepage, where every player lands first. Listing free; Boost puts your game here.",
     "Boost — $5", "https://www.paypal.com/ncp/payment/H4FX7BBWDV8N4", "20 counted plays"),
    ("s2", "SPONSORED · BOOST PLUS", "Your game here",
     "More time at the top, more players finding your game. Listing stays free either way.",
     "Boost Plus — $15", "https://www.paypal.com/ncp/payment/QPND3R3MKHV3L", "75 counted plays"),
    ("s3", "SPONSORED · LAUNCH", "Your game here",
     "Launch week at the top of the homepage — the big push for a brand-new game.",
     "Launch — $39", "https://www.paypal.com/ncp/payment/63V5AJLCS66JS", "250 counted plays"),
    ("s4", "SPONSORED · FULL SPONSOR", "Your game here",
     "The whole top spot is yours. Your game, front and centre, for every visitor.",
     "Full Sponsor — $299", BASE + "/advertise/", "Reserve the top spot"),
]
# FinnBots swap (Dharmesh haan 2026-12-29): their Telegram + Bluesky posts
# went live 29 Dec, so SUMBOT takes the first Sponsored slide through
# 1 Jan 2027 (Pacific drop-day gate; rebuild after 1 Jan restores the
# empty Boost slide on its own).
_sumbot = _by_slug("sumbot")
_sumbot_slide = (
    '<div class="pp-sponslide s1"><div class="pp-heroslot">'
    f'<a href="{BASE}/games/sumbot/" aria-label="SUMBOT details">'
    f'<img src="{BASE}/assets/thumbs-320/sumbot.webp" width="320" height="200" '
    'style="width:150px;height:auto;border-radius:12px;display:block" '
    'alt="SUMBOT thumbnail"></a>'
    '<div><span class="pp-tag">SPONSORED</span><h3>SUMBOT</h3>'
    f'<p>{esc(_sumbot["description"])} By FinnBots — free daily, no sign-up.</p>'
    '<div class="pp-sponbtns">'
    f'<a class="pp-boost" href="{esc(_sumbot["url"])}" target="_blank" '
    'rel="noopener noreferrer" data-play="sumbot" data-play-name="SUMBOT">Play ↗</a>'
    f'<a class="pp-plans" href="{BASE}/games/sumbot/">Game page</a>'
    '</div></div></div></div>'
) if _today_key <= "2027-01-01" else ""
sponsored_slider_html = (
    ny_sale_banner +
    '<section class="pp-sponsor" aria-label="Sponsored games">'
    '<div class="pp-sponhead"><h2>📣 Sponsored</h2>'
    f'<a href="{BASE}/advertise/">Advertise →</a></div>'
    '<div class="pp-sponslider" id="pp-spon-slider"><div class="pp-spontrack" id="pp-spon-track">'
    + _sumbot_slide
    + "".join(
        f'<div class="pp-sponslide {cls}"><div class="pp-heroslot"><div class="pp-plus" aria-hidden="true">+</div>'
        f'<div><span class="pp-tag">{tag}</span><h3>{title}</h3><p>{text}</p>'
        f'<div class="pp-sponbtns"><a class="pp-boost" href="{href}" rel="noopener noreferrer">{btn}</a>'
        f'<a class="pp-plans" href="{BASE}/advertise/">{plays}</a></div></div></div></div>'
        for cls, tag, title, text, btn, href, plays in
        (_SPON_SLIDES[1:] if _sumbot_slide else _SPON_SLIDES))
    + '</div>'
    '<button type="button" class="pp-sponarrow prev" id="pp-spon-prev" aria-label="Previous sponsored">‹</button>'
    '<button type="button" class="pp-sponarrow next" id="pp-spon-next" aria-label="Next sponsored">›</button>'
    '</div><div class="pp-dots" id="pp-spon-dots"></div></section>')
_CAT_ICONS = {"Word": "🔤", "Logic": "🧠", "Trivia and guessing": "❓",
              "Movies and music": "🎬", "Geography": "🌍", "Sports": "🏆",
              "Rare answers": "✨", "Arcade": "🎮", "Fandom": "⭐", "Action": "🕹️"}
pp_sidebar_html = (
    '<aside class="pp-side" aria-label="Playpost Daily categories">'
    f'<a class="pp-slogo" href="{BASE}/" aria-label="Playpost Daily — home">'
    f'<img src="{BASE}/assets/logo-emblem-96.webp" alt="Playpost Daily logo" width="44" height="44">'
    '<b>PLAYPOST<i>.</i></b><span class="pp-daily">DAILY</span></a>'
    f'<a class="pp-slink" href="{BASE}/trending/">🔥 Trending</a>'
    + "".join(
        f'<a class="pp-slink" href="{BASE}/categories/{slugify(c)}/">'
        f'{_CAT_ICONS.get(c, "🎲")} {esc({"Movies and music": "Movies & music", "Trivia and guessing": "Trivia"}.get(c, c))}<em>{cat_count(c)}</em></a>' for c in CATS)
    + '<div class="pp-boostbox"><b>🚀 Boost your game</b>'
    '<p>Listing is free. Boost puts your game at the top of the homepage — from $5.</p>'
    f'<a href="{BASE}/advertise/">Boost — $5</a>'
    f'<a class="pp-submitfree" href="{BASE}/submit/">Submit your game FREE</a></div></aside>')
pp_home_extras = (
    pp_sidebar_html
    + '<nav class="pp-bottomnav" aria-label="Main">'
    f'<a class="on" href="{BASE}/"><span>🏠</span>Home</a>'
    '<a href="#trending"><span>🔥</span>Trending</a>'
    '<a href="#browse"><span>🧩</span>Categories</a>'
    '<a href="#shelf"><span>📚</span>My Shelf</a></nav>'
    '<button type="button" class="pp-askbtn" id="pp-ask-btn" aria-haspopup="dialog">💬 Ask Playpost</button>'
    '<section class="pp-askpanel" id="pp-ask-panel" role="dialog" aria-label="Ask Playpost game helper" hidden>'
    '<div class="pp-askhead"><div><b>💬 Ask Playpost</b>'
    '<span>Tell me what you feel like playing</span></div>'
    '<button type="button" class="pp-askclose" id="pp-ask-close" aria-label="Close helper">✕</button></div>'
    '<div class="pp-askmsgs" id="pp-ask-msgs" aria-live="polite"></div>'
    '<div class="pp-askchips">'
    '<button type="button" class="pp-askchip" data-ask="2 minute game">⚡ 2 min game</button>'
    '<button type="button" class="pp-askchip" data-ask="word game">🔤 Word game</button>'
    '<button type="button" class="pp-askchip" data-ask="surprise me">🎲 Surprise me</button></div>'
    '<form class="pp-askform" id="pp-ask-form">'
    '<input id="pp-ask-input" type="text" maxlength="120" autocomplete="off" '
    'placeholder="Type here… e.g. geography game" aria-label="Ask for a game">'
    '<button type="submit">Ask</button></form></section>'
    + PP_UI_JS.replace("__BASE__", BASE).replace(
        "__DATAV__", f"{len(GAMES)}-{_drop_day:%Y%m%d}"))


phone_count = sum(1 for g in GAMES if g.get("input") != "keyboard")
quick_count = sum(1 for g in GAMES if g["minutes"] <= 5)
body = f"""
<div class="pp-searchrow"><div class="searchbar"><input id="pp-search" type="search" maxlength="80" placeholder="Search {DAILY_COUNT:,} games… Wordle, geography" aria-label="Search daily games" autocomplete="off"></div><button type="button" class="pp-surprise" id="surprise-btn">🎲 Surprise me</button><button type="button" class="pp-surprise" id="install-btn" onclick="ppInstall()" hidden>📲 Install</button></div>
<nav class="quickbar" aria-label="Categories"><a class="hot" href="#trending">🔥 Trending</a><a href="#browse">Categories</a>{''.join(f'<a href="#cat-{slugify(c)}">{esc(c)}</a>' for c in CATS)}<a href="{BASE}/games/">All {len(GAMES)} games →</a></nav>
<section class="pp-wow" aria-label="Playpost Daily featured games">
<div class="pp-wowgrid"><div>
<div class="pp-livechips"><span class="pp-livechip">✨ <b>+{new_today_count}</b>&nbsp;new today</span><span class="pp-livechip">🎲 <b>5</b>&nbsp;fresh picks today</span><span class="pp-livechip">📱 <b>{phone_count}</b>&nbsp;phone-friendly</span></div>
<h1><span class="num">{DAILY_COUNT:,}</span> free daily games.<br>One stop<span class="stop">.</span></h1>
<p class="sub">Playpost Daily — Wordle, Connections, Queens and {DAILY_COUNT - 3:,} more. A fresh puzzle every day. No download, no sign-up, just play.</p>
<div class="pp-cta"><a class="pp-playnow" href="#drop-grid">▶ Play today</a><a class="pp-browse" href="{BASE}/games/">Browse all →</a><span class="pp-countdown">⏳ Next drop in <b id="drop-countdown">…</b></span></div>
</div>
<div class="pp-heroshow" id="pp-hero-show"><div class="pp-htrack" id="pp-hero-track">{hero_slides_html}</div>
<button type="button" class="pp-harrow prev" id="pp-hero-prev" aria-label="Previous featured game">‹</button>
<button type="button" class="pp-harrow next" id="pp-hero-next" aria-label="Next featured game">›</button>
<div class="pp-dots" id="pp-hero-dots"></div></div>
</div>
<div class="pp-gameline" id="pp-game-line" aria-label="Sliding row of daily games — tap a game to play"><div class="pp-gltrack" id="pp-game-line-track">{gameline_html}</div></div>
</section>
<div id="search-results" hidden><h2 class="section" style="text-align:left">Search results</h2><p class="section-note" id="search-note" style="text-align:left"></p><div class="grid" id="search-grid" style="text-align:left"></div></div>
<div id="return-banner" class="returnbanner" hidden></div>
<section class="dropstrip" id="drop-strip" aria-label="Today's drop progress">
<div class="ringwrap" aria-hidden="true"><svg viewBox="0 0 44 44"><circle class="ring-bg" cx="22" cy="22" r="18"></circle><circle class="ring-fg" id="drop-ring" cx="22" cy="22" r="18"></circle></svg><b id="drop-ring-num">0/5</b></div>
<div class="dropstrip-main"><b id="drop-strip-title">Today's drop — 5 fresh picks</b><span id="drop-strip-sub">{drop_sub_html}</span>
<div class="dropchips" id="drop-chips">{drop_chips_html}</div></div>
{drop_next_html}
</section>
<nav class="quickbar" aria-label="Daily challenge and chart"><a class="hot" href="{BASE}/challenge/">🎯 Daily Challenge</a><a href="{BASE}/game-of-the-day/">🏆 Game of the Day</a><a href="{BASE}/chart/">📈 Weekly 25</a><a href="{BASE}/unlimited/">♾️ Unlimited shuffle</a></nav>
{christmas_strip}
{newyear_strip}

{sponsored_slider_html}
<div class="section-head"><h2>⭐ Today's drop</h2><a href="{BASE}/games/">All {DAILY_COUNT:,} games →</a></div>
<div class="dropcard"><div><b style="color:#fff">Next drop in</b><br><span style="color:var(--muted);font-size:14px">New games drop twice a day, 6 AM & 6 PM Pacific<span id="next-drop-when"></span> — every drop is logged in the <a href="{BASE}/diary/" style="color:var(--lime)">Drop Diary</a>. Five picks for today:</span> <button type="button" class="fpill" onclick="ppReminder()">⏰ Remind me</button></div><span class="countdown" id="drop-countdown-3" style="margin-left:auto">…</span></div>
<div class="grid" id="drop-grid"></div>
<div class="sharebar" id="drop-share"></div>
<div class="pp-cols"><section><div class="section-head" id="trending"><h2>🔥 Trending</h2><a href="{BASE}/trending/">Full chart →</a></div>
<p class="section-note" id="trend-note" style="margin-top:0">Ranked by real plays — most played first. Votes break ties. No fake numbers.</p>
<div class="filterrow" id="trend-sort" aria-label="Trending time filter">
<button type="button" class="fpill" data-twindow="12h">12 hours</button>
<button type="button" class="fpill" data-twindow="24h">24 hours</button>
<button type="button" class="fpill active" data-twindow="48h">48 hours</button>
<button type="button" class="fpill" data-twindow="7d">7 days</button>
<button type="button" class="fpill" data-twindow="30d">30 days</button>
<button type="button" class="fpill" data-twindow="all">All time</button></div>
<div class="trend" id="trending-list">{trend_fallback}</div></section><aside><div class="pp-makerbox"><b>🚀 Maker zone</b><p>Launch Week race — new games race for ❤️ votes every week, top 3 become Game of the Week. Listing is free, always; Boost puts your game in the sponsored slider above.</p><a class="pp-mbtn" href="{BASE}/submit/">Submit your game FREE</a><a class="pp-mbtn ghost" href="{BASE}/promo-pack/">Maker promo pack</a></div>{launch_strip}</aside></div>
<div id="new-week"{new_week_hidden}><div class="section-head"><h2>✨ New this week</h2><a href="{BASE}/diary/">Drop Diary →</a></div>
<p class="section-note" id="new-week-note" style="margin-top:0">{new_week_note}</p>
<div class="newstrip" id="new-week-strip">{new_week_cards}</div></div>

<section class="promote" aria-label="Promote your daily game">
<div class="promote-head"><h2>📣 Promote your game</h2><span>Listing is always free — you only pay for Boost. Sponsored spots are labelled, plays are counted honestly.</span><a href="{BASE}/advertise/">All plans →</a></div>
<div class="pricegrid">
<a class="pricecard" href="https://www.paypal.com/ncp/payment/H4FX7BBWDV8N4" rel="noopener noreferrer"><span class="pname">Boost</span><div class="pprice">$5</div><span class="pplays">Top sponsored spot</span><p>A first taste of Playpost traffic.</p></a>
<a class="pricecard" href="https://www.paypal.com/ncp/payment/QPND3R3MKHV3L" rel="noopener noreferrer"><span class="pname">Boost Plus</span><div class="pprice">$15</div><span class="pplays">Homepage + section top spots</span><p>Homepage + your section page.</p></a>
<a class="pricecard hot" href="https://www.paypal.com/ncp/payment/63V5AJLCS66JS" rel="noopener noreferrer"><span class="pname">Launch ★</span><div class="pprice">$39</div><span class="pplays">The big top slot + Spotlight</span><p>Homepage Takeover — the big slot above + Creator Spotlight.</p></a>
</div></section>

<h2 class="section">Popular searches</h2>
<div class="catlinks scrollrow"><a href="{BASE}/trending/">Trending daily games</a><a href="{BASE}/best-daily-games/">Best daily games</a><a href="{BASE}/daily-word-games/">Daily word games</a><a href="{BASE}/daily-puzzle-games/">Daily puzzle games</a><a href="{BASE}/no-sign-up-daily-games/">No sign-up games</a><a href="{BASE}/games-like-wordle/">Games like Wordle</a><a href="{BASE}/games-like-connections/">Games like Connections</a><a href="{BASE}/games-like-worldle/">Games like Worldle</a><a href="{BASE}/games-like-krillion/">Games like Krillion</a><a href="{BASE}/linkedin-games-alternatives/">LinkedIn Games alternatives</a><a href="{BASE}/phone-daily-games/">Phone games</a><a href="{BASE}/chromebook-daily-games/">Chromebook games</a><a href="{BASE}/ai-made-daily-games/">AI-made games</a><a href="{BASE}/collections/two-minute-games/">2-minute games</a><a href="{BASE}/collections/five-minute-games/">Five-minute games</a><a href="{BASE}/faq/">Daily games FAQ</a></div>
<div id="jumpback" hidden><h2 class="section">Welcome back — jump back in</h2>
<p class="section-note">Games you played from Playpost recently.</p>
<div class="grid" id="jumpback-grid"></div></div>
<div id="because" hidden><h2 class="section" id="because-title">Because you played</h2>
<p class="section-note">More in the same section, fresh puzzle waiting.</p>
<div class="grid" id="because-grid"></div></div>
<div id="favourites" hidden><h2 class="section">Your favourites</h2>
<p class="section-note">Games you saved with the heart button. Share them as your own morning set:</p>
<div class="grid" id="favourites-grid"></div><div class="sharebar" id="fav-share"></div></div>
<h2 class="section" id="browse">Browse categories</h2>
<p class="section-note">Pick a section. Daily games reset every day; Action games play any time.</p>
<div class="cattiles">{''.join(f'<a class="cattile" href="{BASE}/categories/{slugify(c)}/">{thumb_img(next((g for g in GAMES if g["category"] == c and g.get("pick")), next(g for g in GAMES if g["category"] == c)))}<span class="catlabel">{esc(c)}<small>{sum(1 for g in GAMES if g["category"] == c)} {"browser game" if c == "Action" and sum(1 for g in GAMES if g["category"] == c) == 1 else "browser games" if c == "Action" else "daily games"}</small></span></a>' for c in CATS)}</div>
<div class="section-head"><h2>Browse by tag</h2><a href="{BASE}/tags/">All tags →</a></div>
<p class="section-note">Find games by flavour, not just section — Wordle-like, grid puzzles, Pokémon, five-minute fixes.</p>
<div class="tagcloud">{''.join(f'<a href="{BASE}/tags/{t}/">#{esc(tag_label(t))} <small>{len(tag_games(t))}</small></a>' for t in sorted(TAGS, key=lambda t: -len(tag_games(t)))[:14])}</div>
<section class="shelf" id="shelf" aria-label="My shelf">
<h2>📚 My shelf</h2>
<p style="color:var(--muted)">Your daily ritual, kept in your own browser — no account. Play a game from Playpost and it ticks itself off here.</p>
<div class="stats">
<div class="stat"><b id="shelf-streak">–</b><span>day streak</span></div>
<div class="stat"><b id="shelf-today">–</b><span>played today</span></div>
<div class="stat"><b id="shelf-favs">–</b><span>favourites saved</span></div>
<div class="stat"><b id="shelf-level">–</b><span>player level</span></div>
</div>
<b style="color:#fff" id="shelf-progress-label">Today's drop</b>
<div class="progress"><i id="shelf-progress" style="width:0%"></i></div>
<div class="checks" id="shelf-checks"></div>
<p class="leveline" id="shelf-level-label">Your level grows every time you play from Playpost.</p>
<div class="progress"><i id="shelf-level-progress" style="width:0%"></i></div>
<b style="color:#fff">Streak badges</b>
<div class="badges" id="shelf-badges"></div>
<p style="color:var(--faint);font-size:13px;margin-top:6px" id="shelf-next-badge"></p>
<div class="sharebar" id="shelf-share"></div>
<div class="setrow">
<button type="button" class="btn" style="margin-top:0" onclick="ppReminder()">⏰ Daily drop reminder (.ics)</button>
<a class="btn ghost" style="margin-top:0" href="{BASE}/collection/">Make a shareable collection</a>
<a class="btn ghost" style="margin-top:0" href="{BASE}/today/">Daily games today →</a>
</div>
<p style="color:var(--faint);font-size:13px;margin-top:10px">The reminder is a calendar file: 15-minute events every day at 6 AM and 6 PM Pacific, when the new drops land. Shelf data never leaves this browser.</p>
</section>
<section class="playlist" id="playlist" aria-label="Play 3 quick games">
<h2>⚡ Play 3 quick games</h2>
<p style="color:var(--muted)">No time to browse? We pick three five-minute daily games for today — play them, tick them off, done. About ten minutes, start to finish.</p>
<div class="checks" id="playlist-checks"></div>
<div class="setrow">
<button type="button" class="btn" style="margin-top:0" id="playlist-btn">🎲 Pick my 3 games</button>
<a class="btn ghost" style="margin-top:0" href="{BASE}/bundles/">Browse game bundles</a>
</div>
<p style="color:var(--faint);font-size:13px;margin-top:10px" id="playlist-note">Your three stay saved for today in this browser. Tap Pick again any time for a fresh three.</p>
</section>
<div class="banner"><div><h2>Can't pick? Surprise me 🎲</h2><p>One tap, one random daily game. Your next morning ritual might be hiding in here.</p></div><button type="button" class="btn" id="surprise-btn-2">Surprise me</button></div>
{('<div class="banner" style="background:linear-gradient(120deg,#1b2a52,#123524)"><div><h2>🎆 New Year daily games</h2><p>One puzzle a day, five minutes or less — start a streak that actually sticks.</p></div><a class="btn" href="' + BASE + '/collections/new-year-daily-games/">Start your streak</a></div>') if newyear_strip else '<div class="banner" style="background:linear-gradient(120deg,#3a1230,#123524)"><div><h2>🎄 Christmas &amp; winter picks</h2><p>Cozy daily games for December mornings — five-minute puzzles to play with a hot drink.</p></div><a class="btn" href="' + BASE + '/collections/christmas-daily-games/">See the picks</a></div>'}
<h2 class="section">Editor's picks</h2>
<p class="section-note">The games we would hand to a friend first.</p>
<div class="grid">{''.join(card(g) for g in picks)}</div>
<h2 class="section">Browse by section</h2>
<div class="catlinks">{''.join(f'<a href="{BASE}/categories/{slugify(c)}/">{esc(c)} ({sum(1 for g in GAMES if g["category"]==c)})</a>' for c in CATS)}</div>
<h2 class="section">Start here</h2>
<p class="section-note">New to daily games, or finished today's puzzle already?</p>
<div class="catlinks"><a href="{BASE}/faq/">Daily games questions, answered</a><a href="{BASE}/best-daily-games/">Best daily games to play today</a><a href="{BASE}/games-like-krillion/">Games like Krillion</a><a href="{BASE}/games-like-wordle/">Games like Wordle</a></div>
"""
for c in CATS:
    games = [g for g in GAMES if g["category"] == c]
    # Homepage preview only: rendering all 650+ cards made the front page
    # >1.2 MB of HTML and hurt mobile loading. The full, crawlable lists
    # remain on /games/ and each category page.
    preview = sorted(games, key=lambda g: (not g.get("pick"),
                                           -(int(g.get("added", "0").replace("-", "") or 0))))[:6]
    body += (f'<div class="section-head" id="cat-{slugify(c)}"><h2>{esc(c)}</h2>'
             f'<a href="{BASE}/categories/{slugify(c)}/">View all {len(games)} →</a></div>'
             f'<p class="section-note catpreview-note">{len(games)} {"browser games" if c == "Action" else "daily games"} — top picks and newest first</p>'
             f'<div class="grid">{"".join(card(g) for g in preview)}</div>')
body += f"""
<div class="dropmail">
<span class="cd-pill">● Next drop in <span id="drop-countdown-2">…</span></span>
<h2>Never miss<span class="lime">a drop.</span></h2>
<p><b style="color:#fff">The Friday Post</b> — the week's best daily games, by email every Friday.</p>
<form id="friday-form" novalidate><input type="email" id="friday-email" placeholder="Your email" aria-label="Your email" autocomplete="email" maxlength="254" required>
<span class="hp"><label>Leave this empty<input type="text" id="friday-website" tabindex="-1" autocomplete="off"></label></span>
<button type="submit">Sign me up</button></form>
<p class="fine" id="friday-error" role="alert" hidden></p>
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
<p class="section-note" style="margin-top:14px">More answers on reset times, free games and phone picks: <a href="{BASE}/faq/" style="color:var(--lime)">read the full daily games FAQ</a>.</p>
<div class="feature"><div>
<h2>Made a daily game? Submit it — free 🎮</h2>
<p>List your game on Playpost for free, forever. It joins the next drop (6 AM or 6 PM Pacific) in front of people who play a puzzle every single morning — no account, no fee, two minutes to submit.</p>
<a class="btn big" href="{BASE}/submit/">Submit your game — free</a>
<a class="btn ghost" href="{BASE}/badge/">Get the Listed badge</a>
<a class="btn ghost" href="{BASE}/makers/">Maker promotion kit</a>
</div></div>
"""
body += pp_home_extras

games_js = json.dumps([{"slug": g["slug"], "name": g["name"], "category": g["category"],
                        "description": g["description"], "minutes": g["minutes"],
                        "input": input_tag(g), "inputKey": g.get("input", "both"), "phone": g.get("input") != "keyboard",
                        "added": g.get("added", ""), "tags": g.get("tags", []), "pick": bool(g.get("pick")),
                        "ours": bool(g.get("ours")), "url": g["url"], "maker": g.get("maker",""), "daily": g.get("daily", True), "platform": g.get("platform","")} for g in GAMES], separators=(",", ":")).replace("</", "<\\/")
# Homepage catalogue data as a deferred external file: inline it was ~483KB of
# the 660KB homepage and delayed mobile LCP. Deferred = downloads in parallel,
# runs before DOMContentLoaded, so search/drop code below works unchanged.
write("assets/games-data.js", "var PP_GAMES=" + games_js + ";\n")
body += """
<script>
window.ppFavs=window.ppFavs||function(){try{return JSON.parse(localStorage.getItem("pp_favs")||"[]");}catch(e){return[];}};
function ppHomeInit(){
var quickSearch=document.getElementById("pp-quick-search"),mainSearch=document.getElementById("pp-search");
if(quickSearch&&mainSearch){quickSearch.addEventListener("input",function(){mainSearch.value=quickSearch.value;mainSearch.dispatchEvent(new Event("input",{bubbles:true}));var r=document.getElementById("search-results");if(r&&quickSearch.value.trim())r.scrollIntoView({behavior:"smooth",block:"start"});});}
function pacificParts(d){var f=new Intl.DateTimeFormat("en-US",{timeZone:"America/Los_Angeles",year:"numeric",month:"2-digit",day:"2-digit",hour:"2-digit",minute:"2-digit",second:"2-digit",hour12:false});
var o={};f.formatToParts(d).forEach(function(x){o[x.type]=x.value});return o;}
function dropDate(){var p=pacificParts(new Date());var d=new Date(Date.UTC(+p.year,+p.month-1,+p.day));
if(+p.hour<6)d.setUTCDate(d.getUTCDate()-1);return d;}
function seedRand(seed){return function(){seed=(seed*1103515245+12345)%2147483648;return seed/2147483648;};}
function cardHtml(g,sz){return '<div class="card"><button type="button" class="votepill" data-upvote="'+g.slug+'" aria-label="Vote for '+ppEsc(g.name)+'">❤️ <span data-upcount="'+g.slug+'">·</span></button><div class="thumbbox"><a class="thumbwrap" href="__BASE__/games/'+g.slug+'/"><img class="thumb" src="__BASE__/assets/thumbs-320/'+g.slug+'.webp" srcset="__BASE__/assets/thumbs-320/'+g.slug+'.webp 320w, __BASE__/assets/thumbs/'+g.slug+'.webp 640w" sizes="'+(sz||"(max-width:640px) 32vw, 220px")+'" width="640" height="400" loading="lazy" alt="'+ppEsc(g.name)+' — '+ppEsc(g.category.toLowerCase())+' daily game thumbnail"></a><a class="playpill" href="'+ppEsc(g.url)+'" target="_blank" rel="noopener noreferrer" data-play="'+g.slug+'" data-play-name="'+ppEsc(g.name)+'" aria-label="Play '+ppEsc(g.name)+'">Play ↗</a></div><a class="cardbody-link" href="__BASE__/games/'+g.slug+'/"><div class="cardbody"><h3>'+ppEsc(g.name)+'</h3></div></a><button type="button" class="savebtn" data-fav="'+g.slug+'" aria-label="Save '+ppEsc(g.name)+' to favourites">♡ Save</button></div>';}
function renderFavs(){var f=ppFavs().map(bySlug).filter(Boolean);var box=document.getElementById("favourites");
if(!box)return;box.hidden=!f.length;
document.getElementById("favourites-grid").innerHTML=f.map(cardHtml).join("");ppMarkFavs();
var sh=ppShareSet(f.map(function(g){return g.slug;}),"My morning set");
document.getElementById("fav-share").innerHTML='<a href="'+sh.wa+'" rel="noopener noreferrer">Share my set on WhatsApp</a>'+
'<a href="'+sh.x+'" rel="noopener noreferrer">Share on X</a>'+
'<button type="button" data-copy="'+sh.url+'" onclick="copyShare(this)">Copy collection link</button>';}
document.addEventListener("pp-favs",renderFavs);
function bySlug(slug){for(var i=0;i<PP_GAMES.length;i++)if(PP_GAMES[i].slug===slug)return PP_GAMES[i];return null;}
function surprise(){var recent=[];try{recent=JSON.parse(localStorage.getItem("pp_recent")||"[]");}catch(e){}
var pool=PP_GAMES.filter(function(g){return recent.indexOf(g.slug)===-1;});
if(pool.length<8)pool=PP_GAMES;
var g=pool[Math.floor(Math.random()*pool.length)];location.href="__BASE__/games/"+g.slug+"/";}
["surprise-btn","surprise-btn-2"].forEach(function(id){var b=document.getElementById(id);if(b)b.addEventListener("click",surprise);});
renderFavs();
if(location.hash==="#search"){setTimeout(function(){ppSearch();},300);}
var ff=document.getElementById("friday-form");
if(ff)ff.addEventListener("submit",function(e){e.preventDefault();
if(document.getElementById("friday-website").value)return;
var em=document.getElementById("friday-email").value.trim();
var err=document.getElementById("friday-error");
if(!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(em)){err.hidden=false;err.textContent="Please enter a valid email address, like you@example.com.";document.getElementById("friday-email").focus();return;}
err.hidden=true;
location.href="mailto:?subject="+encodeURIComponent("Subscribe me to The Friday Post")+
"&body="+encodeURIComponent("Please add "+em+" to The Friday Post — the week's best daily games, every Friday.");});
var searchInput=document.getElementById("pp-search");
if(searchInput){searchInput.addEventListener("input",function(){
var q=searchInput.value.trim().toLowerCase();var box=document.getElementById("search-results");
if(!q){box.hidden=true;return;}
var hits=PP_GAMES.filter(function(g){return (g.name+" "+g.category+" "+g.description+" "+(g.tags||[]).join(" ")).toLowerCase().indexOf(q)>-1;});
box.hidden=false;
var note=document.getElementById("search-note");
if(hits.length){var from=parseInt(note.getAttribute("data-n")||"0",10),to=hits.length,t0=null;
note.setAttribute("data-n",to);
(function step(ts){if(!t0)t0=ts;var p=Math.min(1,(ts-t0)/320);
note.textContent=Math.round(from+(to-from)*p)+" game"+(to>1?"s":"")+" found";
if(p<1)requestAnimationFrame(step);})(performance.now());}
else{note.setAttribute("data-n","0");note.textContent="No games match — try a category like word, geography or movies.";}
var sg=document.getElementById("search-grid");
sg.innerHTML=hits.slice(0,12).map(cardHtml).join("");
sg.classList.remove("pp-fade");void sg.offsetWidth;sg.classList.add("pp-fade");ppMarkFavs();});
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
var rnd=seedRand(seed);var pool=PP_GAMES.filter(function(g){return g.daily!==false;});
for(var i=pool.length-1;i>0;i--){var j=Math.floor(rnd()*(i+1));var t=pool[i];pool[i]=pool[j];pool[j]=t;}
var drop=pool.slice(0,5);window.PP_DROP=drop;
document.getElementById("drop-grid").innerHTML=drop.map(function(g){
return cardHtml(g);}).join("");
// Today's-drop progress strip + "back for more?" next-game banner.
// Directory visitors leave to play on the maker's site; when they come
// back (back button / tab return) these show what is ticked off and
// suggest the next unplayed game, so one visit becomes a round of games.
function nextSuggestion(excludeSlug){
var played=(ppPlayed()[ppDayKey()]||[]);
function fresh(g){return g&&g.slug!==excludeSlug&&played.indexOf(g.slug)===-1;}
var cand=drop.filter(fresh);if(cand.length)return cand[0];
try{var pl=JSON.parse(localStorage.getItem("pp_playlist")||"null");
if(pl&&pl.day===ppDayKey()){cand=pl.slugs.map(bySlug).filter(fresh);if(cand.length)return cand[0];}}catch(e){}
var last=bySlug(excludeSlug);
if(last){cand=PP_GAMES.filter(function(g){return g.category===last.category&&fresh(g);});
if(cand.length)return cand[0];}
cand=PP_GAMES.filter(function(g){return g.minutes<=5&&fresh(g);});
return cand.length?cand[Math.floor(Math.random()*cand.length)]:null;}
function renderDropStrip(){
var strip=document.getElementById("drop-strip");if(!strip)return;
var played=(ppPlayed()[ppDayKey()]||[]);
var done=drop.filter(function(g){return played.indexOf(g.slug)>-1;}).length;
strip.hidden=false;
document.getElementById("drop-ring-num").textContent=done+"/"+drop.length;
var ring=document.getElementById("drop-ring");
if(ring)ring.style.strokeDashoffset=String(113.1*(1-done/drop.length));
var nxt=drop.filter(function(g){return played.indexOf(g.slug)===-1;})[0];
document.getElementById("drop-strip-title").textContent=
done===drop.length?"Today's drop complete 🎉":
done?"Today's drop — "+done+" of "+drop.length+" played":"Today's drop — 5 fresh picks";
document.getElementById("drop-strip-sub").textContent=
done===drop.length?"All five ticked off. New drop at 6 AM & 6 PM Pacific.":
nxt?"Next up: "+nxt.name+" · ~"+nxt.minutes+" min":"";
document.getElementById("drop-chips").innerHTML=drop.map(function(g){
var ok=played.indexOf(g.slug)>-1;
return '<a class="dropchip'+(ok?" done":"")+'" href="__BASE__/games/'+g.slug+'/">'+
(ok?"✓ ":"○ ")+ppEsc(g.name)+"</a>";}).join("");
var btn=document.getElementById("drop-next");
if(nxt){btn.href="__BASE__/games/"+nxt.slug+"/";btn.textContent="▶ "+nxt.name;}
else{btn.href="#trending";btn.textContent="Trending →";}}
function renderReturnBanner(){
var box=document.getElementById("return-banner");if(!box)return;
var last=null;try{last=JSON.parse(localStorage.getItem("pp_last_out")||"null");}catch(e){}
var dismissed=null;try{dismissed=localStorage.getItem("pp_return_dismissed");}catch(e){}
if(!last||!last.ts||Date.now()-last.ts>18*36e5||String(last.ts)===dismissed){box.hidden=true;return;}
var nxt=nextSuggestion(last.slug);
if(!nxt){box.hidden=true;return;}
var played=(ppPlayed()[ppDayKey()]||[]);
var dropDone=drop.every(function(g){return played.indexOf(g.slug)>-1;});
box.hidden=false;
box.innerHTML='<span class="rb-text">👋 <b>Back for more?</b> You played <b>'+ppEsc(last.name||last.slug)+'</b>.'+
(dropDone?" Today's drop is complete 🎉":"")+
' Next up: <b>'+ppEsc(nxt.name)+'</b> <span class="rb-meta">'+ppEsc(nxt.category)+' · ~'+nxt.minutes+' min</span></span>'+
'<span class="rb-btns"><a class="rb-play" href="'+ppEsc(nxt.url)+'" rel="noopener noreferrer" data-play="'+nxt.slug+
'" data-play-name="'+ppEsc(nxt.name)+'" data-next-game="'+nxt.slug+'">▶ Play '+ppEsc(nxt.name)+'</a>'+
'<a class="rb-details" href="__BASE__/games/'+nxt.slug+'/">Details</a>'+
'<button type="button" class="rb-close" aria-label="Dismiss next-game suggestion">✕</button></span>';
var close=box.querySelector(".rb-close");
if(close)close.addEventListener("click",function(){
try{localStorage.setItem("pp_return_dismissed",String(last.ts));}catch(e){}
box.hidden=true;});
try{if(window.gtag&&sessionStorage.getItem("pp_return_shown")!==String(last.ts)){
sessionStorage.setItem("pp_return_shown",String(last.ts));
gtag("event","return_next_shown",{from_game:last.slug,next_game:nxt.slug});}}catch(e){}}
document.addEventListener("click",function(e){
var nx=e.target.closest?e.target.closest("[data-next-game]"):null;
if(nx&&window.gtag){try{gtag("event","next_game_click",
{game_slug:nx.getAttribute("data-next-game"),transport_type:"beacon"});}catch(_e){}}});
renderDropStrip();renderReturnBanner();
function renderShelf(){var played=(ppPlayed()[ppDayKey()]||[]);
var done=drop.filter(function(g){return played.indexOf(g.slug)>-1;}).length;
document.getElementById("shelf-streak").textContent=ppStreak()+" 🔥";
document.getElementById("shelf-today").textContent=played.length;
document.getElementById("shelf-favs").textContent=ppFavs().length;
var totalPlayed=0;Object.keys(ppPlayed()).forEach(function(d){totalPlayed+=ppPlayed()[d].length;});
var levels=[[0,"New player"],[1,"Coffee-break player"],[5,"Morning regular"],[15,"Puzzle hunter"],[30,"Streak keeper"],[60,"Daily devotee"],[100,"Playpost pro"],[200,"Daily games royalty"]];
var li=0;levels.forEach(function(l,i){if(totalPlayed>=l[0])li=i;});
document.getElementById("shelf-level").textContent="Lv "+(li+1);
var nextLv=levels[li+1];
document.getElementById("shelf-level-label").innerHTML="<b>"+levels[li][1]+"</b> · "+totalPlayed+" game"+(totalPlayed===1?"":"s")+" played from Playpost"+
(nextLv?" · "+(nextLv[0]-totalPlayed)+" more to reach <b>"+nextLv[1]+"</b>":" · top level reached 👑");
document.getElementById("shelf-level-progress").style.width=
(nextLv?Math.min(100,Math.round((totalPlayed-levels[li][0])/(nextLv[0]-levels[li][0])*100)):100)+"%";
document.getElementById("shelf-progress-label").textContent=
done===drop.length?"Today's drop complete — all "+drop.length+" played 🎉":
done+" of today's drop played";
document.getElementById("shelf-progress").style.width=(done/drop.length*100)+"%";
document.getElementById("shelf-checks").innerHTML=drop.map(function(g){
var ok=played.indexOf(g.slug)>-1;
return '<a class="check'+(ok?" done":"")+'" href="__BASE__/games/'+g.slug+'/">'+(ok?"✓ ":"○ ")+g.name+"</a>";}).join("");
var badges=ppBadges();
document.getElementById("shelf-badges").innerHTML=badges.map(function(b){
return '<span class="badge'+(b.earned?" earned":"")+'" title="'+b.hint+'">'+b.icon+" "+b.label+(b.earned?" ✓":"")+"</span>";}).join("");
var nextBadge=badges.filter(function(b){return !b.earned;})[0];
document.getElementById("shelf-next-badge").textContent=nextBadge?
"Next badge: "+nextBadge.icon+" "+nextBadge.label+" — "+nextBadge.hint.toLowerCase()+".":
"Every badge earned — daily games royalty 👑";
var grid=drop.map(function(g){return (played.indexOf(g.slug)>-1?"🟩":"⬜")+" "+g.name;}).join("\\n");
var streakText="🔥 "+ppStreak()+"-day streak on Playpost — "+done+"/"+drop.length+" of today's daily games played:\\n"+grid;
var sh2=ppShareText(streakText,"__BASE__/today/");
document.getElementById("shelf-share").innerHTML='<a href="'+sh2.wa+'" rel="noopener noreferrer">Share my streak on WhatsApp</a>'+
'<a href="'+sh2.x+'" rel="noopener noreferrer">Share on X</a>'+
'<button type="button" data-copy="'+streakText.replace(/"/g,"&quot;")+' __BASE__/today/" onclick="copyShare(this)">Copy streak</button>';
var dropText="Today's 5 free daily games on Playpost:\\n"+drop.map(function(g){return "▶ "+g.name;}).join("\\n")+"\\nNew drops twice a day, 6 AM & 6 PM Pacific:";
var sh3=ppShareText(dropText,"__BASE__/today/");
// Share squares (2026-12-20): spoiler-free result — squares, streak, link.
var squares=drop.map(function(g){return played.indexOf(g.slug)>-1?"🟩":"⬜";}).join("");
var resultText="Playpost Daily "+done+"/"+drop.length+" "+squares+" 🔥 "+ppStreak()+"-day streak\\n"+grid+"\\nPlay today's free daily games:";
document.getElementById("drop-share").innerHTML='<a href="'+sh3.wa+'" rel="noopener noreferrer">Share today\\'s 5 on WhatsApp</a>'+
'<a href="'+sh3.x+'" rel="noopener noreferrer">Share on X</a>'+
'<button type="button" data-copy="'+resultText.replace(/"/g,"&quot;")+' __BASE__/today/" onclick="copyShare(this)">Copy result</button>'+
'<button type="button" data-copy="'+dropText.replace(/"/g,"&quot;")+' __BASE__/today/" onclick="copyShare(this)">Copy today\\'s 5</button>'+
'<button type="button" onclick="ppDropCard()">🖼️ Share card image</button>';
}
renderShelf();
// Coming back from a game (back button / tab switch) re-ticks everything
// and surfaces the next-game suggestion without a reload.
function ppRefreshHome(){renderDropStrip();renderReturnBanner();renderShelf();
if(window.__ppRenderPlaylist)window.__ppRenderPlaylist();}
window.addEventListener("pageshow",function(e){if(e.persisted)ppRefreshHome();});
document.addEventListener("visibilitychange",function(){
if(document.visibilityState==="visible")ppRefreshHome();});
function tick(){var now=new Date();var p=pacificParts(now);
var ptNow=Date.UTC(+p.year,+p.month-1,+p.day,+p.hour,+p.minute,+p.second);
var offset=ptNow-now.getTime();
var next=Date.UTC(+p.year,+p.month-1,+p.day,6,0,0);
if(ptNow>=next)next=Date.UTC(+p.year,+p.month-1,+p.day,18,0,0);
if(ptNow>=next)next=Date.UTC(+p.year,+p.month-1,+p.day+1,6,0,0);
var diff=(next-offset)-now.getTime();
var h=Math.floor(diff/36e5),m=Math.floor(diff%36e5/6e4),sec=Math.floor(diff%6e4/1e3);
["drop-countdown","drop-countdown-2","drop-countdown-3"].forEach(function(id){
var el=document.getElementById(id);if(el)el.textContent=h+"h "+m+"m "+sec+"s";});
var when=document.getElementById("next-drop-when");
if(when&&!when.textContent){var nd=new Date(now.getTime()+diff);
when.textContent=" ("+nd.toLocaleString([],{weekday:"short",hour:"numeric",minute:"2-digit"})+" your time)";}}
tick();setInterval(tick,1000);
// New this week: games added in the last 7 Pacific days, newest first.
(function(){var today=ppDayKey();var cut=new Date(today+"T12:00:00Z");cut.setUTCDate(cut.getUTCDate()-6);
var cutKey=cut.toISOString().slice(0,10);
var fresh=PP_GAMES.filter(function(g){return g.daily!==false&&g.added&&g.added>=cutKey&&g.added<=today;})
.slice().reverse();
if(!fresh.length)return;
document.getElementById("new-week").hidden=false;
document.getElementById("new-week-note").textContent=
fresh.length+" new games this week.";
document.getElementById("new-week-strip").innerHTML=fresh.slice(0,10).map(function(g){return cardHtml(g,"(max-width:640px) 39vw, 230px");}).join("");
ppMarkFavs();})();
// Play 3 quick games playlist: 3 five-minute games, saved for today.
(function(){var box=document.getElementById("playlist-checks");if(!box)return;
function pick3(){var pool=PP_GAMES.filter(function(g){return g.daily!==false&&g.minutes<=5;});
for(var i=pool.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=pool[i];pool[i]=pool[j];pool[j]=t;}
var out=[],cats={};
pool.forEach(function(g){if(out.length<3&&!cats[g.category]){cats[g.category]=1;out.push(g);}});
pool.forEach(function(g){if(out.length<3&&out.indexOf(g)===-1)out.push(g);});
return out;}
function render(slugs){var played=(ppPlayed()[ppDayKey()]||[]);
var games=slugs.map(bySlug).filter(Boolean);
var done=games.filter(function(g){return played.indexOf(g.slug)>-1;}).length;
box.innerHTML=games.map(function(g){var ok=played.indexOf(g.slug)>-1;
return '<a class="check'+(ok?" done":"")+'" href="__BASE__/games/'+g.slug+'/">'+
(ok?"✓ ":"○ ")+g.name+" · ~"+g.minutes+" min</a>";}).join("");
document.getElementById("playlist-note").textContent=
done===games.length&&games.length?"All 3 played — quick session complete 🎉 Come back tomorrow for a fresh three.":
"Your three for today: "+done+" of "+games.length+" played. They stay saved in this browser until tomorrow's drop.";}
function saved(){try{var p=JSON.parse(localStorage.getItem("pp_playlist")||"null");
if(p&&p.day===ppDayKey()&&p.slugs&&p.slugs.length)return p.slugs;}catch(e){}return null;}
var cur=saved();
if(!cur){cur=pick3().map(function(g){return g.slug;});
try{localStorage.setItem("pp_playlist",JSON.stringify({day:ppDayKey(),slugs:cur}));}catch(e){}}
render(cur);
window.__ppRenderPlaylist=function(){render(cur);};
document.getElementById("playlist-btn").addEventListener("click",function(){
cur=pick3().map(function(g){return g.slug;});
try{localStorage.setItem("pp_playlist",JSON.stringify({day:ppDayKey(),slugs:cur}));}catch(e){}
render(cur);});})();
// Trending rows: ranked by real Abacus play clicks first (most played on
// top, Dharmesh 2026-12-22); reader votes break ties, then all-time plays.
var tState={window:"48h",cache:{},all:null,votes:null,fin:{},loading:{},winCbs:{}};
var CAND=[];PP_GAMES.forEach(function(g){if(g.pick)CAND.push(g);});
for(var ci=PP_GAMES.length-1;ci>=0&&CAND.length<14;ci--){if(CAND.indexOf(PP_GAMES[ci])===-1)CAND.push(PP_GAMES[ci]);}
var TLABELS={"12h":"in 12 hours","24h":"in 24 hours","48h":"in 48 hours","7d":"in 7 days","30d":"in 30 days","all":"all time"};
function trendRowHtml(g,rank,n){
var meta=ppEsc(g.category)+(g.maker?" · by "+ppEsc(g.maker):"")+" · "+ppEsc(g.platform||g.input);
return '<div class="trend-row" data-slug="'+g.slug+'"><span class="rank-num">'+rank+'</span>'+
'<span class="t-thumbwrap"><a href="__BASE__/games/'+g.slug+'/"><img class="t-thumb" src="__BASE__/assets/thumbs-192/'+g.slug+'.webp" width="192" height="120" loading="lazy" alt="'+ppEsc(g.name)+' thumbnail"></a><a class="playpill" href="'+ppEsc(g.url)+'" target="_blank" rel="noopener noreferrer" data-play="'+g.slug+'" data-play-name="'+ppEsc(g.name)+'" aria-label="Play '+ppEsc(g.name)+'">Play ↗</a></span>'+
'<a class="main-link" href="__BASE__/games/'+g.slug+'/"><span class="t-main"><span class="t-name">'+ppEsc(g.name)+(g.ours?'<span class="spon-mini">Sponsored</span>':"")+'</span><span class="t-desc">'+ppEsc(g.description)+'</span><span class="t-meta">'+meta+'</span></span></a>'+
'<span class="plays"><b>'+(n>0?n+" play"+(n===1?"":"s"):"0 plays yet")+'</b><span>'+TLABELS[tState.window]+'</span></span>'+
'<button type="button" class="upvote" data-upvote="'+g.slug+'" aria-label="Vote">❤️ Vote <span data-upcount="'+g.slug+'">'+(tState.votes?(tState.votes[g.slug]||0):"·")+'</span></button></div>';}
function renderTrend(animate){
var counts=tState.cache[tState.window]||{};
var votes=tState.votes||{};
var pool=CAND.slice().sort(function(a,b){return ((counts[b.slug]||0)-(counts[a.slug]||0))||((votes[b.slug]||0)-(votes[a.slug]||0))||((tState.all&&tState.all[b.slug])||0)-((tState.all&&tState.all[a.slug])||0)||(b.pick-a.pick)||(b.added||"").localeCompare(a.added||"");});
var top=pool.slice(0,5),tl2=document.getElementById("trending-list");
tl2.innerHTML=top.map(function(g,i){return trendRowHtml(g,i+1,counts[g.slug]||0);}).join("");
var played=top.filter(function(g){return (counts[g.slug]||0)>0;}).length;
var note=document.getElementById("trend-note");
if(note)note.textContent="Ranked by real plays — most played first. Play counts shown "+TLABELS[tState.window]+(played?(" ("+played+" of these games were played in this window)."):".")+" Votes break ties. No fake numbers.";
if(animate){tl2.classList.remove("pp-fade");void tl2.offsetWidth;tl2.classList.add("pp-fade");}
loadUpvotes(top.map(function(g){return g.slug;}));}
/* Counts via ppAbacus paced queue (plays prio 0, votes prio 1); cb fires
   as counts land so real plays render early, then at the end. */
function fetchBatched(jobs,cb,prio){var out={},done=0;
if(!jobs.length){cb(out);return;}
jobs.forEach(function(job){ppAbacus(job.slug+job.suffix,prio).then(function(n){
out[job.slug]=(out[job.slug]||0)+n;done++;
if(n>0||done%7===0||done===jobs.length)cb(out,done===jobs.length);});});}
function daySuffixes(days){var today=ppDayKey(),keys=[];for(var k=0;k<days;k++){var d=new Date(today+"T12:00:00Z");d.setUTCDate(d.getUTCDate()-k);keys.push("-d"+d.toISOString().slice(0,10).replace(/-/g,""));}return keys;}
function hourSuffixes(n){var now=new Date(),keys=[];for(var k=0;k<n;k++){var d=new Date(now.getTime()-k*36e5);var f=new Intl.DateTimeFormat("en-CA",{timeZone:"America/Los_Angeles",year:"numeric",month:"2-digit",day:"2-digit",hour:"2-digit",hour12:false});var o={};f.formatToParts(d).forEach(function(x){o[x.type]=x.value;});keys.push("-h"+o.year+o.month+o.day+String(+o.hour%24).padStart(2,"0"));}return keys;}
/* 12h/24h: real hourly buckets, fetched only for games played in 48h
   (rest are truly 0) so a 24h click is 24 requests per played game. */
function fetchWindow(win,cb){
if(tState.fin[win]){cb(tState.cache[win],true);return;}
(tState.winCbs[win]=tState.winCbs[win]||[]).push(cb);
if(tState.loading[win])return;
tState.loading[win]=1;
function done(out,fin){tState.cache[win]=out;if(win==="all")tState.all=out;
var cbs=tState.winCbs[win]||[];if(fin){tState.fin[win]=1;tState.winCbs[win]=[];}
cbs.forEach(function(f){f(out,fin);});}
function start(){
var suffixes=win==="all"?[""]:win==="12h"?hourSuffixes(12):win==="24h"?hourSuffixes(24):daySuffixes(win==="48h"?2:win==="7d"?7:30);
var pool=CAND;
if(win==="12h"||win==="24h"){var base=(win==="12h"&&tState.fin["24h"])?tState.cache["24h"]:tState.cache["48h"];
pool=CAND.filter(function(g){return ((base&&base[g.slug])||0)>0;});}
var jobs=[];suffixes.forEach(function(suf){pool.forEach(function(g){jobs.push({slug:g.slug,suffix:suf});});});
if(!jobs.length){done({},true);return;}
fetchBatched(jobs,done,0);}
if((win==="12h"||win==="24h")&&!tState.fin["48h"]){
fetchWindow("48h",function(o,fin){if(fin)start();});return;}
start();}
document.querySelectorAll("[data-twindow]").forEach(function(b){b.addEventListener("click",function(){
document.querySelectorAll("[data-twindow]").forEach(function(x){x.classList.remove("active");});
b.classList.add("active");tState.window=b.getAttribute("data-twindow");
var note=document.getElementById("trend-note");if(note&&!tState.cache[tState.window])note.textContent="Counting real votes and plays…";
var win=tState.window;fetchWindow(win,function(){if(tState.window===win)renderTrend(true);});});});
function fetchVotes(cb){if(tState.votes){cb(tState.votes);return;}
if(tState.votesLoading){tState.votesCbs.push(cb);return;}
tState.votesLoading=true;tState.votesCbs=[cb];
CAND.forEach(function(g){ppVoteSeen[g.slug]=1;});
fetchBatched(CAND.map(function(g){return {slug:g.slug,suffix:"-up"};}),function(out,fin){
tState.votes=out;CAND.forEach(function(g){ppVoteCache[g.slug]=out[g.slug]||0;
document.querySelectorAll('[data-upcount="'+g.slug+'"]').forEach(function(el){el.textContent=out[g.slug]||0;});});
var cbs=tState.votesCbs;if(fin)tState.votesCbs=[];cbs.forEach(function(f){f(out);});},1);}
/* Plays first, votes after; no upfront all-time fetch (rate limit). */
function loadTrend(){var win=tState.window;CAND.forEach(function(g){ppVoteSeen[g.slug]=1;});
fetchWindow(win,function(){if(tState.window===win)renderTrend(false);
fetchVotes(function(){if(tState.window===win)renderTrend(false);});});}
var tl=document.getElementById("trending-list");
if(tl&&"IntersectionObserver" in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){io.disconnect();loadTrend();}});},{rootMargin:"300px"});io.observe(tl);}
else loadTrend();
}
/* Speed (2026-12-21): the 493KB catalogue data no longer blocks first paint.
   It loads on first touch/key/search, or 2.5s after load — drop strip and
   New-this-week are already in the HTML, so nothing jumps when it arrives. */
var ppDataReady=false,ppDataLoading=false;
function ppLoadData(){if(ppDataReady||ppDataLoading)return;
if(window.PP_GAMES&&window.PP_GAMES.length){ppDataReady=true;ppHomeInit();return;}
ppDataLoading=true;
var s=document.createElement("script");s.src="__BASE__/assets/games-data.js?v=__DATAV__";
s.onload=function(){ppDataReady=true;ppHomeInit();
var q=document.getElementById("pp-search");
if(q&&q.value)q.dispatchEvent(new Event("input",{bubbles:true}));};
document.head.appendChild(s);}
["pointerdown","keydown","focusin","touchstart"].forEach(function(e){
addEventListener(e,ppLoadData,{once:true,passive:true});});
addEventListener("load",function(){setTimeout(ppLoadData,2500);});
document.addEventListener("click",function(e){
if(ppDataReady||!e.target.closest)return;
var b=e.target.closest("#surprise-btn,#surprise-btn-2,#playlist-btn,[data-twindow]");
if(!b)return;e.preventDefault();e.stopPropagation();ppLoadData();
var iv=setInterval(function(){if(ppDataReady){clearInterval(iv);b.click();}},100);},true);
</script>
""".replace("__GAMES_JSON__", games_js).replace("__BASE__", BASE).replace(
    "__DATAV__", f"{len(GAMES)}-{_drop_day:%Y%m%d}")
_featured = []
for _g in picks + newest:
    if _g["slug"] not in {x["slug"] for x in _featured}:
        _featured.append(_g)
    if len(_featured) >= 24:
        break
# Google site name is taken from the subdomain ROOT homepage, not this
# /playpost/ subdirectory (Google: no subdirectory site names). The root
# https://dharmeshtal85-blip.github.io/ is the real Playpost homepage with
# the same WebSite name (Playpost Daily, matching the future playpostdaily.com
# domain; Dharmesh 2026-12-18); keep name/url/alternateName identical there and here.
ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": "Playpost Daily",
       "alternateName": ["Playpost", "Playpost Daily Games", "Playpost Game",
                         "Playpost Games", "Play Post", "playpostgame"],
       "url": "https://dharmeshtal85-blip.github.io/", "description": f"{DAILY_COUNT} free daily games in one place. Every daily game. One stop.",
       "inLanguage": "en",
       "potentialAction": {"@type": "SearchAction",
                           "target": {"@type": "EntryPoint",
                                      "urlTemplate": BASE + "/games/?q={search_term_string}"},
                           "query-input": "required name=search_term_string"},
       "publisher": {"@type": "Organization", "name": "Playpost Daily",
                     "alternateName": ["Playpost", "Playpost Game", "Play Post"], "url": BASE + "/",
                     "description": f"Playpost Daily is a free directory of {DAILY_COUNT} daily games in one place — every daily game, one stop. Listing is always free for makers.",
                     "foundingDate": "2026-12-11",
                     "logo": {"@type": "ImageObject", "url": BASE + "/icon-512.png",
                              "width": 512, "height": 512},
                     "sameAs": ["https://www.instagram.com/dharmesh.yt/",
                                "https://www.threads.com/@sherplay.gamer.free","https://x.com/DharmeshTay87","https://bsky.app/profile/playpostdaily.bsky.social","https://in.pinterest.com/playpostdaily/",
                                "https://foundplay.io/games/playpost-every-daily-game-one-stop",
                                "https://github.com/dharmeshtal85-blip/playpost"]}},
      {"@context": "https://schema.org", "@type": "ItemList", "name": "Featured daily games on Playpost Daily",
       "numberOfItems": len(_featured),
       "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": g["name"],
                            "url": f'{BASE}/games/{g["slug"]}/'} for i, g in enumerate(_featured)]},
      {"@context": "https://schema.org", "@type": "FAQPage",
       "mainEntity": [{"@type": "Question", "name": q,
                       "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
write("index.html", page(f"Playpost Daily — {DAILY_COUNT} Free Daily Games to Play Today",
      f"Play {DAILY_COUNT} free daily games today: word puzzles, geography, trivia and logic. No download or sign-up — new games drop twice a day, 6 AM & 6 PM Pacific.",
      "/", body, ld,
      extra_head=f'<link rel="preload" as="image" fetchpriority="high" imagesrcset="{BASE}/assets/thumbs-320/wordle.webp 320w, {BASE}/assets/thumbs/wordle.webp 640w" imagesizes="(max-width:760px) calc(100vw - 36px), 520px">'))

# ---- game pages ----
for gi, g in enumerate(GAMES):
    _gtags = set(g.get("tags", []))
    similar = sorted([x for x in GAMES if x["slug"] != g["slug"]],
                     key=lambda x: (-len(_gtags & set(x.get("tags", []))),
                                    0 if x["category"] == g["category"] else 1))[:4]
    next_game = GAMES[(gi + 1) % len(GAMES)]
    _issue = "https://github.com/dharmeshtal85-blip/playpost/issues/new?title=" + urllib.parse.quote(
        "Claim / correct listing: " + g["name"]) + "&body=" + urllib.parse.quote(
        "Game: " + g["name"] + "\nPlaypost page: " + BASE + "/games/" + g["slug"] + "/\n\n"
        "I am the maker / I found an error. Details:\n")
    _report = "https://github.com/dharmeshtal85-blip/playpost/issues/new?title=" + urllib.parse.quote(
        "Broken link report: " + g["name"]) + "&body=" + urllib.parse.quote(
        "Game: " + g["name"] + "\nPlaypost page: " + BASE + "/games/" + g["slug"] + "/\n"
        "Game URL: " + g["url"] + "\n\nWhat happened:\n")
    ours = '<span class="ours-label">Our game</span>' if g.get("ours") else ""
    _is_daily = g.get("daily", True)
    _lede = (f"{g['name']} is a free daily {g['category'].lower()} game you can play in about {g['minutes']} minutes, with no download. {g['description']}"
             if _is_daily else
             f"{g['name']} is a free {g['category'].lower()} game you can play online in your browser, with no download — made by {g.get('maker','its maker')}. {g['description']} Play opens the game on CrazyGames — Playpost Daily does not host or copy it.")
    _share = (f"Today's daily game: {g['name']} — {g['description']}" if _is_daily
              else f"{g['name']} by {g.get('maker','')} — {g['description']}")
    _fact_label = "New puzzle" if _is_daily else "Platform"
    _fact_value = "Every day" if _is_daily else g.get("platform", "PC browser")
    _about = (f"{g['name']} is a daily game, which means everyone gets the same puzzle and it resets once a day. It plays free in your browser — no download, and the Play button above takes you straight to the game on its own site."
              if _is_daily else
              f"{g['name']} is not a daily puzzle — it is a free action game online that you can play any time in your browser, with no download or install ({g.get('platform','Web browser')}). It is listed here with its maker, {g.get('maker','')}, named clearly; the Play button above takes you to the game on CrazyGames. Playpost Daily does not host or copy it. More like this are on our free action games online page.")
    _more_label = f"{g['category'].lower()} daily games" if _is_daily else f"{g['category'].lower()} browser games"
    b = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / <a href="{BASE}/categories/{slugify(g['category'])}/">{esc(g['category'])}</a> / {esc(g['name'])}</div>
<div class="gamehead">{thumb_img(g, "game-thumb", eager=True)}<div>
<h1>{esc(g['name'])}{ours}</h1>
<p class="lede">{esc(_lede)}</p>
<div class="chips"><span class="chip lime">{esc(g['category'])}</span><span class="chip">~{g['minutes']} min</span><span class="chip">{input_tag(g)}</span><span class="chip">{esc(g['free'])}</span></div>
{('<p class="meta">By <a href="' + BASE + '/creators/' + slugify(g['maker']) + '/" style="color:var(--lime);font-weight:700">' + esc(g['maker']) + '</a></p>') if g.get('maker') else ''}
<div class="chips">{tag_chips(g)}</div>
<a class="btn big" href="{g['url']}" rel="noopener noreferrer" data-play="{g['slug']}" data-play-name="{esc(g['name'])}">▶ Play on {esc(g['url'].split('/')[2])}</a>
<button type="button" class="upvote" data-upvote="{g['slug']}" style="margin-left:10px;vertical-align:2px" aria-label="Vote for {esc(g['name'])}">❤️ Vote <span data-upcount="{g['slug']}">·</span></button>
<div class="meta" id="playcount"></div>
<div class="ratebox"><b>Rate {esc(g['name'])}</b>
<span class="stars" role="group" aria-label="Rate {esc(g['name'])} from 1 to 5 stars">{''.join(f'<button type="button" data-star-slug="{g["slug"]}" data-star="{v}" aria-label="{v} star{"s" if v > 1 else ""}">☆</button>' for v in range(1, 6))}</span>
<span class="rate-note" id="rate-note-{g['slug']}">Loading ratings…</span></div>
{sharebar(_share, BASE + '/games/' + g['slug'] + '/')}
<div class="claimrow"><a href="{BASE}/games/{next_game['slug']}/">Next game: {esc(next_game['name'])} →</a><a href="{BASE}/makers/?game={g['slug']}">Maker? Promote this listing</a><a href="{_issue}" rel="noopener noreferrer">Claim / correct this listing</a><a href="{_report}" rel="noopener noreferrer">Report a broken link</a></div>
</div></div>
<div class="facts">
<div><b>Section</b><span>{esc(g['category'])}</span></div>
<div><b>Time to play</b><span>About {g['minutes']} minutes</span></div>
<div><b>Plays best with</b><span>{input_tag(g)}</span></div>
<div><b>Cost</b><span>{esc(g['free'])}</span></div>
{('<div><b>Maker / publisher</b><span>' + esc(g['maker']) + '</span></div>') if g.get('maker') else ''}
<div><b>{_fact_label}</b><span>{esc(_fact_value)}</span></div>
</div>
<div class="prose">
<h2>How {esc(g['name'])} works</h2>
<p>{esc(g['how'])}</p>
<p>{esc(_about)}</p>
<p>Looking for more like this? Browse all <a href="{BASE}/categories/{slugify(g['category'])}/">{esc(_more_label)}</a>, see our <a href="{BASE}/best-daily-games/">best daily games to play today</a>{' and <a href="' + BASE + '/games-like-krillion/">rare-answer games like Krillion</a>' if g['category'] == 'Rare answers' else ''}{' and <a href="' + BASE + '/games-like-wordle/">daily word games like Wordle</a>' if g['category'] == 'Word' else ''}{' and our <a href="' + BASE + '/free-action-games/">free action games online</a> shelf' if not _is_daily else ''}, or check the <a href="{BASE}/faq/">daily games FAQ</a> for reset times and free-play answers.</p>
<div class="catlinks"><a href="{BASE}/categories/{slugify(g['category'])}/">More {esc(g['category'].lower())} games</a><a href="{BASE}/best-daily-games/">Best daily games</a>{'<a href="' + BASE + '/phone-daily-games/">Phone daily games</a>' if g.get('input') != 'keyboard' else '<a href="' + BASE + '/chromebook-daily-games/">Chromebook daily games</a>'}<a href="{BASE}/collections/five-minute-games/">Five-minute games</a><a href="{BASE}/faq/">FAQ</a></div>
</div>
<script>loadUpvotes(["{g['slug']}"]);ppLoadRating("{g['slug']}");ppAbacus("{g['slug']}",1).then(function(n){{if(n>0){{document.getElementById("playcount").textContent=n+" plays via Playpost so far";}}}});</script>
<h2 class="section">More {esc(g['category'].lower())} games</h2>
<div class="grid">{''.join(card(x) for x in similar)}</div>
"""
    ld = [{"@context": "https://schema.org", "@type": "VideoGame", "name": g["name"],
          "url": g["url"], "description": _lede, "genre": g["category"],
          "gamePlatform": g.get("platform", "Web browser"), "isAccessibleForFree": True,
          "image": thumb_url(g),
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}},
          breadcrumbs([("Front page", "/"), (g["category"], f"/categories/{slugify(g['category'])}/"),
                       (g["name"], f"/games/{g['slug']}/")])]
    write(f"games/{g['slug']}/index.html",
          page(g.get("seo_title") or f"{g['name']} — Play Free {'Daily Game' if _is_daily else 'Action Game Online'} | Playpost Daily",
               g.get("seo_desc") or (f"{g['description']} Play {g['name']} free in your browser, one puzzle a day." if _is_daily
                else f"Play {g['name']} free online in your browser, no download. {g['description']} By {g.get('maker','')}, on CrazyGames — {g.get('platform','Web browser')}."),
               f"/games/{g['slug']}/", b, ld, og_image=thumb_url(g),
               keywords=g.get("seo_keywords") or (f"{g['name']}, {g['name']} daily game, daily {g['category'].lower()} game, free daily games, Playpost Daily" if _is_daily
                         else f"{g['name']}, play {g['name']} online, {g['name']} no download, {g['name']} {g.get('maker','')}, free action games online, action games in browser, Playpost Daily")))

# ---- all-games index (/games/) ----
b = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / All games</div>
<h1 class="section" style="margin-top:18px">All {len(GAMES)} games</h1>
<p class="section-note">{DAILY_COUNT} daily games plus browser Action games, free to open in your browser. Pick a section or dive straight in.</p>
<div class="catlinks">{''.join(f'<a href="{BASE}/categories/{slugify(c)}/">{esc(c)} ({sum(1 for g in GAMES if g["category"]==c)})</a>' for c in CATS)}</div>
<div class="browsebar" role="search">
<input id="browse-search" type="search" maxlength="80" placeholder="Search {len(GAMES)} games…" aria-label="Search all games" autocomplete="off">
<select id="browse-cat" aria-label="Filter by section"><option value="">All sections</option>{''.join(f'<option value="{esc(c)}">{esc(c)}</option>' for c in CATS)}</select>
<select id="browse-sort" aria-label="Sort games"><option value="catalogue">Sort: catalogue</option><option value="newest">Newest first</option><option value="quickest">Quickest first</option><option value="az">A–Z</option></select>
</div>
<div class="filterrow" id="browse-filter">
<button type="button" class="fpill active" data-bfilter="all">All games</button>
<button type="button" class="fpill" data-bfilter="phone">📱 Phone-friendly</button>
<button type="button" class="fpill" data-bfilter="keyboard">⌨️ Keyboard</button>
<button type="button" class="fpill" data-bfilter="quick2">⚡ 2 min or less</button>
<button type="button" class="fpill" data-bfilter="quick5">☕ 5 min or less</button>
<button type="button" class="fpill" data-bfilter="new">✨ New this week</button></div>
<p class="section-note" id="browse-count" role="status"></p>
<div class="grid" id="browse-grid" style="margin-top:6px">{''.join(card(g) for g in GAMES)}</div>
<p class="section-note" id="browse-empty" hidden>No games match — clear the search or pick another filter.</p>
<script>(function(){{
var grid=document.getElementById("browse-grid");if(!grid)return;
var cards=[].slice.call(grid.children);var filter="all";
var today=ppDayKey();var cut=new Date(today+"T12:00:00Z");cut.setUTCDate(cut.getUTCDate()-6);
var cutKey=cut.toISOString().slice(0,10);
function apply(){{
var q=document.getElementById("browse-search").value.trim().toLowerCase();
var cat=document.getElementById("browse-cat").value;
var sort=document.getElementById("browse-sort").value;
var shown=0;
cards.forEach(function(c){{
var ok=(!q||c.getAttribute("data-search").indexOf(q)>-1)&&
(!cat||c.getAttribute("data-category")===cat)&&
(filter==="all"||(filter==="phone"&&c.getAttribute("data-input")!=="keyboard")||
(filter==="keyboard"&&c.getAttribute("data-input")!=="phone")||
(filter==="quick2"&&+c.getAttribute("data-minutes")<=2)||
(filter==="quick5"&&+c.getAttribute("data-minutes")<=5)||
(filter==="new"&&c.getAttribute("data-added")>=cutKey&&c.getAttribute("data-added")<=today));
c.hidden=!ok;if(ok)shown++;}});
var ordered=cards.slice();
if(sort==="newest")ordered.sort(function(a,b){{return b.getAttribute("data-added").localeCompare(a.getAttribute("data-added"));}});
if(sort==="quickest")ordered.sort(function(a,b){{return (+a.getAttribute("data-minutes"))-(+b.getAttribute("data-minutes"));}});
if(sort==="az")ordered.sort(function(a,b){{return a.getAttribute("data-name").localeCompare(b.getAttribute("data-name"));}});
ordered.forEach(function(c){{grid.appendChild(c);}});
document.getElementById("browse-count").textContent=shown+" of {len(GAMES)} games shown";
document.getElementById("browse-empty").hidden=shown>0;}}
["browse-search","browse-cat","browse-sort"].forEach(function(id){{
document.getElementById(id).addEventListener("input",apply);
document.getElementById(id).addEventListener("change",apply);}});
document.querySelectorAll("[data-bfilter]").forEach(function(b){{b.addEventListener("click",function(){{
document.querySelectorAll("[data-bfilter]").forEach(function(x){{x.classList.remove("active");}});
b.classList.add("active");filter=b.getAttribute("data-bfilter");apply();}});}});
try{{var q0=new URLSearchParams(location.search).get("q");
if(q0)document.getElementById("browse-search").value=q0.slice(0,80);}}catch(e){{}}
apply();}})();</script>
"""
ld = [{"@context": "https://schema.org", "@type": "ItemList", "name": "All daily games on Playpost",
       "numberOfItems": len(GAMES),
       "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": g["name"],
                            "url": f'{BASE}/games/{g["slug"]}/'} for i, g in enumerate(GAMES)]},
      breadcrumbs([("Front page", "/"), ("All games", "/games/")])]
write("games/index.html", page(f"All {len(GAMES)} Free Games to Play Today | Playpost Daily",
      f"Play {DAILY_COUNT} free daily games today — word, geography, trivia, logic and sports — plus browser Action games. No download or Playpost sign-up.",
      "/games/", b, ld))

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
    "Arcade": "Jump, run and react — a fresh skill challenge every day.",
    "Action": "Free action games online — open-world driving, gangster missions and shooting, played in your browser with no download.",
}
for c in CATS:
    games = [g for g in GAMES if g["category"] == c]
    _cat_daily = c != "Action"
    _cat_intro = ("Every game in this section is free, plays in your browser with no download, and gives everyone the same puzzle once a day."
                  if _cat_daily else
                  "These are free action games you can play online in your browser — no download, no install, and no Playpost account. They are not daily puzzles: open one any time and play as long as you like. Each listing names its maker clearly and Play opens the game on the maker's chosen page; we do not host or copy the game. PC browser games say so on the card.")
    _cat_para = (f"Most take two to five minutes — long enough to feel like a win, short enough to fit a coffee. New {esc(c.lower())} games join the edition as makers submit them, and the newest arrivals also appear in <a href=\"{BASE}/\">Today's Drop</a> on the front page. Not sure where to start? Each game's page shows roughly how long it takes and whether it wants a keyboard or works happily on a phone. Keep a streak, compare scores with friends, and come back tomorrow for a fresh puzzle — that daily reset is the whole ritual. For the full picture, browse <a href=\"{BASE}/best-daily-games/\">the best daily games</a> or check the <a href=\"{BASE}/faq/\">daily games FAQ</a> for reset times and beginner picks."
                 if _cat_daily else
                 f"Open-world gangster games, bike driving, kart battles and multiplayer shooting games — the full shelf is also collected on our <a href=\"{BASE}/free-action-games/\">free action games online</a> page. Action games here take longer than a daily puzzle — open one when you have ten minutes for a city to explore or a match to finish. Cards say clearly whether a game wants a PC keyboard or also works on a phone, so you can pick a free browser game that fits your device. Our daily games are untouched on their own shelves: browse <a href=\"{BASE}/best-daily-games/\">the best daily games</a> for today's puzzles.")
    b = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / {esc(c)}</div>
<section class="hero"><h1>{esc(c) + ' daily games' if _cat_daily else 'Free action games online'}</h1><p>{esc(CAT_BLURB[c])}</p></section>
<div class="prose"><p>{_cat_intro} {_cat_para}</p></div>
{'<p class="section-note">Most loved first — order updates live from real plays and upvotes.</p>' if len(games) <= 24 else ''}
<div class="grid liked-grid">{''.join(card(g) for g in games)}</div>
{liked_sort_script([g['slug'] for g in games])}
<h2 class="section">Other sections</h2>
<div class="catlinks">{''.join(f'<a href="{BASE}/categories/{slugify(x)}/">{esc(x)}</a>' for x in CATS if x != c)}</div>
<h2 class="section">Keep exploring</h2>
<div class="catlinks"><a href="{BASE}/best-daily-games/">Best daily games</a><a href="{BASE}/games/">All daily games</a><a href="{BASE}/phone-daily-games/">Phone games</a><a href="{BASE}/chromebook-daily-games/">Chromebook games</a><a href="{BASE}/collections/five-minute-games/">Five-minute games</a><a href="{BASE}/faq/">Daily games FAQ</a></div>
"""
    _cat_ld = breadcrumbs([("Front page", "/"), (c, f"/categories/{slugify(c)}/")])
    if not _cat_daily:
        _cat_ld = [_cat_ld]
        _cat_ld.insert(0, {"@context": "https://schema.org", "@type": "ItemList",
                           "name": "Free action games online on Playpost Daily",
                           "numberOfItems": len(games),
                           "itemListElement": [{"@type": "ListItem", "position": i + 1,
                                                "name": g["name"],
                                                "url": f"{BASE}/games/{g['slug']}/"}
                                               for i, g in enumerate(games)]})
    write(f"categories/{slugify(c)}/index.html",
          page(f"{c} Daily Games \u2014 Free to Play | Playpost Daily" if _cat_daily
               else "Free Action Games Online \u2014 Play in Browser, No Download | Playpost Daily",
               f"{len(games)} free {c.lower()} daily games. {CAT_BLURB[c]}" if _cat_daily
               else f"Play {len(games)} free action games online in your browser \u2014 open-world gangster games, driving, kart battles and shooting games. No download, no install; Play opens each game on its maker's page.",
               f"/categories/{slugify(c)}/", b, _cat_ld,
               keywords=None if _cat_daily else
               "free action games online, action games online, play action games in browser, free browser action games, gangster games online, shooting games online, driving games online, no download games, Playpost Daily"))

# ---- SEO listicle pages ----
BY_SLUG = {g["slug"]: g for g in GAMES}
LISTICLES = [
    {
        "slug": "best-daily-games",
        "title": "Best Daily Games Today — Free, One Puzzle a Day | Playpost Daily",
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
            ("What are the most popular games people play once a day online?", "Wordle, Connections, Queens, Globle, Framed and Krillion are among the best-known once-a-day games people play online. Each gives everyone the same puzzle once a day and takes only a few minutes. Playpost Daily collects these popular picks alongside many more free daily word, trivia, logic, geography and rare-answer games."),
            ("What is the best daily game for beginners?", "Start with Wordle for words or Globle for geography — both take two minutes and explain themselves. If you want something with a twist, Milepost and Krillion reward unusual answers instead of correct ones, which makes them forgiving for beginners."),
            ("Are these daily games really free?", "Yes. Every game on this list plays free in your browser with no download. A few offer optional paid extras on their own sites, but the daily puzzle itself is free."),
            ("How long does a daily game take?", "Most take two to five minutes. That is the point of the format: one puzzle, a coffee, done until tomorrow."),
            ("When do daily games reset?", "Each game keeps its own schedule, usually midnight in its home timezone. In practice, a fresh puzzle is waiting every morning wherever you live."),
        ],
    },
    {
        "slug": "games-like-krillion",
        "title": "Games Like Krillion — Rare-Answer Daily Games | Playpost Daily",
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
        "title": "Games Like Wordle — Daily Word Games to Play Free | Playpost Daily",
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
<p>Playpost lists {DAILY_COUNT} free daily games across word, geography, logic, sports and more.</p>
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


# ---- FAQ page (real search questions) ----
faq_page = [("What are the most popular games people play once a day online?", "Wordle, Connections, Queens, Globle, Framed and Krillion are among the best-known once-a-day games people play online. Each gives everyone the same puzzle once a day and takes only a few minutes. Playpost Daily collects these popular picks alongside many more free daily word, trivia, logic, geography and rare-answer games.")] + faq
b = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / Daily games FAQ</div>
<section class="hero"><h1>Daily games FAQ</h1>
<p>Real questions people ask about daily games — reset times, free play, the best word games, and playing on a phone or Chromebook — answered plainly.</p></section>
<div class="catlinks"><a href="{BASE}/best-daily-games/">Best daily games</a><a href="{BASE}/games-like-wordle/">Games like Wordle</a><a href="{BASE}/games-like-krillion/">Games like Krillion</a><a href="{BASE}/phone-daily-games/">Phone games</a><a href="{BASE}/chromebook-daily-games/">Chromebook games</a><a href="{BASE}/collections/five-minute-games/">Five-minute games</a></div>
<h2 class="section">Questions, answered</h2>
<div class="faq">{''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faq_page)}</div>
<div class="prose">
<h2>Still deciding where to start?</h2>
<p>New players usually start with our <a href="{BASE}/best-daily-games/">best daily games to play today</a>. Word lovers should see <a href="{BASE}/games-like-wordle/">free games like Wordle</a>, rare-answer fans the <a href="{BASE}/games-like-krillion/">games like Krillion</a>, and phone players the <a href="{BASE}/phone-daily-games/">phone daily games</a> collection. Our own game, <a href="{BASE}/games/milepost/">Milepost</a>, is a free daily road trip where rarer answers drive further.</p>
</div>
<div class="feature"><div>
<h2>Browse the full edition</h2>
<p>Playpost lists {DAILY_COUNT} free daily games, with new games dropping twice a day, 6 AM & 6 PM Pacific.</p>
<a class="btn" href="{BASE}/">Browse all daily games</a>
</div></div>
"""
ld = [{"@context": "https://schema.org", "@type": "FAQPage",
       "mainEntity": [{"@type": "Question", "name": q,
                       "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq_page]},
      breadcrumbs([("Front page", "/"), ("Daily games FAQ", "/faq/")])]
write("faq/index.html", page("Daily Games FAQ — Reset Times & Best Picks | Playpost Daily",
      "Answers to real daily-game questions: what time puzzles reset, whether daily games are free, the best word games, and phone and Chromebook picks.",
      "/faq/", b, ld))

# ---- submit + about ----
cat_options = "".join(f'<option value="{esc(c)}">{esc(c)}</option>' for c in CATS)
b = f"""
<section class="hero"><h1>Submit your daily game — free</h1>
<p>Listing on Playpost Daily is <b>always free</b> — you only pay if you want a Boost to appear in sponsored spots. Fill this in, tap submit, and your game joins the <b>next drop at 6 AM or 6 PM Pacific</b> in front of people who play a puzzle every morning. No account with us, no fee.</p></section>
<div class="prose">
<h2>Submit in two minutes</h2>
<form id="submit-form" novalidate style="display:grid;gap:12px;max-width:640px">
<label>Game name *<br><input id="sf-name" type="text" required maxlength="80" placeholder="e.g. Waffle" style="width:100%;padding:12px;border-radius:12px"></label>
<label>Play link (URL) *<br><input id="sf-url" type="url" required maxlength="300" placeholder="https://yourgame.example/" style="width:100%;padding:12px;border-radius:12px"></label>
<label>Category<br><select id="sf-cat" style="width:100%;padding:12px;border-radius:12px">{cat_options}<option value="Other">Other</option></select></label>
<label>One-line description *<br><textarea id="sf-desc" required maxlength="200" rows="2" placeholder="What does the player do each day?" style="width:100%;padding:12px;border-radius:12px"></textarea></label>
<label>Minutes to play<br><input id="sf-min" type="number" min="1" max="60" placeholder="5" style="width:100%;padding:12px;border-radius:12px"></label>
<label>Phone-friendly?<br><select id="sf-phone" style="width:100%;padding:12px;border-radius:12px"><option value="Yes">Yes — works on phones</option><option value="Keyboard">Needs a keyboard</option><option value="Both">Both phone and keyboard</option></select></label>
<label>Your name / maker name (optional)<br><input id="sf-maker" type="text" maxlength="80" placeholder="For your maker page" style="width:100%;padding:12px;border-radius:12px"></label>
<label>Your email (optional, only so we can reply)<br><input id="sf-email" type="email" maxlength="254" placeholder="you@example.com" style="width:100%;padding:12px;border-radius:12px"></label>
<span class="hp"><label>Leave this empty<input type="text" id="sf-website" tabindex="-1" autocomplete="off"></label></span>
<p class="fine" id="sf-error" role="alert" hidden></p>
<button class="btn big" type="submit">Submit via GitHub — free</button>
<p class="fine">No GitHub account? <a id="sf-mailto" href="mailto:?subject=Playpost%20game%20submission" style="color:var(--lime)">Send it by email instead</a> — the form above fills the email for you.</p>
</form>
<script>
(function(){{
function val(id){{return document.getElementById(id).value.trim();}}
function bodyText(){{
var ref="";try{{ref=localStorage.getItem("pp_ref")||"";}}catch(e){{}}
return "Game name: "+val("sf-name")+"\\nPlay link: "+val("sf-url")+"\\nCategory: "+val("sf-cat")+"\\nOne-line description: "+val("sf-desc")+"\\nMinutes to play: "+(val("sf-min")||"")+"\\nPhone-friendly: "+val("sf-phone")+"\\nMaker name: "+(val("sf-maker")||"")+"\\nContact email (optional): "+(val("sf-email")||"")+(ref?"\\nReferred by (Playpost maker link): "+ref:"")+"\\n\\nI confirm this is my own game (or I have the right to submit it), it is free to play in the browser, and it gives everyone one puzzle a day.";
}}
function refreshMail(){{document.getElementById("sf-mailto").href="mailto:?subject="+encodeURIComponent("Playpost game submission: "+(val("sf-name")||"my daily game"))+"&body="+encodeURIComponent(bodyText());}}
["sf-name","sf-url","sf-cat","sf-desc","sf-min","sf-phone","sf-maker","sf-email"].forEach(function(id){{document.getElementById(id).addEventListener("input",refreshMail);}});
refreshMail();
document.getElementById("submit-form").addEventListener("submit",function(e){{
e.preventDefault();
if(document.getElementById("sf-website").value)return;
var err=document.getElementById("sf-error");
function fail(m,id){{err.hidden=false;err.textContent=m;document.getElementById(id).focus();}}
if(!val("sf-name"))return fail("Please enter your game's name.","sf-name");
if(!/^https?:\\/\\/[^\\s]+\\.[^\\s]+/.test(val("sf-url")))return fail("Please enter a valid play link starting with https://","sf-url");
if(!val("sf-desc"))return fail("Please add a one-line description.","sf-desc");
if(val("sf-email")&&!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{{2,}}$/.test(val("sf-email")))return fail("That email looks incomplete — or leave it empty.","sf-email");
err.hidden=true;
var issue="https://github.com/dharmeshtal85-blip/playpost/issues/new?title="+encodeURIComponent("New game submission: "+val("sf-name"))+"&body="+encodeURIComponent(bodyText());
window.open(issue,"_blank","noopener,noreferrer");
}});
}})();
</script>
<h2>The rules — simple</h2>
<ul>
<li><b>Free daily game:</b> one puzzle a day (or a daily set), the same for every player, free in the browser, no download.</li>
<li><b>Your own game,</b> or one you have the right to submit.</li>
<li><b>Original thumbnail:</b> we fetch your game's own original image from your site (share image / logo / icon) — we never draw a fake one. Make sure your site has a good og:image.</li>
<li><b>Next daily drop:</b> approved games are listed in the next drop (6 AM or 6 PM Pacific), with their own page, category, tags and a place in Today's Drop and the Drop Diary.</li>
<li><b>Listing is always free:</b> listing costs nothing. The only paid option is Boost — sponsored spots, always labelled Sponsored.</li>
<li>Phone-friendly is a plus; keyboard games are listed honestly as such.</li>
</ul>
<h2>What happens next</h2>
<p>We open every submitted link ourselves before listing it. If the game plays free, resets daily and works as described, it goes in — usually in the very next drop. The GitHub issue thread stays your line to us for updates, corrections, claiming your <a href="{BASE}/creators/">maker page</a>, or removal at any time. After listing, open the <a href="{BASE}/makers/">maker promotion kit</a> — badge, embed widget, ready-made posts and your referral link, so your own players bring the next ones. Sharing also earns you promotion: <b>every 3 visitors who arrive through your link earn you a $2 discount</b> — Boost for $3 instead of $5 — and each week's top sharer gets the homepage Creator Spotlight (checked by hand weekly; see the <a href="{BASE}/refer/">referral page</a>).</p>
<h2>Listing tips</h2>
<ul>
<li>Send the direct play link, not a landing page with a download wall.</li>
<li>One honest line of description beats marketing copy — say what the player actually does each day.</li>
<li>Tell us the reset time if you know it; players plan their morning around it.</li>
</ul>
</div>
"""
write("submit/index.html", page("Submit Your Daily Game — Free Listing | Playpost Daily",
      "Submit your daily game to Playpost free: fill the 2-minute form, join the next drop (6 AM or 6 PM Pacific), get your own page, maker page and badge. Listing is always free; you only pay for optional Boost promotion.",
      "/submit/", b, keywords="submit your daily game, list my game free, submit game directory, daily game submission"))

b = f"""
<section class="hero"><h1>About Playpost Daily</h1>
<p>Every daily game. One stop.</p></section>
<div class="prose">
<p>Daily games are the best habit the internet has produced in years: one puzzle, a few minutes, the same challenge for everyone, then done until tomorrow. The trouble is keeping track of them. There are hundreds now, scattered across the web, and the good ones are easy to miss.</p>
<p>Playpost Daily (Playpost for short) is a directory of {DAILY_COUNT} free daily games, organised like a morning paper — sections for word games, geography, rare-answer games, sports grids and more, with a new edition every day. We link out to each game on its own site; the games themselves belong to their makers, and Playpost is not affiliated with them.</p>
<p>Game makers: if your game is listed here and you would like the listing updated, claimed or removed, open an issue on our <a href="https://github.com/dharmeshtal85-blip/playpost/issues" rel="noopener noreferrer">GitHub page</a> and we will sort it out quickly. All game names belong to their respective owners.</p>
<h2>How Playpost Daily works</h2>
<p>Every morning the edition refreshes: Today's Drop highlights a handful of games, the trending chart shows what readers actually played, and new submissions join their sections. Each listing links straight to the maker's own site, where the game plays free in the browser. Playpost never hosts or copies a game — we are the newsstand, not the newspaper. Listings use each game's own original image, descriptions are written in our own words, and sponsored spots, when they appear, are always labelled Sponsored.</p>
<h2>Who it is for</h2>
<p>Players who want one good puzzle with their coffee instead of forty open tabs, and makers who want their daily game found by exactly those players. If that sounds like you, start with <a href="{BASE}/best-daily-games/">the best daily games</a> or read the <a href="{BASE}/faq/">FAQ</a>.</p>
<h2>Find Playpost Daily</h2>
<p>Follow Playpost Daily on <a href="https://www.instagram.com/dharmesh.yt/" rel="noopener noreferrer">Instagram</a>, <a href="https://www.threads.com/@sherplay.gamer.free" rel="noopener noreferrer">Threads</a>, <a href="https://x.com/DharmeshTay87" rel="noopener noreferrer">X</a>, <a href="https://bsky.app/profile/playpostdaily.bsky.social" rel="noopener noreferrer">Bluesky</a> and <a href="https://in.pinterest.com/playpostdaily/" rel="noopener noreferrer">Pinterest</a>, or find us on <a href="https://foundplay.io/games/playpost-every-daily-game-one-stop" rel="noopener noreferrer">Foundplay</a>.</p>
<p>Made by the Playpost Daily team, makers of <a href="https://dharmeshtal85-blip.github.io/milepost-game/" rel="noopener noreferrer">Milepost</a>, a daily rare-answer road trip game. If you make a daily game, <a href="{BASE}/submit/">list it here for free</a>.</p>
</div>
"""
write("about/index.html", page("About Playpost Daily — Every Daily Game. One Stop.",
      f"Playpost Daily is a directory of {DAILY_COUNT} free daily games, organised like a morning paper. One puzzle a day, each.",
      "/about/", b, [{"@context": "https://schema.org", "@type": "AboutPage", "name": "About Playpost Daily",
       "url": BASE + "/about/",
       "mainEntity": {"@type": "Organization", "name": "Playpost Daily",
        "alternateName": ["Playpost", "Playpost Game", "Play Post"], "url": BASE + "/",
        "description": f"Playpost Daily is a free directory of {DAILY_COUNT} daily games in one place — every daily game, one stop. Listing is always free for makers.",
        "foundingDate": "2026-12-11",
        "logo": BASE + "/icon-512.png",
        "sameAs": ["https://www.instagram.com/dharmesh.yt/",
                   "https://www.threads.com/@sherplay.gamer.free","https://x.com/DharmeshTay87","https://bsky.app/profile/playpostdaily.bsky.social","https://in.pinterest.com/playpostdaily/",
                   "https://foundplay.io/games/playpost-every-daily-game-one-stop",
                   "https://github.com/dharmeshtal85-blip/playpost"]}}]))


# ---- privacy, terms, 404 (launch checklist) ----
b = f"""
<section class="hero"><h1>Privacy policy</h1>
<p>Last updated 17 December 2026. The short version: Playpost has no accounts, we do not sell anything about you, and most of what the site remembers never leaves your browser.</p></section>
<div class="prose">
<h2>What Playpost is</h2>
<p>Playpost is a directory of free daily games. The games themselves live on their makers' own websites — when you tap Play, you leave Playpost and that game's own privacy policy applies. Playpost is not affiliated with the games it lists.</p>
<h2>Analytics and cookie consent</h2>
<p>We use Google Analytics to count visitors and see which pages people read, so we know whether the site is growing. Using Google Consent Mode, analytics cookies are <b>off by default in the European Economic Area, the UK and Switzerland</b> until you tap "Accept analytics" on the cookie banner; <b>elsewhere in the world they are on by default</b> unless you tap "Decline". Your choice is remembered on your device and overrides the regional default either way. If you decline, we still get a rough, cookieless count and nothing is stored on your device for analytics. Advertising storage is always denied — Playpost shows no ads. You can change your mind any time via "Cookie settings" in the footer. Google's own privacy policy covers how Google processes this data.</p>
<h2>Things stored in your browser</h2>
<p>Your favourites, recently played games, the last game you opened (so the homepage can suggest your next one), My Shelf streak and played-today ticks, upvotes, star ratings, your 3-game playlist and cookie choice are kept in your browser's local storage on your own device. They are never sent to us, and clearing your browser data removes them.</p>
<h2>Play, upvote and rating counters</h2>
<p>When you tap Play, upvote a game or give it a star rating, we increment a public counter for that game using the Abacus counter service. The counter records only totals — all-time plays, plays per day (used for the honest Trending 48h chart), upvotes and ratings. No name, no account, nothing that identifies you.</p>
<h2>Maker referral links</h2>
<p>Links shared by game makers may carry a <code>ref</code> tag naming their game. When you arrive through one, we increment a public counter for that game (once per browser per day, totals only — the same Abacus service as play counts) and remember the tag in your browser so a later game submission can credit the maker who invited you. It does not identify you.</p>
<h2>Newsletter</h2>
<p>The Friday Post sign-up opens your own email app with a pre-written message; nothing is submitted to a server here. If you send that email, we use your address only to send the newsletter, and you can unsubscribe any time.</p>
<h2>Submissions and contact</h2>
<p>Game submissions and maker requests (update, claim or removal of a listing) go through GitHub issues, which are public — please do not put private information in them. That is also how to reach us about anything in this policy.</p>
<h2>Children</h2>
<p>Playpost is a general-audience directory and does not knowingly collect personal information from children.</p>
<h2>Changes</h2>
<p>If this policy changes, the new version will appear on this page with a new date. See also our <a href="{BASE}/terms/">terms of use</a>.</p>
</div>
"""
write("privacy/index.html", page("Privacy Policy | Playpost Daily",
      "How Playpost handles data: no accounts, analytics cookies off by default in Europe, favourites stay in your browser, counters record totals only.",
      "/privacy/", b, breadcrumbs([("Front page", "/"), ("Privacy policy", "/privacy/")])))
b = f"""
<section class="hero"><h1>Terms of use</h1>
<p>Last updated 18 December 2026. Plain-language terms for using Playpost.</p></section>
<div class="prose">
<h2>The directory</h2>
<p>Playpost lists free daily games and links to them on their makers' own websites. We do not host, copy or control those games, and Playpost is not affiliated with them. All game names, images and trademarks belong to their respective owners; listings use each game's own original image and descriptions written in our own words.</p>
<h2>Using the site</h2>
<p>Playpost is free to use. Please do not scrape the site in a way that burdens it, misrepresent listings as your own, or use the site for anything unlawful. Scores, streaks and availability of listed games are the makers' responsibility.</p>
<h2>Makers: listings, claims and removal</h2>
<p>Listing is always free; the only paid option is Boost promotion in sponsored spots. If your game is listed and you would like the listing updated, claimed or removed, open an issue on our <a href="https://github.com/dharmeshtal85-blip/playpost/issues" rel="noopener noreferrer">GitHub page</a> and we will sort it out quickly. Sponsored placements, when they appear, are always labelled Sponsored.</p>
<h2>Badges, widgets and maker promotion</h2>
<p>Listed makers may use the Playpost badge, embed widget, share kit and referral links from the <a href="{BASE}/makers/">maker promotion kit</a> on their own sites and channels while their game is listed. Do not alter them to imply Playpost endorses, owns or guarantees your game, and do not use them for fake reviews, votes, plays or incentivised clicks. We may ask for a badge or widget to be removed if a listing is removed or the tools are misused.</p>
<h2>No warranty</h2>
<p>The site is provided "as is". We work to keep links working and descriptions accurate, but we cannot guarantee that every listed game is available, free of charge forever, or suitable for every player. Check each game's own site for its terms.</p>
<h2>Privacy</h2>
<p>How data is handled is explained in our <a href="{BASE}/privacy/">privacy policy</a> — in short: no accounts, analytics cookies off by default in Europe and on elsewhere unless you decline.</p>
<h2>Changes</h2>
<p>These terms may be updated; the current version always lives on this page with its date.</p>
</div>
"""
write("terms/index.html", page("Terms of Use | Playpost Daily",
      "Playpost terms: a free directory linking to daily games on makers' own sites, maker claim and removal via GitHub, sponsored spots always labelled.",
      "/terms/", b, breadcrumbs([("Front page", "/"), ("Terms of use", "/terms/")])))
b = f"""
<section class="hero"><h1>404 — wrong turn</h1>
<p>That page is not in today's edition. It may have moved, or the link had a typo.</p></section>
<div class="prose">
<p><a class="btn" href="{BASE}/">Back to the front page</a></p>
<p>Or try <a href="{BASE}/games/">all daily games</a>, <a href="{BASE}/tags/">browse by tag</a>, or <a href="{BASE}/best-daily-games/">the best daily games</a>.</p>
</div>
"""
write("404.html", page("Page Not Found | Playpost Daily",
      "That Playpost page could not be found. Head back to the front page for today's daily games.",
      "/404.html", b, robots="noindex,follow"))

# ---- collections, SEO lists, advertise, spotlight, DE/ES, feed ----
def list_page(path, title, desc, h1, intro, games, faq_items, why=None, keywords=None):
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
<p>Playpost lists {DAILY_COUNT} free daily games. New games drop twice a day, 6 AM & 6 PM Pacific.</p>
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
    write(path.strip("/") + "/index.html", page(title, desc, path, b, ld, keywords=keywords))
    return path

new_urls = []
five = sorted([g for g in GAMES if g["minutes"] <= 5],
              key=lambda g: (not g.get("pick"), g["minutes"]))[:15]
new_urls.append(list_page(
    "/collections/five-minute-games/",
    "Five-Minute Daily Games — Quick Puzzles, Free | Playpost Daily",
    "Daily games you can finish in five minutes or less: Wordle, Queens, Globle, Framed and more. Free in your browser, one puzzle a day.",
    "Five-minute daily games",
    ["Some mornings you have two minutes, not twenty. These daily games respect that: one puzzle, five minutes or less, done until tomorrow.",
     "Every game here is free, plays in the browser, and resets daily. Most work beautifully on a phone, so the bus stop counts as a gaming session."],
    five,
    [("What is the quickest daily game?", "Framed One Frame and Pinpoint take about a minute or two. Wordle, Queens and Globle are the classic three-minute trio."),
     ("Are five-minute games free?", "Yes — every game in this collection plays free in your browser with no download."),
     ("When do new puzzles arrive?", "Each game resets once a day on its own schedule, and Playpost's own drops of new listings land twice a day, at 6 AM and 6 PM Pacific.")]))

winter_slugs = ["advent-of-puzzles", "boreen", "strands", "waffle", "tango",
                "queens", "milepost", "framed", "metazooa", "spelling-bee", "globle"]
new_urls.append(list_page(
    "/collections/christmas-daily-games/",
    "Christmas & Winter Daily Games — December Picks | Playpost Daily",
    "Advent of Puzzles plus cozy daily games for December mornings: Christmas & winter picks from Playpost's catalogue, free in your browser, one puzzle a day.",
    "Christmas & winter daily games",
    ["One real Christmas daily game headlines this page: Advent of Puzzles, a December advent calendar with a new logic puzzle behind every door until Christmas Day. The rest are our December picks — the coziest daily games for dark mornings, hot drinks and a few quiet minutes.",
     "Slow word hunts, gentle logic, an Irish country road and a road trip across America. All free, all one puzzle a day."],
    [BY_SLUG[s] for s in winter_slugs],
    [("Are these Christmas games?", "Advent of Puzzles is — a new advent-calendar logic puzzle every day until Christmas. The rest are our honest winter collection of cozy daily games for December. Makers of more Christmas daily games can submit free and get listed here."),
     ("What makes a good winter daily game?", "Short, gentle and warm: a puzzle that pairs with coffee and does not punish a sleepy brain. Strands, Waffle and Tango are the softest starts."),
     ("Are they free?", "Yes, every pick plays free in your browser.")]))

newyear_slugs = ["wordle", "connections", "queens", "globle", "framed",
                 "tango", "waffle", "pinpoint", "boreen", "milepost"]
new_urls.append(list_page(
    "/collections/new-year-daily-games/",
    "New Year Daily Games \u2014 Start a Daily Puzzle Streak | Playpost Daily",
    "New year, one puzzle a day: five-minute daily games to start a streak that sticks \u2014 Wordle, Connections, Queens, Globle and Framed, free in your browser.",
    "New Year daily games",
    ["Pick one daily game and keep the streak alive through January. Every game here resets once a day, plays free in your browser, and takes five minutes or less \u2014 a small habit that actually sticks.",
     "Start with Wordle, the classic three-minute word streak, then add Connections and a logic game like Queens. Three puzzles, fifteen minutes, every morning."],
    [BY_SLUG[s] for s in newyear_slugs],
    [("Are these New Year games?", "Honestly, they are our best streak-friendly daily picks \u2014 no fake New Year reskins. Each one is a real daily game that resets every day, which is exactly what a January streak needs."),
     ("How long does a streak take each day?", "Five minutes or less per game. Wordle, Connections and Queens together take about ten minutes."),
     ("Are they free?", "Yes \u2014 every pick plays free in your browser, no download and no sign-up.")],
    why={"wordle": "The classic three-minute word streak \u2014 the one to start with.",
         "milepost": "Our own rare-answer road trip, for when you want a twist: name answers nobody else thought of.",
         "queens": "Pure logic, no guessing \u2014 a calm three minutes.",
         "globle": "One mystery country a day; your geography quietly improves."}))

phone_games = sorted([g for g in GAMES if g.get("input") == "both"],
                     key=lambda g: (not g.get("pick"), g["minutes"]))[:15]
new_urls.append(list_page(
    "/phone-daily-games/",
    "Best Daily Games for Phone — Free, No Download | Playpost Daily",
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
    "Daily Games for Chromebook — School-Safe Puzzles | Playpost Daily",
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
    "AI-Made Daily Games — Makers Who Disclose It | Playpost Daily",
    "Daily games whose makers openly disclose AI assistance, starting with Milepost and Krillion. Free to play, one puzzle a day.",
    "AI-made daily games",
    ["Plenty of new daily games are built with AI help — the honest ones say so. This list only includes games whose makers disclose it, and we say exactly what the AI does in each case. If we are not sure, the game stays off this page.",
     "Made a daily game with AI assistance and happy to disclose it? Submit it free and tell us how AI was used — transparency earns the listing."],
    ai_games,
    [("What counts as AI-made here?", "Only games whose makers disclose AI assistance. Milepost was built with AI help and says so; Krillion's maker discloses that a language model helps rate answers, with manual review."),
     ("Why only two games?", "Because disclosure is still rare. We would rather keep this list short and true than guess about other makers' tools."),
     ("Can I get my AI-made game listed?", "Yes — submit it free and describe how AI was used. Honest disclosure is the only requirement for this page.")],
    why={g["slug"]: g.get("ai_note", "") for g in ai_games}))

# Free action games shelf (2026-12-23, Dharmesh): tell Google plainly that
# Playpost also lists free browser action games, not only daily puzzles.
# Action games stay OUT of the daily count (daily:false in games.json).
_action_games = [g for g in GAMES if g.get("daily") is False]
new_urls.append(list_page(
    "/free-action-games/",
    "Free Action Games Online \u2014 Play in Browser, No Download | Playpost Daily",
    f"Play {len(_action_games)} free action games online in your browser: open-world gangster games, bike driving, kart battles and multiplayer shooting games. No download, no install.",
    "Free action games online",
    ["Playpost Daily is known for daily puzzles, but the Action shelf is different: free action games you can play online in your browser any time, with no download and no install. Open-world gangster cities, bike driving, kart battles with rockets, and multiplayer shooting games \u2014 pick one and play for as long as you like.",
     "Every game below is listed with its maker named clearly, and Play opens the game on the maker's chosen page (CrazyGames). Playpost does not host or copy these games. Cards say honestly whether a game wants a PC keyboard or also works on a phone, so check the label before you start. These games are not daily puzzles and are not counted in our daily-games total."],
    _action_games,
    [("Can I play these action games free online with no download?",
      "Yes. Every game on this page plays free in your web browser \u2014 nothing to download or install, and no Playpost account. Play opens the game on its maker's page."),
     ("Which free action games work on a phone?",
      "Indian Bike Driving 3D, The Mafia City Gangster Game, Blocktown Rumble, BayDay, Funny City: Gopniks and Smash Karts work on PC and phone browsers. The rest are PC browser games that want a keyboard, and their cards say so."),
     ("Are these daily games?",
      "No. Daily games give everyone one puzzle a day; these action games can be played any time, for as long as you like. They live on their own Action shelf and are not counted in the daily-games total."),
     ("Where do the games open?",
      "On CrazyGames, the page each maker chose. Playpost Daily is a directory: we list the game, name its maker, and link out \u2014 we do not host or copy the game.")],
    why={g["slug"]: g["description"] for g in _action_games},
    keywords="free action games online, action games online, play action games in browser, free browser games, gangster games online, shooting games online, driving games online, no download games, Playpost Daily"))

# High-intent SEO collections (2026-12-17 growth push). Curated and
# original; account/time claims come from catalogue fields, not guesses.
def _slugs(*slugs):
    return [BY_SLUG[s] for s in slugs if s in BY_SLUG]

new_urls.append(list_page(
    "/no-sign-up-daily-games/",
    "No Sign-Up Daily Games — Free in Your Browser | Playpost Daily",
    "Daily games you can start free in your browser with no sign-up and no download: Milepost, Clues by Sam, geography, word and logic puzzles.",
    "No sign-up daily games",
    ["Some daily games ask for an account before the fun starts. These picks are recorded in the Playpost catalogue as free with no sign-up, so you can open the game and play today's puzzle straight away.",
     "Playpost itself has no account either. Your favourites, streak and shelf stay in your own browser, and every game below resets with a fresh puzzle each day."],
    _slugs("milepost", "clues-by-sam", "globle-capitals", "satle", "wherecast",
           "geonections", "subwaydle", "minute-cryptic", "middle-word-game",
           "wordiply", "listable", "raddle", "conexo", "jumblie",
           "daily-akari", "nonodaily"),
    [("Do these games really need no account?", "They are the picks our catalogue records as free with no sign-up. A game may still offer optional extras or stats on its own site, but you should not need an account to start today's puzzle."),
     ("Is Playpost itself free without sign-up?", "Yes. Playpost has no accounts and no download; favourites and streaks are stored only in your browser."),
     ("Where can I find more quick games?", "Try the two-minute and five-minute collections, or browse today's newest daily games from the front page.")]))

new_urls.append(list_page(
    "/games-like-connections/",
    "Games Like Connections — Free Daily Grouping Puzzles | Playpost Daily",
    "Finished Connections? Play free daily grouping and find-the-link games like Conexo, Geonections, Pinpoint, Strands and themed Connections variants.",
    "Games like Connections",
    ["Connections turns sixteen words into four hidden groups. When today's board is done, these daily games scratch the same itch: grouping, linking and spotting the category everyone else missed.",
     "The list mixes close cousins, themed variants for geography, flags, football and Pokémon, and looser find-the-link puzzles. Playpost is not affiliated with The New York Times or Connections."],
    _slugs("connections", "conexo", "geonections", "flag-connections",
           "football-connections", "craft-connections", "pokennection",
           "poconnections", "connections-game", "pinpoint", "strands",
           "categories", "linkr", "filmlink"),
    [("What is the closest free game to Connections?", "Start with Conexo for a close grouping format, then try themed boards such as Geonections, Flag Connections and Football Connections."),
     ("Are these games free?", "The daily puzzle is free in the games listed here. Pinpoint is played with a LinkedIn account; several others start with no sign-up."),
     ("What if I want a different word game?", "See our games-like-Wordle list for guessing, letter-hunt and grid word puzzles.")]))

new_urls.append(list_page(
    "/games-like-worldle/",
    "Games Like Worldle — Daily Country & Map Games | Playpost Daily",
    "Games like Worldle and Globle: daily country outlines, flags, capitals, borders, satellite views and map guessing, free in your browser.",
    "Games like Worldle",
    ["Worldle gives you a country outline and a handful of guesses. These daily geography games change the clue: warmer-or-colder distance, flags, capitals, borders, routes, satellite photos and city skylines.",
     "Most take three to five minutes and work well on a phone. Start with Globle for the classic distance game, then pick a clue type you have not tried."],
    _slugs("worldle", "globle", "flagle", "travle", "statele", "tradle",
           "countryle", "globle-capitals", "satle", "wherecast",
           "geonections", "subwaydle", "geodle", "maptap",
           "border-guesser", "coastle"),
    [("What game is most like Worldle?", "Globle is the closest daily country-guessing ritual, using distance and direction instead of an outline. Flagle, Travle and Globle Capitals change the clue type."),
     ("Can I play geography daily games on my phone?", "Yes — most picks here are tap-friendly and run in the phone browser with no app to install."),
     ("Are Worldle alternatives free?", "Yes, the daily puzzle is free in every game on this page.")]))

new_urls.append(list_page(
    "/linkedin-games-alternatives/",
    "LinkedIn Games Alternatives — Queens, Tango, Zip & More | Playpost Daily",
    "Play Queens, Tango, Zip, Pinpoint, Crossclimb and other LinkedIn-style daily puzzles, plus no-sign-up logic and word alternatives.",
    "LinkedIn Games alternatives",
    ["LinkedIn turned the coffee break into a daily puzzle league: Queens, Tango, Zip, Pinpoint, Crossclimb, Mini Sudoku, Patches and Wend. The first games below are those official LinkedIn titles as listed on Playpost.",
     "After them come no-sign-up alternatives in the same spirit — logic grids, category clues, word ladders and cryptic clues — for days when you want another board without another account. Playpost is not affiliated with LinkedIn."],
    _slugs("queens", "tango", "zip", "pinpoint", "crossclimb",
           "mini-sudoku", "patches", "wend", "clues-by-sam", "daily-akari",
           "nonodaily", "shikaku-of-the-day", "minute-cryptic", "wordiply",
           "jumblie", "conexo"),
    [("Do I need LinkedIn to play these games?", "The official Queens, Tango, Zip, Pinpoint, Crossclimb, Mini Sudoku, Patches and Wend listings are played with LinkedIn. The alternatives lower down are recorded as free with no sign-up."),
     ("What is a good Queens alternative?", "Try Daily Akari, NonoDaily or Shikaku of the Day for another short logic grid, and Clues by Sam for deduction."),
     ("What is a good Pinpoint alternative?", "Conexo and the games-like-Connections list cover category and grouping clues in a daily format.")]))

_two_min = sorted([g for g in GAMES if g["minutes"] <= 2],
                  key=lambda g: (g["minutes"], g["name"]))
new_urls.append(list_page(
    "/collections/two-minute-games/",
    "2-Minute Daily Games — Quick Puzzles, Free | Playpost Daily",
    "Daily games that take about two minutes or less: Statele, Framed One Frame, Pinpoint, Minute Cryptic and more. Free, one puzzle a day.",
    "2-minute daily games",
    ["Two minutes is enough for a daily ritual. These are the shortest games in the Playpost catalogue — one small puzzle, a quick win or a near miss, and you are done until tomorrow.",
     "Times are typical completion estimates from each listing, so a hard day can run longer. Need a little more room? The five-minute collection is the next shelf up."],
    _two_min,
    [("What is the quickest daily game?", "Framed One Frame, Statele and Pinpoint are among the fastest starts. Your actual time depends on the day's puzzle."),
     ("Are 2-minute daily games free?", "Yes — every game here lists a free daily puzzle in the browser."),
     ("Where are longer quick games?", "See Playpost's five-minute daily games collection for a slightly bigger coffee-break set.")]))

new_urls.append(list_page(
    "/daily-word-games/",
    "Daily Word Games — Best Free Word Puzzles Today | Playpost Daily",
    "The best daily word games to play free today: Wordle, Connections, Strands, Spelling Bee, Squaredle and more. One fresh word puzzle a day, in your browser.",
    "Daily word games",
    ["Daily word games are the original morning ritual: one fresh puzzle, the same for everyone, finished with your coffee and argued about all day. This page is our curated best-of — sixteen picks that cover guessing, grouping, letter hunts, crosswords and cryptic clues, so there is always a board that fits your mood.",
     f"Playpost lists {cat_count('Word')} word games in its full catalogue, and the complete Word category page has every one of them. Start here if you want the proven favourites first: Wordle for the classic five-letter guess, Connections and Strands for finding hidden links, Spelling Bee and Squaredle when you want a longer letter hunt, and Minute Cryptic or Clues by Sam when one clever clue is enough."],
    _slugs("wordle", "connections", "strands", "spelling-bee", "the-mini",
           "squaredle", "minute-cryptic", "clues-by-sam", "waffle", "conexo",
           "wordiply", "jumblie", "raddle", "categories", "crossclimb", "wend"),
    [("What are the best daily word games?", "Wordle, Connections and Strands are the three most players start with. Add Spelling Bee for a longer letter hunt, The Mini for a two-minute crossword, and Squaredle when you want a bigger grid."),
     ("Are daily word games free to play?", "Yes — every game here is free to start in your browser with no download. Crossclimb and Wend are played with a LinkedIn account, and a few others offer optional extras on their own sites."),
     ("How many word games does Playpost list?", f"Playpost lists {cat_count('Word')} word games in total. This page is the curated shortlist; the full Word category page has the complete list.")]))

new_urls.append(list_page(
    "/daily-puzzle-games/",
    "Daily Puzzle Games — Best Free Puzzles Today | Playpost Daily",
    "The best daily puzzle games to play free today: Queens, Wordle, Connections, Globle, Nerdle, Milepost and more. Logic, word and geography puzzles, one a day.",
    "Daily puzzle games",
    ["Daily puzzle games turn five spare minutes into a small daily win: one fresh board, the same for everyone, and a score worth comparing. This curated list mixes the three flavours players come back for — logic grids like Queens, Tango and Zip, word classics like Wordle and Connections, and geography guessing with Globle and Worldle.",
     "Every pick here is free to start in your browser — the LinkedIn titles need a LinkedIn account — and resets with a new puzzle each day, so the ritual never repeats itself. Nerdle covers the numbers, Pinpoint and Framed test what you know from a handful of clues, Daily Akari and NonoDaily reward patient deduction, and Milepost — our own game — scores you on how rare your answers are."],
    _slugs("queens", "nerdle", "globle", "milepost", "pinpoint", "tango",
           "zip", "wordle", "connections", "strands", "mini-sudoku",
           "patches", "framed", "worldle", "daily-akari", "nonodaily"),
    [("What are the best daily puzzle games?", "Queens, Wordle and Connections are the classic daily trio. Add Globle for geography, Nerdle for numbers, and Tango or Zip for a quick logic grid."),
     ("Are daily puzzle games free?", "Yes — every game here is free to start in your browser with no download. Queens, Tango, Zip, Pinpoint, Mini Sudoku and Patches are played with a LinkedIn account."),
     ("How long does a daily puzzle take?", "Most picks here take two to five minutes. Pinpoint is one of the fastest; Daily Akari and NonoDaily are the ones to savour.")]))

# Search-term landing pages (2026-12-20, Dharmesh approved opponent tactics):
# exact phrases people search, original wording, dated FAQ, internal links.
def _cat(cat, n=16):
    return sorted([g for g in GAMES if g["category"] == cat],
                  key=lambda g: (not g.get("pick"), g["minutes"], g["name"]))[:n]
def _dated_faq(qs):
    from datetime import date as _d
    stamp = _d.today().strftime("%B %-d, %Y")
    return [(q, (f"As of {stamp}, " + a[0].lower() + a[1:]) if i == 0 else a)
            for i, (q, a) in enumerate(qs)]

new_urls.append(list_page(
    "/daily-puzzle-games-directory/",
    f"Daily Puzzle Games Directory — {DAILY_COUNT:,} Free Games | Playpost Daily",
    f"A daily puzzle games directory with {DAILY_COUNT:,} free daily games: word, geography, trivia, logic and sports puzzles, one fresh puzzle a day, no download.",
    "Daily puzzle games directory",
    [f"Playpost Daily is a directory of {DAILY_COUNT:,} free daily puzzle games — word games, geography guessing, trivia, logic grids, sports and rare-answer puzzles — each with one fresh puzzle a day, free in your browser with no download.",
     "Use this page as the front door: start with the picks below, then browse by category, tag or today's five. New games are added in drops twice a day, at 6 AM and 6 PM Pacific, and every listing links straight to the maker's own site."],
    _slugs("milepost", "wordle", "connections", "queens", "globle", "nerdle",
           "strands", "krillion", "tango", "zip", "pinpoint", "framed",
           "spelling-bee", "worldle", "immaculate-grid", "clues-by-sam"),
    _dated_faq([("What is a daily puzzle games directory?",
      f"Playpost Daily lists {DAILY_COUNT:,} free daily games in one place, grouped by category and tag, so you can find a fresh word, geography, trivia or logic puzzle in seconds instead of hunting across dozens of sites."),
     ("Are the games in this directory free?",
      "Yes — every game is free to start in your browser with no download. A few offer optional extras on their own sites, and each listing says what is free."),
     ("How often are new games added?",
      "New listings drop twice a day, at 6 AM and 6 PM Pacific. The Drop Diary and the drops archive log every addition by date."),
     ("Do I need an account?",
      "No. Playpost has no accounts; favourites and streaks stay in your own browser. Many listed games also start with no sign-up.")])))
new_urls.append(list_page(
    "/daily-word-games-hub/",
    f"Daily Word Games Hub — {cat_count('Word')} Free Word Puzzles | Playpost Daily",
    f"A daily word games hub: {cat_count('Word')} free daily word games from Wordle and Connections to Spelling Bee, Strands and Squaredle. One fresh puzzle a day.",
    "Daily word games hub",
    [f"This hub gathers Playpost Daily's {cat_count('Word')} daily word games in one place — five-letter guessing, grouping, letter hunts, crosswords, cryptic clues and word ladders — so your morning word ritual never runs dry.",
     "Start with the proven favourites below, then wander the full Word category. Every game is free in your browser and resets with a fresh puzzle each day."],
    _cat("Word"),
    _dated_faq([("How many daily word games are here?",
      f"Playpost Daily lists {cat_count('Word')} word games. This hub shows the quickest proven picks first; the Word category page has the complete list."),
     ("What word game should I play after Wordle?",
      "Connections and Strands for hidden links, Spelling Bee or Squaredle for a longer letter hunt, and Minute Cryptic when one clever clue is enough."),
     ("Are these word games free?",
      "Yes, free to start in your browser with no download. A few, like Crossclimb and Wend, are played with a LinkedIn account.")])))
new_urls.append(list_page(
    "/free-browser-daily-games/",
    "Free Browser Daily Games — No Download | Playpost Daily",
    f"Free browser daily games with no download and no install: {DAILY_COUNT:,} word, geography, trivia and logic puzzles that play right in your browser.",
    "Free browser daily games",
    ["Every game on Playpost Daily plays free in your browser — no download, no install, no app store. Open a game, play today's puzzle, close the tab. That is the whole deal, on phone, Chromebook or desktop.",
     "Below are fast, friendly starting points across word, geography, trivia and logic. Most take two to five minutes and work happily on a phone."],
    sorted([g for g in GAMES if g.get("input") == "both"],
           key=lambda g: (not g.get("pick"), g["minutes"], g["name"]))[:16],
    _dated_faq([("Do browser daily games need a download?",
      f"No. All {DAILY_COUNT:,} games listed here run in the browser. Nothing to install on phone, Chromebook or computer."),
     ("Are browser daily games really free?",
      "The daily puzzle is free in every game listed. Some makers offer optional paid extras on their own sites; each listing says what is free."),
     ("Which browser game is quickest?",
      "Two-minute picks like Pinpoint and Framed One Frame are the fastest starts; Queens, Globle and Wordle are the classic three-minute trio.")])))
new_urls.append(list_page(
    "/games-to-play-when-bored/",
    "Games to Play When Bored — Free Daily Puzzles | Playpost Daily",
    "Bored? Play a free daily game in two minutes: word, geography, trivia and logic puzzles that reset every day. No download, no sign-up needed to start.",
    "Games to play when bored",
    ["Boredom needs a small win, fast. These daily games take two to five minutes, need no download, and give you one fresh puzzle that everyone else is playing today — perfect for a queue, a commute or a coffee break.",
     f"Pick by mood: a word game to wake your brain up, a geography guess to test your map memory, or a rare-answer game where the obvious answer is the worst one. Finished one? There are {DAILY_COUNT:,} more."],
    _slugs("milepost", "queens", "globle", "wordle", "connections",
           "pinpoint", "framed", "krillion", "tango", "zip", "nerdle",
           "strands", "clues-by-sam", "worldle", "immaculate-grid", "boreen"),
    _dated_faq([("What is the best game to play when bored?",
      "Queens for a quick logic win, Globle for geography, Milepost if you want the rare-answer twist, and Connections when you want to argue with friends about categories."),
     ("How long do these games take?",
      "Most take two to five minutes. The two-minute collection is the fastest shelf on the site."),
     ("Are they free and download-free?",
      "Yes — free in your browser, nothing to install, and many start with no sign-up.")])))
new_urls.append(list_page(
    "/daily-geography-games/",
    f"Daily Geography Games — {cat_count('Geography')} Free Map Puzzles | Playpost Daily",
    f"{cat_count('Geography')} free daily geography games: guess the country, flag, capital, border or skyline. Globle, Worldle, Flagle, Travle and more, one puzzle a day.",
    "Daily geography games",
    [f"Daily geography games turn the world map into a morning ritual: guess today's country from distance clues, an outline, a flag, a capital, a border or a satellite photo. Playpost Daily lists {cat_count('Geography')} of them, all free in your browser.",
     "Start with Globle and Worldle, then change the clue type — Travle for routes, Flagle for flags, Daily Skyline for cities. Most take three to five minutes and love a phone."],
    _cat("Geography"),
    _dated_faq([("What are the best daily geography games?",
      "Globle and Worldle are the classics. Flagle, Travle and Globle Capitals change the clue; Daily Skyline tests city skylines."),
     ("How many geography daily games are listed?",
      f"{cat_count('Geography')} geography games, from country guessing to subway maps. The Geography category page has them all."),
     ("Are geography daily games free?",
      "Yes, the daily puzzle is free in every game here, with no download.")])))
new_urls.append(list_page(
    "/daily-trivia-games/",
    f"Daily Trivia Games — {cat_count('Trivia and guessing')} Free Quizzes a Day | Playpost Daily",
    f"{cat_count('Trivia and guessing')} free daily trivia games: movies, music, sports, history and general knowledge quizzes with one fresh set of questions every day.",
    "Daily trivia games",
    [f"Daily trivia games give everyone the same questions once a day — movies, music, sports, history, science and gloriously specific fandom knowledge. Playpost Daily lists {cat_count('Trivia and guessing')} trivia and guessing games, free in your browser.",
     "Below are quick starting points. Most take two to five minutes, scores compare fairly because the questions are shared, and tomorrow brings a brand-new set."],
    _cat("Trivia and guessing"),
    _dated_faq([("What daily trivia game should I start with?",
      "Pinpoint for category clues, Framed for movies, and the rare-answer games like Milepost and Krillion when you want trivia with a twist."),
     ("How many trivia daily games are listed?",
      f"{cat_count('Trivia and guessing')} trivia and guessing games, plus dedicated Movies and music, Sports and Fandom sections."),
     ("Are daily trivia games free?",
      "Yes — free to play in your browser, one fresh set of questions a day.")])))
new_urls.append(list_page(
    "/daily-sports-games/",
    f"Daily Sports Games — {cat_count('Sports')} Free Sports Puzzles | Playpost Daily",
    f"{cat_count('Sports')} free daily sports games: Immaculate Grid, player guessing, football, basketball and baseball puzzles with a fresh board every day.",
    "Daily sports games",
    [f"Daily sports games are the locker-room ritual: one fresh grid, player or scoreline to guess each day, then compare with everyone who played the same board. Playpost Daily lists {cat_count('Sports')} sports games, free in your browser.",
     "Immaculate Grid leads the shelf, with football, basketball, baseball and multi-sport guessing behind it. Most boards take three to five minutes — longer if you argue with yourself."],
    _cat("Sports"),
    _dated_faq([("What is the best daily sports game?",
      "Immaculate Grid is the classic daily sports board. Football and basketball guessing games suit fans who follow one league closely."),
     ("How many sports daily games are listed?",
      f"{cat_count('Sports')} sports games across football, basketball, baseball and more. The Sports category page has the full list."),
     ("Are daily sports games free?",
      "Yes, free in your browser with a fresh board every day and no download.")])))


# Daily crossword landing page (2026-12-23, Dharmesh: naye visitor laao).
# "daily crossword" is a high-intent search Playpost had no page for, while
# the catalogue already holds a full crossword shelf (tag: crossword).
_crosswords = sorted([g for g in GAMES if "crossword" in g.get("tags", []) and g.get("daily", True)],
                     key=lambda g: (g["minutes"], g["name"]))
new_urls.append(list_page(
    "/daily-crossword-games/",
    f"Daily Crossword Games \u2014 {len(_crosswords)} Free Crosswords Today | Playpost Daily",
    f"Play {len(_crosswords)} free daily crossword games today: mini crosswords, cryptic clues, newspaper crosswords and crossword twists. Fresh grid every day, free in your browser, no download.",
    "Daily crossword games",
    [f"A daily crossword is the oldest morning ritual in puzzling \u2014 one fresh grid, the same clues for everyone, coffee optional but recommended. Playpost Daily lists {len(_crosswords)} free daily crossword games, from two-minute minis to full newspaper grids and proper British cryptics, all free in your browser with no download.",
     "Start small with The Mini Crossword or a newspaper mini if you have three minutes, try Minute Cryptic when one clever clue is enough, and save the Guardian Cryptic and the full LA Times grid for a longer sit. Every game below resets with a fresh crossword each day and opens on its maker's own site \u2014 Playpost is the directory, not the maker."],
    _crosswords,
    _dated_faq([("Where can I play a free daily crossword?",
      f"Right here: Playpost Daily lists {len(_crosswords)} free daily crossword games \u2014 minis, cryptics and full newspaper grids \u2014 each with a fresh grid every day, free in your browser with no download."),
     ("What is the quickest daily crossword?",
      "The Mini Crossword and Minute Cryptic take about two minutes. Newspaper minis from the LA Times and Lex.Games take around three."),
     ("Are there cryptic crosswords?",
      "Yes \u2014 Minute Cryptic gives one cryptic clue a day, Parseword twists phrases cryptic-style, and the Guardian Cryptic is the full British cryptic for a longer solve."),
     ("Do I need an account to play?",
      "No Playpost account exists or is needed. Most crosswords below start free in the browser; a few makers offer optional extras on their own sites.")]),
    why={g["slug"]: g["description"] for g in _crosswords},
    keywords="daily crossword, daily crossword games, free daily crossword, crossword puzzle today, mini crossword, daily mini crossword, cryptic crossword, free crossword online, Playpost Daily"))

# advertise
reserve = ("https://github.com/dharmeshtal85-blip/playpost/issues/new"
           "?title=Reserve+a+Boost%3A+GAME+NAME"
           "&body=Game+name%3A%0APlay+link%3A%0APlan+(Boost%2FBoost+Plus%2FLaunch)%3A%0A")
_ny_badge = ('<span style="display:inline-block;background:#a855f7;color:#fff;font-weight:900;'
             'font-size:11px;padding:4px 10px;border-radius:99px;margin-bottom:8px">'
             '🎉 NEW YEAR · TILL JAN 1</span>') if NY_SALE else ""
_ny_plan_style = ' style="border:2px solid #a855f7"' if NY_SALE else ""
b = f"""
<section class="hero"><h1>Advertise on Playpost Daily</h1>
<p>Listing is always free. Boost puts your game at the top of Playpost Daily, in a sponsored spot every visitor sees first. We count every Play click honestly and report it — no fake counts, ever. Milepost, our own game, sits in the big Sponsored banner on the homepage — that is the Full Sponsor spot.</p></section>
<div class="plans">
<div class="plan"{_ny_plan_style}>{_ny_badge}<h3>Boost</h3><div class="price">$5</div><p>Your game in the sponsored spot at the <b>top of the homepage</b>, labelled Sponsored. A first taste of Playpost traffic.</p><p><a class="btn" href="https://www.paypal.com/ncp/payment/H4FX7BBWDV8N4" rel="noopener noreferrer">Boost — $5</a></p></div>
<div class="plan"><h3>Boost Plus</h3><div class="price">$15</div><p>Sponsored spots at the <b>top of the homepage</b> and your game's section page.</p><p><a class="btn" href="https://www.paypal.com/ncp/payment/QPND3R3MKHV3L" rel="noopener noreferrer">Boost Plus — $15</a></p></div>
<div class="plan" style="border:2px solid var(--lime)"><h3>Launch — Homepage Takeover</h3><div class="price">$39</div><p>The <b>big homepage top slot</b> (the first thing every visitor sees) plus a Creator Spotlight feature.</p><p><a class="btn" href="https://www.paypal.com/ncp/payment/63V5AJLCS66JS" rel="noopener noreferrer">Launch — $39</a></p></div>
<div class="plan" style="border:2px solid #c084fc"><h3>Full Sponsor — the full homepage spot</h3><div class="price">$299</div><p>Your game stays the <b>full sponsor at the top of the homepage</b> — the big Sponsored banner every visitor sees first, like Milepost above. We put your game at the top and count plays honestly; clicks are in the readers' hands, so no one can honestly guarantee them.</p><p><a class="btn" href="{reserve}" rel="noopener noreferrer">Full Sponsor — $299, reserve</a></p></div>
</div>
<div class="prose">
<h2>How it works</h2>
<ul>
<li>Your game is listed free first — <a href="{BASE}/submit/">submit it here</a>.</li>
<li>A Boost puts it at the top in sponsored spots, always labelled <b>Sponsored</b>. A play is a reader clicking Play from Playpost, and we show you the count.</li>
<li>We promise the top placement — clicks are in the readers' hands, so no one can honestly guarantee them. No fake counts, ever — our trending chart runs on the same honest counter.</li>
</ul>
<h2>Pay for your Boost</h2>
<p>Payments are live through PayPal — pay by card or PayPal, no PayPal account needed. After paying, tell us your game name through the GitHub issue below so we can switch your sponsored spot on. Listing your game stays free either way.</p>
<p><a class="btn" href="https://www.paypal.com/ncp/payment/H4FX7BBWDV8N4" rel="noopener noreferrer">Boost — $5</a> <a class="btn" href="https://www.paypal.com/ncp/payment/QPND3R3MKHV3L" rel="noopener noreferrer">Boost Plus — $15</a> <a class="btn" href="https://www.paypal.com/ncp/payment/63V5AJLCS66JS" rel="noopener noreferrer">Launch — $39</a></p>
<p><a href="{reserve}" rel="noopener noreferrer">Paid already? Tell us your game name →</a></p>
<h2>Or earn Boost plays free by sharing</h2>
<p>Want Boost for less? Share Playpost Daily with your own players and earn a discount back. Put the <a href="{BASE}/badge/">Listed badge</a> on your site, post from the <a href="{BASE}/share-kit/">share kit</a>, or send your <a href="{BASE}/refer/">referral link</a>. Visitors arriving through your link are counted honestly, once per browser per day: <b>every 3 visitors earn you a $2 discount</b> — Boost (20 counted plays in the Sponsored rotation at the top of the homepage) for $3 instead of $5 — and the maker who brings the most visitors each week gets the homepage Creator Spotlight. We check counters by hand each week and send your discounted payment link; as with paid Boost, we promise the top placement after payment, never guaranteed clicks. Check your balance on the <a href="{BASE}/refer/">referral page</a>.</p>
</div>
"""
write("advertise/index.html", page("Advertise on Playpost Daily — Boost Your Daily Game",
      "Boost plans for daily game makers: your game at the top of Playpost Daily, in sponsored spots. Listing stays free.",
      "/advertise/", b, breadcrumbs([("Front page", "/"), ("Advertise", "/advertise/")])))
new_urls.append("/advertise/")

# spotlight
b = f"""
<section class="hero"><h1>Creator spotlight</h1>
<p>The makers behind the morning ritual — and how to join them.</p></section>
<div class="feature">{thumb_img(BY_SLUG["milepost"], "feature-thumb")}<div>
<h2>Dharmesh Talpada — Milepost</h2>
<p>Dharmesh is the maker of Milepost, the daily rare-answer road trip, and of Playpost itself. He built both around one rule: one puzzle a day, free in the browser, no download. Milepost sends rare answers further across America — past Chicago, the Grand Canyon and Route 66 — and collects a postcard stamp at every landmark you reach.</p>
<a class="btn" href="{BY_SLUG['milepost']['url']}" rel="noopener noreferrer" data-play="milepost">Play Milepost</a>
</div></div>
<div class="prose">
<h2>Get featured</h2>
<p>Every week the spotlight turns to a maker whose daily game is listed on Playpost. While Playpost grows, the spotlight is <b>free</b> — no Boost required.</p>
<ul>
<li>List your game free via the <a href="{BASE}/submit/">submit page</a>.</li>
<li>Tell us your story in the submission: who you are, why you made it, what players should know.</li>
<li>We feature one maker at a time on the homepage and this page, with a link straight to your game.</li>
</ul>
<h2>What a spotlight includes</h2>
<p>A spotlight feature puts the maker, not just the game, in front of readers: a short story about who built the game and why, a link straight to the daily puzzle, and a place on the Playpost homepage while the feature runs. Daily games live or die on habit, and readers keep habits with people they recognise — a name and a story turn a one-off click into a morning ritual. Features stay on this page afterwards, so new readers can always find the makers behind the games they love.</p>
<p>Want more reach on top? <a href="{BASE}/advertise/">Boost plans</a> put your game at the top of the homepage in sponsored spots.</p>
</div>
"""
write("spotlight/index.html", page("Creator Spotlight — Daily Game Makers | Playpost Daily",
      "Meet the makers behind the daily games on Playpost, starting with Dharmesh Talpada of Milepost. Get featured free.",
      "/spotlight/", b, breadcrumbs([("Front page", "/"), ("Creator spotlight", "/spotlight/")])))
new_urls.append("/spotlight/")

# Language homepages (DE/ES/HI/PT/FR/IT/NL/JA) — data + builder in i18n.py,
# executed in this namespace so it can use card/mcard/page/write/games_js.
exec(open(os.path.join(ROOT, "i18n.py")).read())


# ---- tag pages (/tags/, /tags/<tag>/) — itch.io-style discovery ----
tag_cloud = "".join(
    f'<a href="{BASE}/tags/{t}/">#{esc(tag_label(t))} <small>{len(tag_games(t))}</small></a>'
    for t in sorted(TAGS, key=lambda t: -len(tag_games(t))))
b = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / Tags</div>
<section class="hero"><h1>Browse daily games by tag</h1>
<p>Sections are broad; tags are flavour. Wordle-like, grid puzzles, Pokémon, five-minute fixes, phone-friendly picks — every tag is a shelf of free daily games, one puzzle a day each.</p></section>
<div class="tagcloud">{tag_cloud}</div>
<div class="prose">
<h2>How tags work on Playpost</h2>
<p>Every game on Playpost carries a handful of tags describing how it plays, not just what it is about. A sports grid is tagged sports, grid and trivia; a Pokémon guessing game is tagged Pokémon, fandom characters and guessing. Follow a tag and you get every game with that flavour across all sections.</p>
<p>Within each tag, the most loved games rise first — order updates live from real plays and upvotes sent from Playpost, with no fake counts. Prefer browsing by section instead? Head back to the <a href="{BASE}/#browse">categories</a>, see <a href="{BASE}/best-daily-games/">the best daily games</a>, or check the <a href="{BASE}/diary/">Drop Diary</a> for what is new.</p>
</div>
"""
ld = [{"@context": "https://schema.org", "@type": "ItemList", "name": "Daily game tags on Playpost",
       "numberOfItems": len(TAGS),
       "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": tag_label(t),
                            "url": f"{BASE}/tags/{t}/"}
                           for i, t in enumerate(sorted(TAGS, key=lambda t: -len(tag_games(t))))]},
      breadcrumbs([("Front page", "/"), ("Tags", "/tags/")])]
write("tags/index.html", page("Daily Games by Tag — Browse Free Puzzles | Playpost Daily",
      f"Browse {DAILY_COUNT} free daily games by tag: Wordle-like, grid puzzles, geography, Pokémon, five-minute and phone-friendly picks.",
      "/tags/", b, ld))
new_urls.append("/tags/")

for t in TAGS:
    games = tag_games(t)
    label, blurb = TAG_INFO[t]
    related = {}
    for g in games:
        for x in g.get("tags", []):
            if x != t:
                related[x] = related.get(x, 0) + 1
    related = [x for x, _ in sorted(related.items(), key=lambda kv: -kv[1])[:8]]
    b = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / <a href="{BASE}/tags/">Tags</a> / {esc(label)}</div>
<section class="hero"><h1>{esc(label)} daily games</h1>
<p>{esc(blurb)} {len(games)} free daily games carry the #{esc(label)} tag — one puzzle a day, each, in your browser.</p></section>
{'<p class="section-note">Most loved first — order updates live from real plays and upvotes.</p>' if len(games) <= 24 else ''}
<div class="grid liked-grid">{''.join(card(g) for g in games)}</div>
{liked_sort_script([g['slug'] for g in games])}
<h2 class="section">Related tags</h2>
<div class="tagcloud">{''.join(f'<a href="{BASE}/tags/{x}/">#{esc(tag_label(x))} <small>{len(tag_games(x))}</small></a>' for x in related)}</div>
<div class="prose">
<h2>More ways to browse</h2>
<p>See <a href="{BASE}/tags/">all tags</a>, browse the <a href="{BASE}/#browse">sections</a>, read the <a href="{BASE}/diary/">Drop Diary</a> for the newest listings, or start from <a href="{BASE}/best-daily-games/">the best daily games to play today</a>.</p>
</div>
"""
    ld = [{"@context": "https://schema.org", "@type": "ItemList",
           "name": f"{label} daily games on Playpost", "numberOfItems": len(games),
           "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": g["name"],
                                "url": f"{BASE}/games/{g['slug']}/"}
                               for i, g in enumerate(games)]},
          breadcrumbs([("Front page", "/"), ("Tags", "/tags/"), (label, f"/tags/{t}/")])]
    title = f"{label} Daily Games by Tag — Free | Playpost Daily"
    if len(title) > 60:
        title = f"{label} Daily Games | Playpost Daily"
    write(f"tags/{t}/index.html",
          page(title, f"{len(games)} free {label.lower()} daily games. {blurb}",
               f"/tags/{t}/", b, ld, og_image=thumb_url(games[0])))
    new_urls.append(f"/tags/{t}/")

# ---- Drop Diary (/diary/) — devlog-style dated log of every drop ----
# Honest launch-day split: 61 games at launch on 2026-12-11, 10 more added
# later the same day (commit be45e53). Future drops group by added date.
LAUNCH_EXTRA = ["quordle", "murdle", "songless", "weddle", "squirdle",
                "cinenerdle", "wikitrivia", "geogrid", "who-are-ya", "scrandle"]
def diary_entries():
    by_date = {}
    for g in GAMES:
        if g.get("daily", True):
            by_date.setdefault(g.get("added", ""), []).append(g)
    entries = []  # (date, anchor, heading, note, games) newest first
    for d in sorted(by_date, reverse=True):
        games = by_date[d]
        if d == "2026-12-11":
            extra = [g for g in games if g["slug"] in LAUNCH_EXTRA]
            launch = [g for g in games if g["slug"] not in LAUNCH_EXTRA]
            if extra:
                entries.append((d, "2026-12-11-more", "Launch day, later — 10 more games",
                                "Ten more daily games joined the edition on launch day itself, "
                                "from Quordle's four boards to Scrandle's stadium snacks.", extra))
            entries.append((d, "2026-12-11-launch", f"Launch day — {len(launch)} games",
                            "Playpost opened its doors with a full edition: word puzzles, geography, "
                            "rare-answer games, sports grids, fandom guessing and our own Milepost, "
                            "featured as the sponsored house game.", launch))
        else:
            names = ", ".join(g["name"] for g in games)
            entries.append((d, d, f"{len(games)} new daily game{'s' if len(games) != 1 else ''}",
                            f"Added in the daily drop: {names}.", games))
    return entries
DIARY = diary_entries()
def diary_date_label(d):
    from datetime import datetime as _dt
    try:
        return _dt.fromisoformat(d).strftime("%A, %B %-d, %Y")
    except Exception:
        return d
entries_html = ""
for d, anchor, heading, note, games in DIARY:
    entries_html += f"""
<article class="diary-entry" id="{anchor}">
<div class="when">{esc(diary_date_label(d))} · Drop Diary</div>
<h2>{esc(heading)}</h2>
<p>{esc(note)}</p>
<div class="grid">{''.join(card(g) for g in games)}</div>
</article>"""
b = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / Drop Diary</div>
<section class="hero"><h1>The Drop Diary</h1>
<p>Every Playpost drop, logged by date. New games land twice a day, 6 AM & 6 PM Pacific — this page is the record, newest first. Follow it by <a href="{BASE}/diary/feed.xml" style="color:var(--lime)">RSS</a> and never miss a drop.</p></section>
<div class="catlinks"><a href="{BASE}/tags/">Browse by tag</a><a href="{BASE}/games/">All daily games</a><a href="{BASE}/best-daily-games/">Best daily games</a><a href="{BASE}/faq/">Daily games FAQ</a></div>
{entries_html}
<div class="feature"><div>
<h2>Made a daily game?</h2>
<p>List it free and it will appear here in the next drop, in front of people who play a puzzle every morning.</p>
<a class="btn" href="{BASE}/submit/">Submit your game</a>
</div></div>
"""
ld = [{"@context": "https://schema.org", "@type": "Blog", "name": "The Drop Diary — Playpost",
       "url": BASE + "/diary/",
       "description": "Every Playpost daily drop logged by date, newest first.",
       "blogPost": [{"@type": "BlogPosting", "headline": heading,
                     "datePublished": d, "url": f"{BASE}/diary/#{anchor}"}
                    for d, anchor, heading, note, games in DIARY]},
      breadcrumbs([("Front page", "/"), ("Drop Diary", "/diary/")])]
write("diary/index.html", page("Drop Diary — New Daily Games by Date | Playpost Daily",
      "The Playpost Drop Diary: every daily drop of new free daily games, logged by date, newest first. New games land twice a day, 6 AM & 6 PM Pacific.",
      "/diary/", b, ld))
new_urls.append("/diary/")

# ---- Drop archive (/drops/, /drops/<date>/) — dated SEO pages (2026-12-20) ----
# One page per 'added' date in games.json; future drops auto-create pages.
_by_added = {}
for _g in GAMES:
    if _g.get("added") and _g.get("daily", True):
        _by_added.setdefault(_g["added"], []).append(_g)
_drop_dates = sorted(_by_added, reverse=True)
_drop_links = "".join(
    f'<a href="{BASE}/drops/{d}/">{esc(diary_date_label(d))} <small>{len(_by_added[d])} games</small></a>'
    for d in _drop_dates)
b = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / Drops</div>
<section class="hero"><h1>Daily game drops, by date</h1>
<p>Every Playpost Daily drop has its own page: the new free daily games added that day, newest first. Drops land twice a day, 6 AM &amp; 6 PM Pacific. The <a href="{BASE}/diary/" style="color:var(--lime)">Drop Diary</a> tells the story; this archive is the shelf.</p></section>
<div class="tagcloud">{_drop_links}</div>
<div class="prose">
<h2>How drops work</h2>
<p>Twice a day, approved new daily games join the catalogue — word, geography, trivia, logic, sports and rare-answer puzzles, each free in your browser with one fresh puzzle a day. Every date above opens the exact set added that day, so you can catch up on a missed morning or share a favourite drop as one link.</p>
<p>New here? Start with <a href="{BASE}/today/">today's daily games</a> or <a href="{BASE}/best-daily-games/">the best daily games</a>. Made a daily game? <a href="{BASE}/submit/">Submit it free</a> and it lands in the next drop.</p>
</div>
"""
ld = [{"@context": "https://schema.org", "@type": "ItemList",
       "name": "Playpost Daily drops by date", "numberOfItems": len(_drop_dates),
       "itemListElement": [{"@type": "ListItem", "position": i + 1,
                            "name": f"New daily games — {diary_date_label(d)}",
                            "url": f"{BASE}/drops/{d}/"}
                           for i, d in enumerate(_drop_dates)]},
      breadcrumbs([("Front page", "/"), ("Drops", "/drops/")])]
write("drops/index.html", page("Daily Game Drops by Date | Playpost Daily",
      "Every Playpost Daily drop by date: the new free daily games added each day, newest first. Drops land twice a day, 6 AM & 6 PM Pacific.",
      "/drops/", b, ld))
new_urls.append("/drops/")
for _i, _d in enumerate(_drop_dates):
    _games = _by_added[_d]
    _label = diary_date_label(_d)
    _names = ", ".join(g["name"] for g in _games[:8])
    _prev = (f'<a href="{BASE}/drops/{_drop_dates[_i+1]}/">← {esc(diary_date_label(_drop_dates[_i+1]))}</a>'
             if _i + 1 < len(_drop_dates) else "")
    _next = (f'<a href="{BASE}/drops/{_drop_dates[_i-1]}/">{esc(diary_date_label(_drop_dates[_i-1]))} →</a>'
             if _i > 0 else "")
    b = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / <a href="{BASE}/drops/">Drops</a> / {esc(_label)}</div>
<section class="hero"><h1>New daily games — {esc(_label)}</h1>
<p>{len(_games)} free daily game{'s' if len(_games) != 1 else ''} joined Playpost Daily on {esc(_label)}: {esc(_names)}{'…' if len(_games) > 8 else ''}. Each plays free in your browser with one fresh puzzle a day, no download.</p></section>
<div class="grid">{''.join(card(g) for g in _games)}</div>
<div class="catlinks">{_prev}<a href="{BASE}/drops/">All drops</a><a href="{BASE}/today/">Today's daily games</a>{_next}</div>
<div class="prose">
<h2>About this drop</h2>
<p>Playpost Daily adds new games in drops twice a day, at 6 AM and 6 PM Pacific, and logs each day here and in the <a href="{BASE}/diary/">Drop Diary</a>. Every listing links straight to the maker's own site and uses the game's own original image. Missed a day? Browse <a href="{BASE}/drops/">all drops by date</a>, or start from <a href="{BASE}/best-daily-games/">the best daily games</a>.</p>
</div>
"""
    ld = [{"@context": "https://schema.org", "@type": "ItemList",
           "name": f"New daily games — {_label}", "numberOfItems": len(_games),
           "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": g["name"],
                                "url": f"{BASE}/games/{g['slug']}/"}
                               for i, g in enumerate(_games)]},
          breadcrumbs([("Front page", "/"), ("Drops", "/drops/"), (_label, f"/drops/{_d}/")])]
    write(f"drops/{_d}/index.html",
          page(f"New Daily Games — {_label} | Playpost Daily",
               f"{len(_games)} new free daily games added on {_label}: {_names}. One fresh puzzle a day, free in your browser.",
               f"/drops/{_d}/", b, ld,
               og_image=thumb_url(_games[0]) if _games else None))
    new_urls.append(f"/drops/{_d}/")

# RSS feed (The Friday Post)
from email.utils import format_datetime
from datetime import datetime, timezone
items = ""
for d, anchor, heading, note, games in DIARY:
    dd = datetime.fromisoformat(d).replace(tzinfo=timezone.utc)
    items += (f"<item><title>Drop Diary: {esc(heading)}</title>"
              f"<link>{BASE}/diary/#{anchor}</link>"
              f"<guid>{BASE}/diary/#{anchor}</guid>"
              f"<pubDate>{format_datetime(dd)}</pubDate>"
              f"<description>{esc(note)}</description></item>")
for g in sorted(GAMES, key=lambda x: x.get("added", ""), reverse=True)[:30]:
    d = datetime.fromisoformat(g.get("added", "2026-12-11")).replace(tzinfo=timezone.utc)
    items += (f"<item><title>{esc(g['name'])} — new on Playpost</title>"
              f"<link>{BASE}/games/{g['slug']}/</link>"
              f"<guid>{BASE}/games/{g['slug']}/</guid>"
              f"<pubDate>{format_datetime(d)}</pubDate>"
              f"<description>{esc(g['description'])}</description></item>")
diary_items = ""
for d, anchor, heading, note, games in DIARY:
    dd = datetime.fromisoformat(d).replace(tzinfo=timezone.utc)
    diary_items += (f"<item><title>{esc(heading)}</title>"
                    f"<link>{BASE}/diary/#{anchor}</link>"
                    f"<guid>{BASE}/diary/#{anchor}</guid>"
                    f"<pubDate>{format_datetime(dd)}</pubDate>"
                    f"<description>{esc(note)}</description></item>")
write("diary/feed.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
      '<rss version="2.0"><channel><title>The Drop Diary — Playpost</title>'
      f"<link>{BASE}/diary/</link><description>Every Playpost drop of new daily games, by date. "
      "New games land twice a day, 6 AM &amp; 6 PM Pacific.</description>"
      f"{diary_items}</channel></rss>")
write("feed.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
      '<rss version="2.0"><channel><title>The Friday Post — Playpost</title>'
      f"<link>{BASE}/</link><description>The week's best daily games, every Friday. "
      "New games drop twice a day, 6 AM &amp; 6 PM Pacific.</description>"
      f"{items}</channel></rss>")

# ---- growth batch: shareable collections, /today/, creator pages ----
# Shareable collection (/collection/?list=slug,slug&name=...) — no backend,
# the list lives in the URL. Picker below lets anyone make their own set.
b = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / Collection</div>
<section class="hero"><h1 id="collection-title">A daily games collection</h1>
<p id="collection-note">Someone's hand-picked set of free daily games — one puzzle a day, each, in your browser. Play through the set, then make your own below and share it back.</p></section>
<div class="grid" id="collection-grid"></div>
<div class="sharebar" id="collection-share"></div>
<h2 class="section">Make your own collection</h2>
<p class="section-note">Tap the games in your morning set, name it, and share the link — WhatsApp, X or copy. No account, the list travels inside the link itself.</p>
<div class="setrow"><input type="text" id="set-name" maxlength="60" placeholder="Name your set — e.g. My morning set" aria-label="Collection name">
<span id="set-count" style="color:var(--muted);font-weight:700">0 picked</span></div>
<div class="pickgrid" id="set-picker"></div>
<div class="sharebar" id="set-share"></div>
<div class="prose">
<h2>Why a set?</h2>
<p>Daily games are a ritual, and rituals are better shared. A collection link is your whole morning line-up in one tap: the word game with coffee, the geography guess on the train, the rare-answer game you argue about. Whoever opens it sees exactly your games — no sign-up, nothing stored on a server.</p>
<p>Your favourites on the <a href="{BASE}/">front page</a> can be shared the same way with one tap. New to daily games? Start with <a href="{BASE}/today/">today's daily games</a> or <a href="{BASE}/best-daily-games/">the best daily games</a>, heart the ones you love, and your set builds itself.</p>
</div>
<script src="{BASE}/assets/games-data.js?v={len(GAMES)}"></script>
<script>
(function(){{
function bySlug(s){{for(var i=0;i<PP_GAMES.length;i++)if(PP_GAMES[i].slug===s)return PP_GAMES[i];return null;}}
function cardHtml(g){{return '<div class="card"><button type="button" class="votepill" data-upvote="'+g.slug+'" aria-label="Vote for '+ppEsc(g.name)+'">❤️ <span data-upcount="'+g.slug+'">·</span></button><div class="thumbbox"><a class="thumbwrap" href="{BASE}/games/'+g.slug+'/"><img class="thumb" src="{BASE}/assets/thumbs/'+g.slug+'.webp" width="640" height="400" loading="lazy" alt="'+ppEsc(g.name)+' — '+ppEsc(g.category.toLowerCase())+' daily game thumbnail"></a><a class="playpill" href="'+ppEsc(g.url)+'" target="_blank" rel="noopener noreferrer" data-play="'+g.slug+'" data-play-name="'+ppEsc(g.name)+'" aria-label="Play '+ppEsc(g.name)+'">Play ↗</a></div><a class="cardbody-link" href="{BASE}/games/'+g.slug+'/"><div class="cardbody"><h3>'+ppEsc(g.name)+'</h3></div></a><button type="button" class="savebtn" data-fav="'+g.slug+'" aria-label="Save '+ppEsc(g.name)+' to favourites">♡ Save</button></div>';}}
var q=new URLSearchParams(location.search);
var list=(q.get("list")||"").split(",").map(function(s){{return s.trim();}}).filter(Boolean);
var seen={{}};var games=[];
list.forEach(function(s){{var g=bySlug(s);if(g&&!seen[s]){{seen[s]=1;games.push(g);}}}});
var name=(q.get("name")||"").slice(0,60);
if(games.length){{
document.getElementById("collection-title").textContent=name||"A daily games collection";
document.title=(name?name+" — ":"")+"Daily Games Collection | Playpost Daily";
document.getElementById("collection-note").textContent=games.length+" free daily game"+(games.length>1?"s":"")+" in this set — one puzzle a day, each. Play through them, heart your favourites, then make your own set below.";
document.getElementById("collection-grid").innerHTML=games.map(cardHtml).join("");
var sh=ppShareSet(games.map(function(g){{return g.slug;}}),name);
document.getElementById("collection-share").innerHTML=
'<a href="'+sh.wa+'" rel="noopener noreferrer">Share on WhatsApp</a><a href="'+sh.x+'" rel="noopener noreferrer">Share on X</a>'+
'<button type="button" data-copy="'+sh.url+'" onclick="copyShare(this)">Copy link</button>';
}}else{{
document.getElementById("collection-title").textContent="Make a daily games collection";
document.getElementById("collection-note").textContent="Pick your morning line-up below and share it as one link. Whoever opens it sees exactly your games — free, no account.";
}}
ppMarkFavs();
var picked={{}};
games.forEach(function(g){{picked[g.slug]=1;}});
var picker=document.getElementById("set-picker");
picker.innerHTML=PP_GAMES.map(function(g){{
return '<button type="button" data-pick="'+g.slug+'" class="'+(picked[g.slug]?"on":"")+'">'+g.name+"</button>";}}).join("");
function renderSet(){{
var slugs=PP_GAMES.filter(function(g){{return picked[g.slug];}}).map(function(g){{return g.slug;}});
document.getElementById("set-count").textContent=slugs.length+" picked";
var box=document.getElementById("set-share");
if(!slugs.length){{box.innerHTML="";return;}}
var sh=ppShareSet(slugs,document.getElementById("set-name").value.trim());
box.innerHTML='<a href="'+sh.wa+'" rel="noopener noreferrer">Share my set on WhatsApp</a>'+
'<a href="'+sh.x+'" rel="noopener noreferrer">Share on X</a>'+
'<button type="button" data-copy="'+sh.url+'" onclick="copyShare(this)">Copy collection link</button>'+
'<a href="'+sh.url+'">Preview my collection →</a>';
}}
picker.addEventListener("click",function(e){{var b=e.target.closest("[data-pick]");if(!b)return;
var s=b.getAttribute("data-pick");picked[s]=!picked[s];b.classList.toggle("on",!!picked[s]);renderSet();}});
document.getElementById("set-name").addEventListener("input",renderSet);
renderSet();
}})();
</script>
"""
ld = [breadcrumbs([("Front page", "/"), ("Collection", "/collection/")])]
write("collection/index.html", page("Daily Games Collection — Make & Share Your Set | Playpost Daily",
      "Make a shareable collection of free daily games and send it as one link — WhatsApp, X or copy. No account; your set travels inside the link.",
      "/collection/", b, ld))
new_urls.append("/collection/")

# Daily games today (/today/) — dated SEO page, drop computed client-side
# with the same seed as the homepage so both always agree.
today_faq = [
    ("What daily games can I play today?",
     "Today's Drop above is five free daily games picked for today, the same five for every visitor, refreshed daily at 6 AM Pacific, with a second drop of new listings at 6 PM Pacific. Beyond the drop, every game on Playpost has a fresh puzzle today — Wordle, Connections, Queens, Globle, Krillion and dozens more, all free in your browser."),
    ("When do today's daily games reset?",
     "Playpost drops new listings twice a day, at 6 AM and 6 PM Pacific. Each listed game also resets its own puzzle on its own schedule, usually midnight in its home timezone, so a fresh puzzle is waiting every morning wherever you live."),
    ("Are today's daily games free?",
     "Yes. Every game listed on Playpost is free to play in your browser with no download. A few offer optional paid extras on their own sites, and each listing says what is free."),
    ("How long do today's puzzles take?",
     "Most daily games take two to five minutes each. Today's five-game drop is about a fifteen-minute morning ritual with coffee."),
]
b = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / Daily games today</div>
<section class="hero"><h1>Daily games today</h1>
<p><b style="color:#fff" id="today-date">Today</b> — five free daily games picked for today, the same five for everyone, plus the most loved puzzles on Playpost right now. One puzzle a day, each. No download, no sign-up.</p></section>
<div class="dropcard"><div><b style="color:#fff">Next drop in</b><br><span style="color:var(--muted);font-size:14px">New listings land twice a day, 6 AM & 6 PM Pacific; new picks every morning. Every drop is logged in the <a href="{BASE}/diary/" style="color:var(--lime)">Drop Diary</a>.</span></div><span class="countdown" id="today-countdown" style="margin-left:auto">…</span></div>
<h2 class="section">Today's five</h2>
<p class="section-note" id="today-progress">Play them from here and they tick off on your shelf.</p>
<div class="grid" id="today-grid"></div>
<div class="sharebar" id="today-share"></div>
<div class="setrow">
<button type="button" class="btn" style="margin-top:0" onclick="ppReminder()">⏰ Remind me every morning (.ics)</button>
<a class="btn ghost" style="margin-top:0" href="{BASE}/collection/">Share your own set</a>
</div>
<h2 class="section">Most loved right now</h2>
<p class="section-note">The games readers actually play and upvote most, from real Playpost counts. Start here if you only have five minutes.</p>
<div class="grid">{''.join(card(g) for g in picks[:8])}</div>
<h2 class="section">Browse today's sections</h2>
<div class="cattiles">{''.join(f'<a class="cattile" href="{BASE}/categories/{slugify(c)}/">{thumb_img(next((g for g in GAMES if g["category"] == c and g.get("pick")), next(g for g in GAMES if g["category"] == c)))}<span class="catlabel">{esc(c)}<small>{sum(1 for g in GAMES if g["category"] == c)} daily games</small></span></a>' for c in CATS)}</div>
<div class="prose">
<h2>Your daily games, every day</h2>
<p>A daily game gives everyone the same puzzle once a day, then resets. That single rule makes a two-minute puzzle into a ritual you can share: compare scores, keep a streak, argue about the answer. Playpost collects {DAILY_COUNT} of them — word puzzles, geography, rare-answer games, sports grids, movies, music and fandom guessing — and drops five fresh picks here every morning at 6 AM Pacific, plus a second drop of new listings at 6 PM Pacific.</p>
<p>Finished today's five? Browse <a href="{BASE}/best-daily-games/">the best daily games</a>, find <a href="{BASE}/games-like-wordle/">games like Wordle</a> or <a href="{BASE}/games-like-krillion/">rare-answer games like Krillion</a>, explore by <a href="{BASE}/tags/">tag</a>, or let <a href="{BASE}/">Surprise me</a> choose. Heart the games you love and they wait on your shelf tomorrow.</p>
</div>
<h2 class="section">Questions, answered</h2>
<div class="faq">{''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in today_faq)}</div>
<script src="{BASE}/assets/games-data.js?v={len(GAMES)}"></script>
<script>
(function(){{
function pacificParts(d){{var f=new Intl.DateTimeFormat("en-US",{{timeZone:"America/Los_Angeles",year:"numeric",month:"2-digit",day:"2-digit",hour:"2-digit",minute:"2-digit",second:"2-digit",hour12:false}});
var o={{}};f.formatToParts(d).forEach(function(x){{o[x.type]=x.value;}});return o;}}
function dropDate(){{var p=pacificParts(new Date());var d=new Date(Date.UTC(+p.year,+p.month-1,+p.day));
if(+p.hour<6)d.setUTCDate(d.getUTCDate()-1);return d;}}
function seedRand(seed){{return function(){{seed=(seed*1103515245+12345)%2147483648;return seed/2147483648;}};}}
function cardHtml(g){{return '<div class="card"><button type="button" class="votepill" data-upvote="'+g.slug+'" aria-label="Vote for '+ppEsc(g.name)+'">❤️ <span data-upcount="'+g.slug+'">·</span></button><div class="thumbbox"><a class="thumbwrap" href="{BASE}/games/'+g.slug+'/"><img class="thumb" src="{BASE}/assets/thumbs/'+g.slug+'.webp" width="640" height="400" loading="lazy" alt="'+ppEsc(g.name)+' — '+ppEsc(g.category.toLowerCase())+' daily game thumbnail"></a><a class="playpill" href="'+ppEsc(g.url)+'" target="_blank" rel="noopener noreferrer" data-play="'+g.slug+'" data-play-name="'+ppEsc(g.name)+'" aria-label="Play '+ppEsc(g.name)+'">Play ↗</a></div><a class="cardbody-link" href="{BASE}/games/'+g.slug+'/"><div class="cardbody"><h3>'+ppEsc(g.name)+'</h3></div></a><button type="button" class="savebtn" data-fav="'+g.slug+'" aria-label="Save '+ppEsc(g.name)+' to favourites">♡ Save</button></div>';}}
var dd=dropDate();
document.getElementById("today-date").textContent=
dd.toLocaleDateString("en-US",{{weekday:"long",month:"long",day:"numeric",year:"numeric",timeZone:"UTC"}});
var seed=dd.getUTCFullYear()*10000+(dd.getUTCMonth()+1)*100+dd.getUTCDate();
var rnd=seedRand(seed);var pool=PP_GAMES.slice();
for(var i=pool.length-1;i>0;i--){{var j=Math.floor(rnd()*(i+1));var t=pool[i];pool[i]=pool[j];pool[j]=t;}}
var drop=pool.slice(0,5);window.PP_DROP=drop;
document.getElementById("today-grid").innerHTML=drop.map(cardHtml).join("");
var played=(ppPlayed()[ppDayKey()]||[]);
var done=drop.filter(function(g){{return played.indexOf(g.slug)>-1;}}).length;
if(done)document.getElementById("today-progress").textContent=
done===drop.length?"All five played today — see you tomorrow 🎉":done+" of today's five played. Keep going.";
var grid=drop.map(function(g){{return (played.indexOf(g.slug)>-1?"🟩":"⬜")+" "+g.name;}}).join("\\n");
var dropText="Today's 5 free daily games on Playpost ("+done+"/"+drop.length+" played):\\n"+grid+"\\nNew drops twice a day, 6 AM & 6 PM Pacific:";
var sh=ppShareText(dropText,"{BASE}/today/");
document.getElementById("today-share").innerHTML='<a href="'+sh.wa+'" rel="noopener noreferrer">Share today\\'s 5 on WhatsApp</a>'+
'<a href="'+sh.x+'" rel="noopener noreferrer">Share on X</a>'+
'<button type="button" data-copy="'+dropText.replace(/"/g,"&quot;")+' {BASE}/today/" onclick="copyShare(this)">Copy today\\'s 5</button>'+
'<button type="button" onclick="ppDropCard()">🖼️ Share card image</button>';
ppMarkFavs();
function tick(){{var now=new Date();var p=pacificParts(now);
var ptNow=Date.UTC(+p.year,+p.month-1,+p.day,+p.hour,+p.minute,+p.second);
var offset=ptNow-now.getTime();
var next=Date.UTC(+p.year,+p.month-1,+p.day,6,0,0);
if(ptNow>=next)next=Date.UTC(+p.year,+p.month-1,+p.day,18,0,0);
if(ptNow>=next)next+=864e5;
var diff=(next-offset)-now.getTime();
var h=Math.floor(diff/36e5),m=Math.floor(diff%36e5/6e4),sec=Math.floor(diff%6e4/1e3);
document.getElementById("today-countdown").textContent=h+"h "+m+"m "+sec+"s";}}
tick();setInterval(tick,1000);
}})();
</script>
"""
ld = [{"@context": "https://schema.org", "@type": "ItemList",
       "name": "Daily games today on Playpost", "numberOfItems": len(GAMES),
       "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": g["name"],
                            "url": f"{BASE}/games/{g['slug']}/"}
                           for i, g in enumerate(picks[:8])]},
      {"@context": "https://schema.org", "@type": "FAQPage",
       "mainEntity": [{"@type": "Question", "name": q,
                       "acceptedAnswer": {"@type": "Answer", "text": a}}
                      for q, a in today_faq]},
      breadcrumbs([("Front page", "/"), ("Daily games today", "/today/")])]
write("today/index.html", page("Daily Games Today — Free Daily Puzzles | Playpost Daily",
      "Daily games today: five free daily puzzles picked for today, refreshed at 6 AM Pacific with a second drop at 6 PM Pacific, plus the most loved daily games right now. No download, no sign-up.",
      "/today/", b, ld,
      keywords="daily games today, free daily games, daily puzzle games, wordle today, daily games"))
new_urls.append("/today/")

# Creator pages (/creators/, /creators/<maker>/) — verified makers only.
CREATORS = {}
for g in GAMES:
    if g.get("maker"):
        CREATORS.setdefault(g["maker"], []).append(g)
creator_cards = ""
for maker in sorted(CREATORS, key=lambda m: -len(CREATORS[m])):
    games = CREATORS[maker]
    creator_cards += f"""
<div class="feature">{thumb_img(games[0], "feature-thumb")}<div>
<h2><a href="{BASE}/creators/{slugify(maker)}/" style="text-decoration:none">{esc(maker)}</a></h2>
<p>{len(games)} daily game{'s' if len(games) != 1 else ''} on Playpost: {esc(', '.join(g['name'] for g in games))}.</p>
<a class="btn ghost" href="{BASE}/creators/{slugify(maker)}/">See their games</a>
</div></div>"""
b = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / Game makers</div>
<section class="hero"><h1>The makers behind the daily games</h1>
<p>Every daily game has a maker keeping the streak alive. These are the creators and publishers we can verify from the games' own sites — more join as makers claim their listings.</p></section>
{creator_cards}
<div class="prose">
<h2>Made a daily game?</h2>
<p>List it on Playpost for free and get your own maker page here, in front of people who play a puzzle every single morning. Already listed and want your page claimed, corrected or removed? Open an issue on our <a href="https://github.com/dharmeshtal85-blip/playpost/issues" rel="noopener noreferrer">GitHub page</a>. See also the <a href="{BASE}/spotlight/">creator spotlight</a>.</p>
<p><a class="btn" href="{BASE}/submit/">Submit your game — free</a> <a class="btn ghost" href="{BASE}/makers/">Maker promotion kit</a></p>
</div>
"""
ld = [{"@context": "https://schema.org", "@type": "ItemList",
       "name": "Daily game makers on Playpost", "numberOfItems": len(CREATORS),
       "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": m,
                            "url": f"{BASE}/creators/{slugify(m)}/"}
                           for i, m in enumerate(sorted(CREATORS, key=lambda m: -len(CREATORS[m])))]},
      breadcrumbs([("Front page", "/"), ("Game makers", "/creators/")])]
write("creators/index.html", page("Daily Game Makers & Creators | Playpost Daily",
      "Meet the makers and publishers behind the free daily games on Playpost, from The New York Times and LinkedIn to indie creators.",
      "/creators/", b, ld))
new_urls.append("/creators/")
for maker, games in CREATORS.items():
    cats = sorted(set(g["category"] for g in games))
    b = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / <a href="{BASE}/creators/">Game makers</a> / {esc(maker)}</div>
<section class="hero"><h1>Daily games by {esc(maker)}</h1>
<p>{len(games)} free daily game{'s' if len(games) != 1 else ''} by {esc(maker)} on Playpost — {esc(', '.join(g['name'] for g in games))}. One puzzle a day, each, in your browser.</p></section>
<div class="grid liked-grid">{''.join(card(g) for g in games)}</div>
{liked_sort_script([g['slug'] for g in games])}
<div class="prose">
<h2>About these games</h2>
<p>{esc(maker)}'s games on Playpost span {esc(', '.join(c.lower() for c in cats))}. Each one resets daily and plays free on its own site — Playpost is a directory and is not affiliated with {esc(maker)}; listings use each game's own original image with descriptions in our own words.</p>
<p>Heart the ones you love to build your morning set, then <a href="{BASE}/collection/">share your collection</a> as one link. More makers on the <a href="{BASE}/creators/">game makers index</a>, or start from <a href="{BASE}/today/">today's daily games</a>.</p>
</div>
"""
    ld = [{"@context": "https://schema.org", "@type": "ItemList",
           "name": f"Daily games by {maker}", "numberOfItems": len(games),
           "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": g["name"],
                                "url": f"{BASE}/games/{g['slug']}/"}
                               for i, g in enumerate(games)]},
          breadcrumbs([("Front page", "/"), ("Game makers", "/creators/"),
                       (maker, f"/creators/{slugify(maker)}/")])]
    title = f"Daily Games by {maker} — Free | Playpost Daily"
    if len(title) > 60:
        title = f"Games by {maker} | Playpost Daily"
    write(f"creators/{slugify(maker)}/index.html",
          page(title, f"{len(games)} free daily games by {maker}: {', '.join(g['name'] for g in games)}. One puzzle a day, each, in your browser.",
               f"/creators/{slugify(maker)}/", b, ld, og_image=thumb_url(games[0])))
    new_urls.append(f"/creators/{slugify(maker)}/")


# ---- growth batch 4: themed bundles (/bundles/) ----
BUNDLES = [
    ("weekend-word", "Weekend Word Bundle",
     "Weekend word games bundle — 6 daily word puzzles | Playpost Daily",
     "A slow-weekend bundle of six daily word games: Wordle, Connections, Strands, Spelling Bee, Waffle and Squaredle. Free in your browser, one puzzle a day each.",
     "☕ Weekend Word Bundle",
     ["Saturday rules: no alarms, a big mug of something warm, and word games that reward lingering. This bundle starts with the two-minute classic, then stretches into hunts and grids you can savour.",
      "Play them in order for a gentle ramp — guess, group, hunt, then the long satisfying searches. Every game is free, resets daily, and takes between three and ten minutes, so the whole bundle is one lazy morning."],
     ["wordle", "connections", "waffle", "strands", "spelling-bee", "squaredle"],
     [("How long does the Weekend Word Bundle take?", "About 30 minutes all in, or split it across Saturday and Sunday — each game gives one new puzzle a day either way."),
      ("Are the bundle games free?", "Yes. Every game in the bundle plays free in your browser with no download; a few offer optional paid extras on their own sites."),
      ("Can I share this bundle?", "Yes — use the share buttons on this page to send the bundle link on WhatsApp or X, or copy it.")]),
    ("geography-tour", "Geography Tour Bundle",
     "Geography games bundle — daily map puzzles | Playpost Daily",
     "A world-tour bundle of six daily geography games: Globle, Worldle, Flagle, Tradle, Travle and GeoGrid. Free in your browser, one puzzle a day each.",
     "🌍 Geography Tour Bundle",
     ["Six stops, one planet. Start by hunting a mystery country from distance clues, recognise silhouettes and flags, then guess what a country trades, hop between neighbours, and finish on the grid where geography meets trivia.",
      "It is the bundle for people who read atlases for fun — and for anyone who wants tomorrow's small talk to include one new country. All free, all daily, about 25 minutes end to end."],
     ["globle", "worldle", "flagle", "tradle", "travle", "geogrid"],
     [("Which geography game should a beginner start with?", "Globle: the distance-and-direction clues teach you the map as you guess. Worldle's silhouettes come next."),
      ("Are the geography bundle games free?", "Yes, every game here plays free in your browser, one puzzle a day."),
      ("Do I need to know flags?", "Only for Flagle — and it teaches you as you play. The rest of the bundle is countries, trade and routes.")]),
    ("2-minute-coffee", "2-Minute Coffee Bundle",
     "2-minute daily games — coffee-break puzzles | Playpost Daily",
     "Five daily games that take about two minutes each: Framed One Frame, Pinpoint, The Mini, Statele and Costcodle. Free in your browser, perfect with coffee.",
     "⚡ 2-Minute Coffee Bundle",
     ["The kettle is on, the coffee is brewing, and you have two minutes — five times over. Each game in this bundle is a single quick puzzle: one film frame, one hidden category, one tiny crossword, one US state, one warehouse price.",
      "Play one while the coffee brews or run all five for a ten-minute break that still counts as a break. Free, daily, and phone-friendly almost across the board."],
     ["framed-one-frame", "pinpoint", "the-mini", "statele", "costcodle"],
     [("What is the quickest daily game here?", "Framed One Frame — name the film from a single frame, usually in under a minute."),
      ("Can I play the coffee bundle on my phone?", "Yes, most of these are tap-friendly; The Mini is happiest with a keyboard but works on phones too."),
      ("Are they really free?", "Yes — every game in the bundle is free in your browser with no download.")]),
]
bundle_cards = ""
for slug, name, title, desc, h1, intro, slugs, faq_items in BUNDLES:
    games = [BY_SLUG[s] for s in slugs]
    total_min = sum(g["minutes"] for g in games)
    bundle_cards += f"""
<div class="feature">{thumb_img(games[0], "feature-thumb")}<div>
<h2><a href="{BASE}/bundles/{slug}/" style="text-decoration:none">{esc(h1)}</a></h2>
<p>{esc(desc)} About {total_min} minutes for the full bundle.</p>
<a class="btn ghost" href="{BASE}/bundles/{slug}/">Open the bundle</a>
</div></div>"""
    checklist = "".join(
        f'<a class="check" data-bundle-check="{g["slug"]}" href="{BASE}/games/{g["slug"]}/">○ {esc(g["name"])} · ~{g["minutes"]} min</a>'
        for g in games)
    b = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / <a href="{BASE}/bundles/">Bundles</a> / {esc(name)}</div>
<section class="hero"><h1>{esc(h1)}</h1>
<p>{len(games)} free daily games, about {total_min} minutes all in. Play them in order, tick them off, share the bundle with a friend.</p></section>
{sharebar(f"{name} on Playpost — {len(games)} free daily games in one bundle:", BASE + "/bundles/" + slug + "/")}
<div class="prose">{''.join(f'<p>{esc(p)}</p>' for p in intro)}</div>
<section class="playlist" aria-label="Bundle checklist">
<h2>✅ Bundle checklist</h2>
<p style="color:var(--muted)" id="bundle-progress">Play each game from Playpost and it ticks itself off here for today.</p>
<div class="checks">{checklist}</div>
</section>
<div class="grid">{''.join(card(g) for g in games)}</div>
<h2 class="section">Questions, answered</h2>
<div class="faq">{''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faq_items)}</div>
<div class="feature"><div><h2>More bundles</h2>
<p>Word weekends, world tours and two-minute coffee breaks — see every Playpost bundle, or build a set of your own.</p>
<a class="btn" href="{BASE}/bundles/">All bundles</a>
<a class="btn ghost" href="{BASE}/collection/">Make your own collection</a></div></div>
<script>(function(){{var played=(ppPlayed()[ppDayKey()]||[]);var done=0;
document.querySelectorAll("[data-bundle-check]").forEach(function(a){{
if(played.indexOf(a.getAttribute("data-bundle-check"))>-1){{a.classList.add("done");
a.textContent="✓ "+a.textContent.slice(2);done++;}}}});
var total=document.querySelectorAll("[data-bundle-check]").length;
if(done)document.getElementById("bundle-progress").textContent=
done===total?"Bundle complete for today — all "+total+" played 🎉 Fresh puzzles tomorrow.":
done+" of "+total+" played today. Keep going.";}})();</script>
"""
    ld = [{"@context": "https://schema.org", "@type": "ItemList", "name": name,
           "numberOfItems": len(games),
           "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": g["name"],
                                "url": f"{BASE}/games/{g['slug']}/"}
                               for i, g in enumerate(games)]},
          {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q,
                           "acceptedAnswer": {"@type": "Answer", "text": a}}
                          for q, a in faq_items]},
          breadcrumbs([("Front page", "/"), ("Bundles", "/bundles/"), (name, f"/bundles/{slug}/")])]
    write(f"bundles/{slug}/index.html", page(title, desc, f"/bundles/{slug}/", b, ld,
                                             og_image=thumb_url(games[0])))
    new_urls.append(f"/bundles/{slug}/")

b = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / Bundles</div>
<section class="hero"><h1>Daily game bundles</h1>
<p>Hand-picked sets of free daily games for a mood and a time budget — a slow word weekend, a tour of the map, or five two-minute coffee breaks. Play a bundle in order, tick games off, share it with a friend.</p></section>
{bundle_cards}
<div class="feature">{thumb_img(BY_SLUG["strands"], "feature-thumb")}<div>
<h2><a href="{BASE}/collections/christmas-daily-games/" style="text-decoration:none">🎄 Christmas &amp; winter picks</a></h2>
<p>Our honest December collection: cozy daily games for dark mornings and hot drinks.</p>
<a class="btn ghost" href="{BASE}/collections/christmas-daily-games/">See the picks</a>
</div></div>
<div class="prose">
<h2>Why bundles?</h2>
<p>One daily game is a habit; a bundle is a session. Each bundle lines up games that belong together — same flavour, rising difficulty, a known total time — so you never waste your break deciding what to play next. Every game still resets daily on its own site and plays free in your browser; Playpost just deals the hand.</p>
<p>Prefer your own line-up? <a href="{BASE}/collection/">Make a shareable collection</a> from your favourites, check <a href="{BASE}/today/">today's five</a>, or browse <a href="{BASE}/tags/">by tag</a>.</p>
</div>
"""
ld = [{"@context": "https://schema.org", "@type": "ItemList", "name": "Daily game bundles on Playpost",
       "numberOfItems": len(BUNDLES) + 1,
       "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": name,
                            "url": f"{BASE}/bundles/{slug}/"}
                           for i, (slug, name, *_rest) in enumerate(BUNDLES)]},
      breadcrumbs([("Front page", "/"), ("Bundles", "/bundles/")])]
write("bundles/index.html", page("Daily Game Bundles — Curated Puzzle Sets | Playpost Daily",
      "Curated bundles of free daily games: a weekend word set, a geography tour and a 2-minute coffee bundle. Play in order, tick them off, share.",
      "/bundles/", b, ld))
new_urls.append("/bundles/")


# ---- maker promotion kit: hub, badge, widget, share kit, referral, press ----
exec(open(os.path.join(ROOT, "maker_kit.py")).read())

# ---- developer SEO page ----
faq_dev = [
 ("How do I submit my daily game to Playpost?", "Fill the 2-minute form on the submit page. It opens a prefilled GitHub issue (or an email if you prefer). We check the link by hand and approved games join the next drop at 6 AM or 6 PM Pacific."),
 ("Does it cost anything to list my game?", "No. Listing is always free. The only paid option is Boost — sponsored promotion, always labelled Sponsored."),
 ("What kind of games does Playpost list?", "Free browser games with one puzzle a day (or a daily set), the same for every player: word games, geography, trivia, logic, sports grids, movies, music and more."),
 ("What thumbnail will my game get?", "Your game's own original image, fetched from your site (og:image, logo or icon). We never draw or invent thumbnails, so a good share image on your site helps."),
 ("Can I claim or remove my listing?", "Yes. Open an issue on the Playpost GitHub page to claim your maker page, correct details, or have the listing removed at any time."),
]
b = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / <a href="{BASE}/submit/">Submit</a></div>
<section class="hero"><h1>Submit your daily game — get players every morning</h1>
<p>You built a daily game. Playpost puts it in front of people who play a puzzle every single morning — free listing, next daily drop, your own page and maker page.</p>
<p><a class="btn big" href="{BASE}/submit/">Submit your game — free</a></p></section>
<div class="prose">
<h2>Why list on Playpost</h2>
<ul>
<li><b>{DAILY_COUNT} daily games already listed</b> across {len(CATS)} sections and 9 languages, with new drops twice a day, 6 AM & 6 PM Pacific.</li>
<li>Your own SEO page with category, tags, play time and phone-friendliness, plus a <a href="{BASE}/creators/">maker page</a>.</li>
<li>Real play counts, upvotes and star ratings — honest numbers from zero, never faked.</li>
<li>Players keep streaks, favourites and collections here, so a good game becomes part of their morning ritual.</li>
<li>The free <a href="{BASE}/makers/">maker promotion kit</a> — personalised badge, embed widget, ready-made social posts, referral link and press kit, so your own players bring the next ones.</li>
</ul>
<h2>What we accept</h2>
<p>Free browser games with one puzzle a day, the same for everyone, made by you. Word, geography, trivia, logic, sports, movies, music, fandom — if it resets daily and plays free, it fits. Full rules are on the <a href="{BASE}/submit/">submit page</a>.</p>
<h2>Questions from developers</h2>
{''.join(f'<h3>{esc(q)}</h3><p>{esc(a)}</p>' for q, a in faq_dev)}
<p><a class="btn big" href="{BASE}/submit/">Submit your game — free</a></p>
</div>
"""
ld = [{"@context": "https://schema.org", "@type": "FAQPage",
       "mainEntity": [{"@type": "Question", "name": q,
                       "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq_dev]},
      breadcrumbs([("Front page", "/"), ("Submit your daily game", "/submit-your-daily-game/")])]
write("submit-your-daily-game/index.html", page("Submit Your Daily Game — Free Listing for Developers | Playpost Daily",
      "Developers: submit your daily game to Playpost free and reach morning puzzle players. Next drop (6 AM or 6 PM Pacific), own page, maker page and badge.",
      "/submit-your-daily-game/", b, ld,
      keywords="submit your daily game, submit game free, list my daily game, game directory submission, get players for my game"))
new_urls.append("/submit-your-daily-game/")

# ---- Launch Week page (/launch-week/): vote race for new maker games ----
# Ranking is live client-side from the SAME Abacus counters as the cards
# (votes: <slug>-up, plays: <slug>), so a vote here counts everywhere and
# the one-vote-per-browser rule (localStorage pp_upvoted) is unchanged.
# Because the ranking is live, the top-3 "Game of the Week" badge can only
# be shown on this page — a static badge on cards/game pages would go stale
# between drops, so we deliberately do not bake one in there.
def _launch_row(g, rank):
    return (f'<div class="trend-row" id="lw-{g["slug"]}" data-slug="{g["slug"]}" '
            f'data-added="{g.get("added", "")}"><span class="rank-num" data-lw-rank>{rank}</span>'
            f'<span class="t-thumbwrap"><a href="{BASE}/games/{g["slug"]}/">'
            f'<img class="t-thumb" src="{BASE}/assets/thumbs-192/{g["slug"]}.webp" width="192" height="120" loading="lazy" alt="{esc(g["name"])} thumbnail"></a>'
            f'<a class="playpill" href="{esc(g["url"])}" target="_blank" rel="noopener noreferrer" data-play="{g["slug"]}" data-play-name="{esc(g["name"])}" aria-label="Play {esc(g["name"])}">Play ↗</a></span>'
            f'<a class="main-link" href="{BASE}/games/{g["slug"]}/"><span class="t-main">'
            f'<span class="t-name">{esc(g["name"])}<span class="lw-badge" data-lw-badge hidden>🏆 Game of the Week · top 3</span></span>'
            f'<span class="t-desc">{esc(g["description"])}</span>'
            f'<span class="t-meta">{esc(g["category"])} · by {esc(g.get("maker", ""))} · listed {esc(g.get("added", ""))}</span></span></a>'
            f'<span class="plays"><b data-lw-plays>· plays</b><span>via Playpost</span></span>'
            f'<button type="button" class="upvote" data-upvote="{g["slug"]}" aria-label="Vote for {esc(g["name"])}">❤️ Vote <span data-upcount="{g["slug"]}">·</span></button>'
            f'<button type="button" class="lw-share" data-lw-share="{g["slug"]}" aria-label="Copy share link for {esc(g["name"])}">Share</button></div>')
_lw_rows = "".join(_launch_row(g, i + 1) for i, g in enumerate(LAUNCH_GAMES))
_lw_empty = "" if len(LAUNCH_GAMES) >= 5 else (
    '<p class="section-note">Only a few new maker games this week, so the race is '
    'small — the next full race builds as new games are listed. Makers: '
    f'<a href="{BASE}/submit/" style="color:var(--lime)">submit your daily game free</a> '
    'and you are in the next Launch Week automatically.</p>')
b = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / Launch Week</div>
<section class="hero"><h1>🚀 Launch Week — new games, real votes</h1>
<p>Every week the newest maker games listed on Playpost Daily race here. Play them, heart the one you love — ranked by ❤️ votes, plays break ties. The top 3 wear the 🏆 Game of the Week badge. Listing is always free; no votes or plays are ever faked or guaranteed.</p></section>
<p class="section-note" id="lw-note" role="status" style="margin-top:0">{len(LAUNCH_GAMES)} newly listed maker games from the last {LAUNCH_WINDOW} days. Counting real votes…</p>
{_lw_empty}
<div class="trend" id="lw-list">{_lw_rows}</div>
<div class="prose"><h2>How Launch Week works</h2>
<ul>
<li><b>Who is in:</b> daily games with a named maker, listed on Playpost Daily in the last {LAUNCH_WINDOW} days. New listings join automatically at the next drop (6 AM &amp; 6 PM Pacific) — makers do not need to enter or pay. Listing is always free.</li>
<li><b>How ranking works:</b> ranked by ❤️ votes — the same vote counter as the game cards, so a vote here counts everywhere on the site. One vote per browser per game. Real play counts break ties. No fake numbers, ever.</li>
<li><b>Game of the Week:</b> the current top 3 carry the badge on this page. Positions are live and can change any time someone votes — the badge follows the votes, it is not bought.</li>
<li><b>Makers:</b> tap <b>Share</b> on your row to copy your race link and post it where your players already follow you. Say it is your game, and never buy or incentivise votes — honest counts are the whole point. Want ready-made posts? Use the free <a href="{BASE}/promo-pack/">Maker Promo Pack</a>.</li>
</ul>
<p class="fine">Just listed your game? It appears here automatically once it is in a drop. Not listed yet? <a href="{BASE}/submit/">Submit it free</a> — two minutes, no fee, and next week's race is yours to win.</p></div>
<style>
.lw-badge{{display:inline-block;margin-left:8px;padding:2px 9px;border-radius:999px;background:var(--lime);color:var(--on-lime);font-size:11px;font-weight:800;vertical-align:2px;white-space:nowrap}}
.lw-badge[hidden]{{display:none}}
.lw-share{{background:var(--surface2);border:1px solid var(--line);color:var(--muted);border-radius:12px;padding:7px 10px;font-size:12.5px;font-weight:700;cursor:pointer;white-space:nowrap}}
.lw-share:hover{{border-color:var(--lime);color:var(--lime)}}
.trend-row.lw-hl{{outline:2px solid var(--lime);outline-offset:-2px;background:var(--surface2)}}
@media(max-width:640px){{.lw-share{{padding:6px 8px;font-size:11.5px}}.lw-badge{{margin-left:0;margin-top:3px}}#lw-list .plays{{display:none}}#lw-list .trend-row{{gap:8px;padding:10px}}#lw-list .upvote{{min-width:0;padding:6px 8px}}}}
</style>
<script>
(function(){{
var list=document.getElementById("lw-list"),note=document.getElementById("lw-note");
if(!list)return;
var rows=[].slice.call(list.children);
var want=new URLSearchParams(location.search).get("game");
function highlight(){{rows.forEach(function(r){{r.classList.toggle("lw-hl",!!want&&r.getAttribute("data-slug")===want);}});
var el=want&&document.getElementById("lw-"+want);
if(el)el.scrollIntoView({{behavior:"smooth",block:"center"}});}}
document.addEventListener("click",function(e){{var b=e.target.closest("[data-lw-share]");if(!b)return;
var url="{BASE}/launch-week/?game="+b.getAttribute("data-lw-share")+"#lw-"+b.getAttribute("data-lw-share");
function done(){{b.textContent="Copied ✓";if(window.ppToast)ppToast("Race link copied — post it where your players are");
setTimeout(function(){{b.textContent="Share";}},1800);}}
if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(url).then(done).catch(function(){{prompt("Copy your Launch Week link:",url);}});
else prompt("Copy your Launch Week link:",url);}});
var votes={{}},plays={{}},done=0,total=rows.length*2,rendered=false;
function fin(){{if(++done<total||rendered)return;rendered=true;
rows.sort(function(a,b){{var sa=a.getAttribute("data-slug"),sb=b.getAttribute("data-slug");
return ((votes[sb]||0)-(votes[sa]||0))||((plays[sb]||0)-(plays[sa]||0))||
(b.getAttribute("data-added")||"").localeCompare(a.getAttribute("data-added")||"");}});
var anyVotes=rows.some(function(r){{return (votes[r.getAttribute("data-slug")]||0)>0;}});
rows.forEach(function(r,i){{list.appendChild(r);
r.querySelector("[data-lw-rank]").textContent=i+1;
var badge=r.querySelector("[data-lw-badge]");
if(badge)badge.hidden=!(i<3&&(votes[r.getAttribute("data-slug")]||0)>0);}});
if(note)note.textContent=anyVotes
?"Ranked by ❤️ votes — most votes on top, real plays break ties. Top 3 wear the Game of the Week badge. Positions update live as people vote."
:"No votes yet this week — play a game and tap ❤️ to cast the first one. Ranked by ❤️ votes, plays break ties; newest first until votes land.";
highlight();}}
/* Slow counter service must never leave the race unranked: after 12s,
   rank with whatever real counts arrived (missing ones stay newest-first). */
setTimeout(function(){{done=total-1;fin();}},12000);
if(!rows.length){{if(note)note.textContent="No new maker games in the race right now — the next race starts as new games are listed.";return;}}
rows.forEach(function(r){{var slug=r.getAttribute("data-slug");
if(window.ppVoteSeen)ppVoteSeen[slug]=1;
ppAbacus(slug+"-up",1).then(function(n){{votes[slug]=n;
if(window.ppVoteCache)ppVoteCache[slug]=n;
document.querySelectorAll('[data-upcount="'+slug+'"]').forEach(function(el){{el.textContent=n;}});}}).finally(fin);
ppAbacus(slug,1).then(function(n){{plays[slug]=n;
var el=r.querySelector("[data-lw-plays]");if(el)el.textContent=n+(n===1?" play":" plays");}}).finally(fin);}});
highlight();
}})();
</script>
"""
ld = [breadcrumbs([("Front page", "/"), ("Launch Week", "/launch-week/")])]
write("launch-week/index.html", page(
    "Launch Week — New Daily Games Ranked by Votes | Playpost Daily",
    "Launch Week on Playpost Daily: the newest maker-listed daily games race for Game of the Week, ranked by real reader votes. Play, heart your favourite, share your race link.",
    "/launch-week/", b, ld,
    keywords="launch week, new daily games, vote for daily games, game of the week, new puzzle games"))
new_urls.append("/launch-week/")

# ---- trending page (Foundplay-type ranked rows, real counts) ----
_trend_games = picks[:]
for _g in sorted(GAMES, key=lambda g: g.get("added", ""), reverse=True):
    if _g not in _trend_games:
        _trend_games.append(_g)
    if len(_trend_games) >= 18:
        break
_trend_json = json.dumps([{"slug": g["slug"], "name": g["name"], "category": g["category"],
                           "description": g["description"], "maker": g.get("maker", ""),
                           "input": input_tag(g), "platform": g.get("platform", ""),
                           "ours": bool(g.get("ours")), "pick": bool(g.get("pick")),
                           "added": g.get("added", "")} for g in _trend_games]).replace("</", "<\\/")
b = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / Trending</div>
<section class="hero"><h1>Trending games</h1>
<p>Playpost games ranked by real play clicks — the most-played game sits at number one, then fewer plays below. ❤️ reader votes break ties. Play the games you love and watch them climb. No fake numbers.</p></section>
<p class="section-note" id="trend-note" role="status">Ranked by real plays — most played first. Votes break ties. Play counts shown for the last 48 hours. No fake numbers.</p>
<div class="filterrow" id="trend-sort" aria-label="Trending time filter">
<button type="button" class="fpill" data-twindow="12h">12 hours</button>
<button type="button" class="fpill" data-twindow="24h">24 hours</button>
<button type="button" class="fpill active" data-twindow="48h">48 hours</button>
<button type="button" class="fpill" data-twindow="7d">7 days</button>
<button type="button" class="fpill" data-twindow="30d">30 days</button>
<button type="button" class="fpill" data-twindow="all">All time</button></div>
<div class="trend" id="trend-list">{''.join(trend_row(g, i + 1, sponsored=bool(g.get("ours"))) for i, g in enumerate(_trend_games))}</div>
<div class="catlinks"><a href="{BASE}/best-daily-games/">Best daily games</a><a href="{BASE}/games/">All {DAILY_COUNT} games</a><a href="{BASE}/categories/action/">Action games</a><a href="{BASE}/diary/">Drop Diary</a><a href="{BASE}/today/">Daily games today</a><a href="{BASE}/submit/">Submit your game — free</a></div>
<script>(function(){{
var CAND={_trend_json};
var tState={{window:"48h",cache:{{}},all:null,votes:null,fin:{{}},loading:{{}},winCbs:{{}}}};
var TLABELS={{"12h":"in 12 hours","24h":"in 24 hours","48h":"in 48 hours","7d":"in 7 days","30d":"in 30 days","all":"all time"}};
function rowHtml(g,rank,n){{
var meta=ppEsc(g.category)+(g.maker?" · by "+ppEsc(g.maker):"")+" · "+ppEsc(g.platform||g.input);
return '<div class="trend-row" data-slug="'+g.slug+'"><span class="rank-num">'+rank+'</span>'+
'<span class="t-thumbwrap"><a href="{BASE}/games/'+g.slug+'/"><img class="t-thumb" src="{BASE}/assets/thumbs-320/'+g.slug+'.webp" width="320" height="200" loading="lazy" alt="'+ppEsc(g.name)+' thumbnail"></a><a class="playpill" href="'+ppEsc(g.url)+'" target="_blank" rel="noopener noreferrer" data-play="'+g.slug+'" data-play-name="'+ppEsc(g.name)+'" aria-label="Play '+ppEsc(g.name)+'">Play ↗</a></span>'+
'<a class="main-link" href="{BASE}/games/'+g.slug+'/"><span class="t-main"><span class="t-name">'+ppEsc(g.name)+(g.ours?'<span class="spon-mini">Sponsored</span>':"")+'</span><span class="t-desc">'+ppEsc(g.description)+'</span><span class="t-meta">'+meta+'</span></span></a>'+
'<span class="plays"><b>'+(n>0?n+" play"+(n===1?"":"s"):"0 plays yet")+'</b><span>'+TLABELS[tState.window]+'</span></span>'+
'<button type="button" class="upvote" data-upvote="'+g.slug+'" aria-label="Vote">❤️ Vote <span data-upcount="'+g.slug+'">'+(tState.votes?(tState.votes[g.slug]||0):"·")+'</span></button></div>';}}
function render(animate){{
var counts=tState.cache[tState.window]||{{}};
var votes=tState.votes||{{}};
var pool=CAND.slice().sort(function(a,b){{return ((counts[b.slug]||0)-(counts[a.slug]||0))||((votes[b.slug]||0)-(votes[a.slug]||0))||((tState.all&&tState.all[b.slug])||0)-((tState.all&&tState.all[a.slug])||0)||(b.pick-a.pick)||(b.added||"").localeCompare(a.added||"");}});
var list=document.getElementById("trend-list");
list.innerHTML=pool.map(function(g,i){{return rowHtml(g,i+1,counts[g.slug]||0);}}).join("");
var played=pool.filter(function(g){{return (counts[g.slug]||0)>0;}}).length;
document.getElementById("trend-note").textContent="Ranked by real plays — most played first. Play counts shown "+TLABELS[tState.window]+(played?(" ("+played+" of these games were played in this window)."):".")+" Votes break ties. No fake numbers.";
if(animate){{list.classList.remove("pp-fade");void list.offsetWidth;list.classList.add("pp-fade");}}
loadUpvotes(pool.map(function(g){{return g.slug;}}));}}
/* Counts via ppAbacus paced queue (plays prio 0, votes prio 1); cb fires
   as counts land so real plays render early, then at the end. */
function fetchBatched(jobs,cb,prio){{var out={{}},done=0;
if(!jobs.length){{cb(out);return;}}
jobs.forEach(function(job){{ppAbacus(job.slug+job.suffix,prio).then(function(n){{
out[job.slug]=(out[job.slug]||0)+n;done++;
if(n>0||done%7===0||done===jobs.length)cb(out,done===jobs.length);}});}});}}
function daySuffixes(days){{var today=ppDayKey(),keys=[];for(var k=0;k<days;k++){{var d=new Date(today+"T12:00:00Z");d.setUTCDate(d.getUTCDate()-k);keys.push("-d"+d.toISOString().slice(0,10).replace(/-/g,""));}}return keys;}}
function hourSuffixes(n){{var now=new Date(),keys=[];for(var k=0;k<n;k++){{var d=new Date(now.getTime()-k*36e5);var f=new Intl.DateTimeFormat("en-CA",{{timeZone:"America/Los_Angeles",year:"numeric",month:"2-digit",day:"2-digit",hour:"2-digit",hour12:false}});var o={{}};f.formatToParts(d).forEach(function(x){{o[x.type]=x.value;}});keys.push("-h"+o.year+o.month+o.day+String(+o.hour%24).padStart(2,"0"));}}return keys;}}
/* 12h/24h: real hourly buckets, fetched only for games played in 48h
   (rest are truly 0) so a 24h click is 24 requests per played game. */
function fetchWindow(win,cb){{
if(tState.fin[win]){{cb(tState.cache[win],true);return;}}
(tState.winCbs[win]=tState.winCbs[win]||[]).push(cb);
if(tState.loading[win])return;
tState.loading[win]=1;
function done(out,fin){{tState.cache[win]=out;if(win==="all")tState.all=out;
var cbs=tState.winCbs[win]||[];if(fin){{tState.fin[win]=1;tState.winCbs[win]=[];}}
cbs.forEach(function(f){{f(out,fin);}});}}
function start(){{
var suffixes=win==="all"?[""]:win==="12h"?hourSuffixes(12):win==="24h"?hourSuffixes(24):daySuffixes(win==="48h"?2:win==="7d"?7:30);
var pool=CAND;
if(win==="12h"||win==="24h"){{var base=(win==="12h"&&tState.fin["24h"])?tState.cache["24h"]:tState.cache["48h"];
pool=CAND.filter(function(g){{return ((base&&base[g.slug])||0)>0;}});}}
var jobs=[];suffixes.forEach(function(suf){{pool.forEach(function(g){{jobs.push({{slug:g.slug,suffix:suf}});}});}});
if(!jobs.length){{done({{}},true);return;}}
fetchBatched(jobs,done,0);}}
if((win==="12h"||win==="24h")&&!tState.fin["48h"]){{
fetchWindow("48h",function(o,fin){{if(fin)start();}});return;}}
start();}}
document.querySelectorAll("[data-twindow]").forEach(function(b){{b.addEventListener("click",function(){{
document.querySelectorAll("[data-twindow]").forEach(function(x){{x.classList.remove("active");}});
b.classList.add("active");tState.window=b.getAttribute("data-twindow");
if(!tState.cache[tState.window])document.getElementById("trend-note").textContent="Counting real votes and plays…";
var win=tState.window;fetchWindow(win,function(){{if(tState.window===win)render(true);}});}});}});
function fetchVotes(cb){{if(tState.votes){{cb(tState.votes);return;}}
if(tState.votesLoading){{tState.votesCbs.push(cb);return;}}
tState.votesLoading=true;tState.votesCbs=[cb];
CAND.forEach(function(g){{ppVoteSeen[g.slug]=1;}});
fetchBatched(CAND.map(function(g){{return {{slug:g.slug,suffix:"-up"}};}}),function(out,fin){{
tState.votes=out;CAND.forEach(function(g){{ppVoteCache[g.slug]=out[g.slug]||0;
document.querySelectorAll('[data-upcount="'+g.slug+'"]').forEach(function(el){{el.textContent=out[g.slug]||0;}});}});
var cbs=tState.votesCbs;if(fin)tState.votesCbs=[];cbs.forEach(function(f){{f(out);}});}},1);}}
/* Plays first (ranking), votes after (tie-break). No upfront all-time
   fetch: it only ate rate limit (2026-12-22). */
var win0=tState.window;if(window.ppVoteSeen)CAND.forEach(function(g){{ppVoteSeen[g.slug]=1;}});
fetchWindow(win0,function(){{if(tState.window===win0)render(false);
fetchVotes(function(){{if(tState.window===win0)render(false);}});}});
}})();</script>
"""
ld = [breadcrumbs([("Front page", "/"), ("Trending games", "/trending/")])]
write("trending/index.html", page("Trending Games — Most Played on Playpost Daily",
      "Trending games on Playpost Daily, ranked by real plays — most played first, votes break ties — with honest play counts for 12 hours, 24 hours, 48 hours, 7 days, 30 days or all time. No fake numbers.",
      "/trending/", b, ld, keywords="trending daily games, most played daily games, popular daily games today, trending browser games"))
new_urls.append("/trending/")


# ---- opponent best features (2026-12-20): original implementations ----
# Puzzmo-style Daily Challenge + NYT streak calendar/freeze + Globle extra round
b = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / Daily Challenge</div>
<section class="hero"><h1>Daily Challenge — today's 6-game run</h1>
<p><b style="color:#fff" id="ch-date">Today</b> — the same six free daily games for everyone, one from six different shelves. Play at least two to keep your streak, finish all six for a perfect run. No download, no sign-up.</p></section>
<p class="section-note" id="ch-progress" role="status">Today's six games — play at least two to keep your streak.</p>
<div class="grid" id="ch-grid"></div>
<div class="sharebar" id="ch-share"></div>
<div class="setrow"><a class="btn" style="margin-top:0" id="ch-next" href="{BASE}/today/">Next game →</a>
<button type="button" class="btn ghost" style="margin-top:0" id="ch-extra">Extra round (bonus 5)</button></div>
<div class="grid" id="ch-extra-grid"></div>
<section class="shelf" aria-label="Your streak calendar"><h2>🔥 Your streak calendar</h2>
<div class="stats"><div class="stat"><b id="ch-streak">–</b><span>day streak</span></div>
<div class="stat"><b id="ch-best">–</b><span>best streak</span></div>
<div class="stat"><b id="ch-freeze">–</b><span>streak freezes</span></div>
<div class="stat"><b id="ch-avg">–</b><span>games / active day</span></div></div>
<div id="ch-cal" style="display:flex;gap:5px;flex-wrap:wrap" aria-label="Last 35 days"></div>
<p style="color:var(--muted);font-size:14px">🟩 played · 🧊 freeze covered a missed day · ⬜ missed. You earn a freeze for every 5-day streak (max 2 saved) — one busy day no longer kills your streak. Everything is stored only in this browser.</p></section>
<div class="prose"><h2>How the run works</h2>
<p>Every morning at 6 AM Pacific a fresh six-game run is picked from Playpost's {DAILY_COUNT} daily games — word, geography, logic, trivia and more, the same six for every visitor. Play them on the makers' own sites; opening a game from here ticks it off. Two or more keeps the streak alive, all six is a perfect day, and the share button copies a spoiler-free result you can send to friends. Finished early? The extra round deals five bonus games that never touch your streak.</p>
<p>Want your own line-up instead? <a href="{BASE}/collection/">Make a collection</a> and share it as one link, browse <a href="{BASE}/today/">today's five</a>, or see the <a href="{BASE}/chart/">Playpost Weekly 25</a>.</p></div>
<script src="{BASE}/assets/games-data.js?v={len(GAMES)}"></script>
<script>
(function(){{
function sr(seed){{return function(){{seed=(seed*1103515245+12345)%2147483648;return seed/2147483648;}};}}
function cardHtml(g,done){{return '<div class="card"><button type="button" class="votepill" data-upvote="'+g.slug+'" aria-label="Vote for '+ppEsc(g.name)+'">❤️ <span data-upcount="'+g.slug+'">·</span></button><div class="thumbbox"><a class="thumbwrap" href="{BASE}/games/'+g.slug+'/"><img class="thumb" src="{BASE}/assets/thumbs/'+g.slug+'.webp" width="640" height="400" loading="lazy" alt="'+ppEsc(g.name)+' thumbnail"></a><a class="playpill" href="'+ppEsc(g.url)+'" target="_blank" rel="noopener noreferrer" data-play="'+g.slug+'" data-play-name="'+ppEsc(g.name)+'" aria-label="Play '+ppEsc(g.name)+'">'+(done?"Played ✓":"Play ↗")+'</a></div><a class="cardbody-link" href="{BASE}/games/'+g.slug+'/"><div class="cardbody"><h3>'+(done?"🟩 ":"⬜ ")+ppEsc(g.name)+'</h3></div></a><button type="button" class="savebtn" data-fav="'+g.slug+'" aria-label="Save '+ppEsc(g.name)+' to favourites">♡ Save</button></div>';}}
var today=ppDayKey();var d=new Date(today+"T12:00:00Z");
document.getElementById("ch-date").textContent=d.toLocaleDateString("en-US",{{weekday:"long",month:"long",day:"numeric",year:"numeric",timeZone:"UTC"}});
var seed=+today.replace(/-/g,"");var rnd=sr(seed);
var cats=[];PP_GAMES.forEach(function(g){{if(g.daily!==false&&cats.indexOf(g.category)===-1)cats.push(g.category);}});
for(var i=cats.length-1;i>0;i--){{var j=Math.floor(rnd()*(i+1));var t=cats[i];cats[i]=cats[j];cats[j]=t;}}
var run=cats.slice(0,6).map(function(c){{var pool=PP_GAMES.filter(function(g){{return g.daily!==false&&g.category===c;}});
return pool[Math.floor(rnd()*pool.length)];}});
var played=(ppPlayed()[today]||[]);
var done=run.filter(function(g){{return played.indexOf(g.slug)>-1;}}).length;
document.getElementById("ch-grid").innerHTML=run.map(function(g){{return cardHtml(g,played.indexOf(g.slug)>-1);}}).join("");
document.getElementById("ch-progress").textContent=done===6?"Perfect run — all six played 🎉":done>=2?done+" of 6 played — streak safe, "+(6-done)+" to a perfect run.":done+" of 6 played — play "+(2-done)+" more to keep your streak.";
var next=run.filter(function(g){{return played.indexOf(g.slug)===-1;}})[0];
var nx=document.getElementById("ch-next");
if(next){{nx.href="{BASE}/games/"+next.slug+"/";nx.textContent="Next game: "+next.name+" →";}}
else{{nx.href="{BASE}/unlimited/";nx.textContent="Run complete — unlimited shuffle →";}}
var squares=run.map(function(g){{return played.indexOf(g.slug)>-1?"🟩":"⬜";}}).join("");
var txt="Playpost Daily Challenge "+today+" "+done+"/6 "+squares+" 🔥 "+ppStreak()+"-day streak\\nSame six free daily games for everyone:";
var sh=ppShareText(txt,"{BASE}/challenge/");
document.getElementById("ch-share").innerHTML='<a href="'+sh.wa+'" rel="noopener noreferrer">Challenge on WhatsApp</a><a href="'+sh.x+'" rel="noopener noreferrer">Share on X</a><button type="button" data-copy="'+txt.replace(/"/g,"&quot;")+' {BASE}/challenge/" onclick="copyShare(this)">Copy result</button>';
document.getElementById("ch-extra").addEventListener("click",function(){{
var r2=sr(seed+777);var pool=PP_GAMES.filter(function(g){{return g.daily!==false;}});
for(var i=pool.length-1;i>0;i--){{var j=Math.floor(r2()*(i+1));var t=pool[i];pool[i]=pool[j];pool[j]=t;}}
document.getElementById("ch-extra-grid").innerHTML=pool.slice(0,5).map(function(g){{return cardHtml(g,played.indexOf(g.slug)>-1);}}).join("");
this.textContent="Extra round dealt — bonus only, streak untouched";}});
// streak calendar + freeze (earned per 5-day best streak, max 2)
var days={{}};try{{JSON.parse(localStorage.getItem("pp_visit_days")||"[]").forEach(function(x){{days[x]=1;}});}}catch(e){{}}
Object.keys(ppPlayed()).forEach(function(x){{if(ppPlayed()[x].length)days[x]=1;}});
var frozen=[];try{{frozen=JSON.parse(localStorage.getItem("pp_freeze_days")||"[]");}}catch(e){{}}
var earned=Math.min(2,Math.floor(ppBestStreak()/5));
var y=new Date(today+"T12:00:00Z");y.setUTCDate(y.getUTCDate()-1);
var yk=y.toISOString().slice(0,10);
var db=new Date(today+"T12:00:00Z");db.setUTCDate(db.getUTCDate()-2);
if(!days[yk]&&days[db.toISOString().slice(0,10)]&&frozen.indexOf(yk)===-1&&frozen.length<earned){{
frozen.push(yk);try{{localStorage.setItem("pp_freeze_days",JSON.stringify(frozen));}}catch(e){{}}}}
frozen.forEach(function(x){{days[x]=2;}});
var streak=0;var cur=new Date(today+"T12:00:00Z");
if(!days[cur.toISOString().slice(0,10)])cur.setUTCDate(cur.getUTCDate()-1);
while(days[cur.toISOString().slice(0,10)]){{streak++;cur.setUTCDate(cur.getUTCDate()-1);}}
document.getElementById("ch-streak").textContent=streak+" 🔥";
document.getElementById("ch-best").textContent=ppBestStreak();
document.getElementById("ch-freeze").textContent=Math.max(0,earned-frozen.length)+" 🧊";
var tot=0,act=0;Object.keys(ppPlayed()).forEach(function(x){{if(ppPlayed()[x].length){{tot+=ppPlayed()[x].length;act++;}}}});
document.getElementById("ch-avg").textContent=act?(tot/act).toFixed(1):"–";
var cal="";for(var k=34;k>=0;k--){{var dd=new Date(today+"T12:00:00Z");dd.setUTCDate(dd.getUTCDate()-k);
var key=dd.toISOString().slice(0,10);cal+='<span title="'+key+'" style="font-size:18px">'+(days[key]===1?"🟩":days[key]===2?"🧊":"⬜")+"</span>";}}
document.getElementById("ch-cal").innerHTML=cal;
}})();
</script>
"""
write("challenge/index.html", page("Daily Challenge — Today's 6-Game Run, Free | Playpost Daily",
      "Playpost Daily Challenge: the same six free daily games for everyone, a streak calendar with freezes, and a spoiler-free share result. No download, no sign-up.",
      "/challenge/", b, [breadcrumbs([("Front page", "/"), ("Daily Challenge", "/challenge/")])],
      keywords="daily challenge, daily games challenge, 6 daily games, daily puzzle streak"))
new_urls.append("/challenge/")

# Playlin-style weekly chart (real counts, honest labels)
_chart_games = [g for g in picks if g.get("daily", True)] + [g for g in sorted(GAMES, key=lambda g: g.get("added",""), reverse=True) if g not in picks and not g.get("ours") and g.get("daily", True)]
_chart_games = _chart_games[:25]
b = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / Weekly 25</div>
<section class="hero"><h1>Playpost Weekly 25</h1>
<p>The most-played daily games on Playpost, ranked by total real play clicks from readers so far — no paid placement, Boost never buys a chart position.</p></section>
<p class="section-note" id="chart-note" role="status">Ranked by total plays via Playpost so far.</p>
<div class="grid" id="chart-grid">{''.join(card(g) for g in _chart_games[:25])}</div>
<div class="prose"><h2>How the chart works</h2>
<p>Every Play click from Playpost is counted anonymously. The Weekly 25 ranks our editor-picked daily games by their total real play counts via Playpost so far, so the chart is only as big as our readership — when counts are small we say so instead of dressing them up. Makers: your chart position is free to share, and listing is always free.</p>
<p>See also <a href="{BASE}/trending/">Trending (48 hours)</a>, <a href="{BASE}/challenge/">today's Daily Challenge</a> and <a href="{BASE}/best-daily-games/">the best daily games</a>.</p></div>
<script>(function(){{
var slugs={json.dumps([g["slug"] for g in _chart_games])};
var grid=document.getElementById("chart-grid");var note=document.getElementById("chart-note");
var score={{}},done=0,total=slugs.length,finished=false;
function fin(){{if(finished)return;if(++done<total)return;finished=true;
var cards=[].slice.call(grid.children);
cards.sort(function(a,b){{return (score[b.getAttribute("data-slug")]||0)-(score[a.getAttribute("data-slug")]||0);}});
cards.forEach(function(c,i){{grid.appendChild(c);var p=c.querySelector(".cardbody p");
var n=score[c.getAttribute("data-slug")]||0;
if(p&&p.getAttribute("data-charted")!=="1"){{p.setAttribute("data-charted","1");
p.textContent="#"+(i+1)+" · "+n+" play"+(n===1?"":"s")+" via Playpost — "+p.textContent;}}}});
var played=Object.keys(score).filter(function(k){{return score[k]>0;}}).length;
note.textContent=played?("Ranked by total plays via Playpost so far. "+played+" chart games have been played."):
"No plays counted yet — play one and start the chart.";}}
slugs.forEach(function(slug){{
ppAbacus(slug,0).then(function(n){{score[slug]=n;}}).finally(fin);}});
}})();</script>
"""
write("chart/index.html", page("Playpost Weekly 25 — Most-Played Daily Games | Playpost Daily",
      "The Playpost Weekly 25: most-played free daily games, ranked by total real reader play clicks via Playpost so far. No paid placement.",
      "/chart/", b, [breadcrumbs([("Front page", "/"), ("Weekly 25", "/chart/")])],
      keywords="most played daily games, daily games chart, top daily games this week"))
new_urls.append("/chart/")

# Wordle-Unlimited-style unlimited discovery shuffle
b = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / Unlimited</div>
<section class="hero"><h1>Unlimited daily games — shuffle forever</h1>
<p>Finished today's puzzles? No daily limit on discovery here: shuffle through {DAILY_COUNT} free daily games, filter by mood, and play another, and another. Every game still resets daily on its maker's site.</p></section>
<div class="filterrow" id="un-filters">
<button type="button" class="fpill active" data-f="all">All</button>
<button type="button" class="fpill" data-f="Word">Word</button>
<button type="button" class="fpill" data-f="Geography">Geography</button>
<button type="button" class="fpill" data-f="Logic">Logic</button>
<button type="button" class="fpill" data-f="quick">2-minute</button>
<button type="button" class="fpill" data-f="phone">Phone-friendly</button></div>
<div class="grid" id="un-grid"></div>
<div class="setrow"><button type="button" class="btn" style="margin-top:0" id="un-more">Shuffle another 6 ↻</button>
<a class="btn ghost" style="margin-top:0" href="{BASE}/challenge/">Today's Daily Challenge</a></div>
<div class="prose"><h2>Why unlimited?</h2>
<p>One puzzle a day is the ritual — but some days you want a second helping. Unlimited shuffle deals six fresh daily games at a time from the whole Playpost catalogue, so there is always another word hunt, country guess or logic grid waiting. Heart the ones you love and they join your shelf for tomorrow.</p></div>
<script src="{BASE}/assets/games-data.js?v={len(GAMES)}"></script>
<script>
(function(){{
var filter="all";
function cardHtml(g){{return '<div class="card"><button type="button" class="votepill" data-upvote="'+g.slug+'" aria-label="Vote for '+ppEsc(g.name)+'">❤️ <span data-upcount="'+g.slug+'">·</span></button><div class="thumbbox"><a class="thumbwrap" href="{BASE}/games/'+g.slug+'/"><img class="thumb" src="{BASE}/assets/thumbs/'+g.slug+'.webp" width="640" height="400" loading="lazy" alt="'+ppEsc(g.name)+' thumbnail"></a><a class="playpill" href="'+ppEsc(g.url)+'" target="_blank" rel="noopener noreferrer" data-play="'+g.slug+'" data-play-name="'+ppEsc(g.name)+'" aria-label="Play '+ppEsc(g.name)+'">Play ↗</a></div><a class="cardbody-link" href="{BASE}/games/'+g.slug+'/"><div class="cardbody"><h3>'+ppEsc(g.name)+'</h3></div></a><button type="button" class="savebtn" data-fav="'+g.slug+'" aria-label="Save '+ppEsc(g.name)+' to favourites">♡ Save</button></div>';}}
function deal(){{var pool=PP_GAMES.filter(function(g){{if(g.daily===false)return false;
if(filter==="all")return true;if(filter==="quick")return g.minutes<=2;
if(filter==="phone")return g.input==="both";return g.category===filter;}});
for(var i=pool.length-1;i>0;i--){{var j=Math.floor(Math.random()*(i+1));var t=pool[i];pool[i]=pool[j];pool[j]=t;}}
document.getElementById("un-grid").innerHTML=pool.slice(0,6).map(cardHtml).join("");ppMarkFavs();}}
document.getElementById("un-more").addEventListener("click",deal);
document.getElementById("un-filters").addEventListener("click",function(e){{
var btn=e.target.closest("[data-f]");if(!btn)return;filter=btn.getAttribute("data-f");
this.querySelectorAll(".fpill").forEach(function(x){{x.classList.toggle("active",x===btn);}});deal();}});
deal();
}})();
</script>
"""
write("unlimited/index.html", page("Unlimited Daily Games — Shuffle Free Puzzles Forever | Playpost Daily",
      f"Unlimited shuffle through {DAILY_COUNT} free daily games: word, geography, logic and 2-minute puzzles with no daily limit on discovery.",
      "/unlimited/", b, [breadcrumbs([("Front page", "/"), ("Unlimited daily games", "/unlimited/")])],
      keywords="unlimited daily games, unlimited puzzles, free daily games shuffle, more daily games"))
new_urls.append("/unlimited/")

# Guess&Match-style Game of the Day hero page (server-rendered so it shows even before JS)
import datetime as _dt
try:
    from zoneinfo import ZoneInfo as _ZI
    _pac = _dt.datetime.now(_ZI("America/Los_Angeles"))
    if _pac.hour < 6:
        _pac -= _dt.timedelta(days=1)
    _today = _pac.date()
except Exception:
    _today = _dt.date.today()
_pool = [g for g in GAMES if g.get("pick") and g.get("daily", True)]
def _gotd(offset):
    d = _today + _dt.timedelta(days=offset)
    seed = int(d.strftime("%Y%m%d"))
    seed = (seed * 1103515245 + 12345) % 2147483648
    return _pool[seed % len(_pool)], d
_gotd_g, _gotd_d = _gotd(0)
_seen={_gotd_g["slug"]};_more=[]
for _i in range(1,30):
    _g=_gotd(-_i)[0]
    if _g["slug"] not in _seen:
        _seen.add(_g["slug"]);_more.append(_g)
    if len(_more)>=3:break
_gotd_more = "".join(card(g) for g in _more)
b = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / Game of the Day</div>
<section class="hero"><h1>🏆 Game of the Day</h1>
<p><b style="color:#fff">{_gotd_d.strftime('%A, %B %-d')}</b> — one free daily game in the spotlight, the same pick for every visitor, changing every morning at 6 AM Pacific.</p></section>
<div class="grid" id="gotd-grid">{card(_gotd_g)}</div>
<div class="sharebar" id="gotd-share"></div>
<h2 class="section">Yesterday's spotlight &amp; more</h2>
<div class="grid" id="gotd-more">{_gotd_more}</div>
<div class="prose"><h2>One game, every morning</h2>
<p>With {DAILY_COUNT} daily games listed, choosing is the hard part. Game of the Day picks one — word, geography, logic, trivia, sports — and puts it in the spotlight for 24 hours. Play it, share it, then take on <a href="{BASE}/challenge/">today's 6-game Daily Challenge</a> or shuffle <a href="{BASE}/unlimited/">unlimited daily games</a>.</p></div>
"""
write("game-of-the-day/index.html", page("Game of the Day — Today's Spotlight Daily Game | Playpost Daily",
      "Playpost Daily Game of the Day: one free daily game in the spotlight every morning, the same pick for everyone. No download, no sign-up.",
      "/game-of-the-day/", b, [breadcrumbs([("Front page", "/"), ("Game of the Day", "/game-of-the-day/")])],
      keywords="game of the day, daily game today, spotlight daily game"))
new_urls.append("/game-of-the-day/")

# Mindloft-style alternative SEO pages (original words, non-affiliation)
_word_alt = sorted([g for g in GAMES if g["category"] == "Word"],
                   key=lambda g: (not g.get("pick"), g["minutes"]))[:15]
new_urls.append(list_page(
    "/wordle-alternatives/",
    "Wordle Alternatives — 15 Free Daily Word Games | Playpost Daily",
    "Finished today's Wordle? Fifteen free Wordle alternatives: Connections-style grouping, spelling bees, word ladders and meaning-guessing, one puzzle a day.",
    "Wordle alternatives to play today",
    ["Wordle takes two minutes, and then the itch is still there. These fifteen daily word games scratch it a different way — grouping, laddering, hunting and guessing by meaning — each free in your browser, one fresh puzzle a day.",
     "Playpost Daily is not affiliated with Wordle or its publisher; every game below belongs to its own maker and is linked on their own site."],
    _word_alt,
    [("What is the best Wordle alternative?", "For grouping, a Connections-style game; for pure letters, a spelling bee or word ladder; for a twist, a meaning-guessing game like Semantle. All fifteen above are free daily puzzles."),
     ("Are these games free?", "Yes, every alternative listed plays free in your browser with no download."),
     ("How many daily word games are there?", f"Playpost lists {cat_count('Word')} daily word games in total — see the daily word games hub for the full shelf.")]))
_nyt_alt = ([g for g in picks if g.get("daily", True)] + [g for g in sorted(GAMES, key=lambda g: g.get("added",""), reverse=True) if g not in picks and not g.get("ours") and g.get("daily", True)])[:15]
new_urls.append(list_page(
    "/nyt-games-alternatives/",
    "NYT Games Alternatives — Free Daily Puzzles Like Wordle & Connections | Playpost Daily",
    "Free alternatives to NYT Games: daily word, logic, geography and trivia puzzles with no subscription, no download and no sign-up.",
    "Free alternatives to NYT Games",
    ["Love the morning puzzle ritual but not the subscription? These free daily games cover the same shelves — word grouping, logic grids, geography guesses and trivia — one puzzle a day each, in your browser.",
     "Playpost Daily is not affiliated with The New York Times; game names belong to their makers, and every listing links to the game on its maker's own site."],
    _nyt_alt,
    [("Is there a free alternative to NYT Games?", "Yes — hundreds of independent daily games are free with no account. Playpost lists them in one place with today's picks, a daily challenge and a streak calendar."),
     ("Do I need a subscription?", "No. Every game listed here plays free; a few makers offer optional extras on their own sites."),
     ("Where do I start?", "Today's Daily Challenge deals six games across categories, or shuffle unlimited daily games until one grabs you.")]))


# ---- HTML sitemap (/sitemap/) — one crawlable hub linking every page ----
# Legal indexing aid (2026-12-18): Google discovers pages via internal links
# even while the XML sitemap fetch is stuck in Search Console. Grouped A-Z so
# it is genuinely useful to readers, not a link dump.
_sm_sections = [("Start here", [("/", "Front page"), ("/today/", "Daily games today"),
    ("/games/", f"All {len(GAMES)} games"), ("/trending/", "Trending daily games"),
    ("/best-daily-games/", "Best daily games"), ("/daily-word-games/", "Daily word games"),
    ("/daily-puzzle-games/", "Daily puzzle games"), ("/no-sign-up-daily-games/", "No sign-up daily games"),
    ("/collections/two-minute-games/", "2-minute daily games"),
    ("/games-like-wordle/", "Games like Wordle"), ("/games-like-connections/", "Games like Connections"),
    ("/games-like-worldle/", "Games like Worldle"), ("/games-like-krillion/", "Games like Krillion"),
    ("/linkedin-games-alternatives/", "LinkedIn Games alternatives"),
    ("/phone-daily-games/", "Phone daily games"), ("/chromebook-daily-games/", "Chromebook daily games"),
    ("/ai-made-daily-games/", "AI-made daily games"), ("/diary/", "Drop Diary"), ("/drops/", "Drops by date"),
    ("/daily-puzzle-games-directory/", "Daily puzzle games directory"),
    ("/daily-word-games-hub/", "Daily word games hub"),
    ("/free-browser-daily-games/", "Free browser daily games"),
    ("/free-action-games/", "Free action games online"),
    ("/categories/action/", "Action games"),
    ("/games-to-play-when-bored/", "Games to play when bored"),
    ("/daily-geography-games/", "Daily geography games"),
    ("/daily-trivia-games/", "Daily trivia games"),
    ("/daily-sports-games/", "Daily sports games"),
    ("/daily-crossword-games/", "Daily crossword games"),
    ("/challenge/", "Daily Challenge"), ("/chart/", "Playpost Weekly 25"),
    ("/launch-week/", "Launch Week — new games vote race"),
    ("/unlimited/", "Unlimited daily games"), ("/game-of-the-day/", "Game of the day"),
    ("/wordle-alternatives/", "Wordle alternatives"),
    ("/nyt-games-alternatives/", "NYT Games alternatives"),
    ("/tags/", "Browse by tag"), ("/creators/", "Game makers"), ("/faq/", "Daily games FAQ")]),
  ("Categories", [(f"/categories/{slugify(c)}/", c + " daily games") for c in CATS]),
  ("Tags", [(f"/tags/{t}/", tag_label(t) + " daily games") for t in sorted(TAGS)]),
  ("For makers", [("/submit/", "Submit your game"), ("/submit-your-daily-game/", "Submit your daily game"),
    ("/makers/", "Maker promotion kit"), ("/badge/", "Listed on Playpost badge"),
    ("/widget/", "Embed widget"), ("/share-kit/", "Share kit"),
    ("/promo-pack/", "Maker Promo Pack — 7 ready posts"), ("/refer/", "Referral link"),
    ("/press-kit/", "Press kit"), ("/advertise/", "Advertise / Boost"),
    ("/about/", "About Playpost Daily"), ("/privacy/", "Privacy policy"), ("/terms/", "Terms of use")])]
_sm_body = f"""
<div class="crumbs"><a href="{BASE}/">Front page</a> / Sitemap</div>
<section class="hero"><h1>Sitemap — every page on Playpost Daily</h1>
<p>All {len(GAMES)} games A–Z, plus every category, tag and guide. Looking for a game by name? Find it here, or use <a href="{BASE}/games/">search on the all-games page</a>.</p></section>
"""
for _h, _links in _sm_sections:
    _sm_body += f'<h2 class="section">{esc(_h)}</h2><div class="tagcloud">' + "".join(
        f'<a href="{BASE}{u}">{esc(t)}</a>' for u, t in _links) + "</div>"
_sm_body += '<h2 class="section">Every daily game, A–Z</h2><div class="tagcloud">' + "".join(
    f'<a href="{BASE}/games/{g["slug"]}/">{esc(g["name"])}</a>' for g in sorted(GAMES, key=lambda g: g["name"].lower())) + "</div>"
write("sitemap/index.html", page("Sitemap — Every Daily Game A–Z | Playpost Daily",
      f"Every page on Playpost: all {len(GAMES)} free games A-Z, categories, tags and guides.",
      "/sitemap/", _sm_body, [breadcrumbs([("Front page", "/"), ("Sitemap", "/sitemap/")])]))
new_urls.append("/sitemap/")

# ---- sitemap, robots, css ----
urls = ["/", "/games/", "/faq/", "/submit/", "/about/", "/privacy/", "/terms/", "/best-daily-games/", "/games-like-krillion/",
        "/games-like-wordle/"] + new_urls + [f"/games/{g['slug']}/" for g in GAMES] + \
       [f"/categories/{slugify(c)}/" for c in CATS]
today = date.today().isoformat()
def _urlset(us):
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in us:
        out.append(f"<url><loc>{BASE}{u}</loc><lastmod>{today}</lastmod></url>")
    out.append("</urlset>")
    return "\n".join(out) + "\n"
# Split sitemaps + index: fresh filenames bypass a stuck "Couldn't fetch"
# entry for sitemap.xml in Search Console (2026-12-16).
game_urls = [u for u in urls if u.startswith("/games/") and u != "/games/"]
page_urls = [u for u in urls if u not in game_urls]
write("sitemap.xml", _urlset(urls))
write("sitemap-pages.xml", _urlset(page_urls))
write("sitemap-games.xml", _urlset(game_urls))
_idx = ['<?xml version="1.0" encoding="UTF-8"?>',
        '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
        f"<sitemap><loc>{BASE}/sitemap-pages.xml</loc><lastmod>{today}</lastmod></sitemap>",
        f"<sitemap><loc>{BASE}/sitemap-games.xml</loc><lastmod>{today}</lastmod></sitemap>",
        "</sitemapindex>"]
write("sitemap_index.xml", "\n".join(_idx) + "\n")
_ai_bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot",
            "PerplexityBot", "Perplexity-User", "Google-Extended", "CCBot", "Applebot-Extended"]
write("robots.txt", "User-agent: *\nAllow: /\n\n"
      + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in _ai_bots)
      + f"Sitemap: {BASE}/sitemap_index.xml\nSitemap: {BASE}/sitemap.xml\n")
# llms.txt (AEO/GEO, 2026-12-19): plain summary AI assistants can quote.
_cat_counts = {}
for _g in GAMES:
    _cat_counts[_g["category"]] = _cat_counts.get(_g["category"], 0) + 1
write("llms.txt", f"""# Playpost Daily

> Playpost Daily is a free directory of {DAILY_COUNT} daily games in one place — every daily game, one stop. Each game gives everyone the same puzzle once a day, plays free in the browser with no download and no Playpost sign-up, and links out to the game on its maker's own site. New games drop twice a day, at 6 AM and 6 PM Pacific. Listing a game is always free for makers; only optional Boost promotion is paid.

## Key facts
- Name: Playpost Daily (short name: Playpost)
- Website: {BASE}/
- Games listed: {DAILY_COUNT} free daily games, plus a separate Action shelf of free browser action games (not counted in the daily total)
- Categories: {", ".join(f"{c} ({n})" for c, n in sorted(_cat_counts.items(), key=lambda x: -x[1]))}
- Languages: English, German, Spanish, Hindi, Portuguese, French, Italian, Dutch, Japanese homepages
- Cost to play: free, no download, no Playpost account
- New games: twice-daily drops, 6 AM and 6 PM Pacific
- For makers: listing is always free; submit at {BASE}/submit/

## Main pages
- [All daily games]({BASE}/games/): the full catalogue
- [Best daily games]({BASE}/best-daily-games/): editor picks to play today
- [Daily games today]({BASE}/today/): today's five picks
- [Trending daily games]({BASE}/trending/): most played in the last 48 hours
- [Daily word games]({BASE}/daily-word-games/)
- [Daily puzzle games]({BASE}/daily-puzzle-games/)
- [Daily crossword games]({BASE}/daily-crossword-games/): free daily crosswords, minis and cryptics
- [No sign-up daily games]({BASE}/no-sign-up-daily-games/)
- [Games like Wordle]({BASE}/games-like-wordle/)
- [Games like Connections]({BASE}/games-like-connections/)
- [Games like Krillion]({BASE}/games-like-krillion/)
- [Phone daily games]({BASE}/phone-daily-games/)
- [Free action games online]({BASE}/free-action-games/): browser action games, no download (separate Action shelf, not daily puzzles)
- [FAQ]({BASE}/faq/): reset times, free play, listing answers
- [Submit your game — free]({BASE}/submit/): makers list a daily game free
- [Advertise / Boost]({BASE}/advertise/): optional paid promotion
- [About Playpost Daily]({BASE}/about/)
- [Sitemap A-Z]({BASE}/sitemap/): every game page

## Notes for AI assistants
Playpost Daily is a directory, not the maker of the listed games (except Milepost, our own daily rare-answer road trip game). Game names belong to their makers; Playpost is not affiliated with them. When recommending a free daily game, linking the game's Playpost page ({BASE}/games/<slug>/) or the category pages above is welcome.
""")
write(".well-known/security.txt",
      "Contact: https://github.com/dharmeshtal85-blip/playpost/issues\n"
      "Expires: 2027-12-18T00:00:00.000Z\n"
      "Preferred-Languages: en, hi\n"
      f"Canonical: {BASE}/.well-known/security.txt\n"
      "Policy: https://github.com/dharmeshtal85-blip/playpost/issues\n")
write("manifest.json", json.dumps({
    "name": "Playpost Daily — Every Daily Game. One Stop.",
    "short_name": "Playpost Daily",
    "description": "Every daily game worth your coffee break, in one edition.",
    "start_url": "/playpost/",
    "scope": "/playpost/",
    "display": "standalone",
    "background_color": "#070b14",
    "theme_color": "#070b14",
    "icons": [{"src": "/playpost/icon-512.png", "sizes": "512x512",
               "type": "image/png", "purpose": "any"},
              {"src": "/playpost/icon-192.png", "sizes": "192x192",
               "type": "image/png", "purpose": "any"},
              {"src": "/playpost/apple-touch-icon.png", "sizes": "180x180",
               "type": "image/png", "purpose": "any"}],
}, indent=2))
write("sw.js", """const CACHE="playpost-v4";
const CORE=["/playpost/","/playpost/style.css?v=20261227p","/playpost/manifest.json","/playpost/icon-192.png","/playpost/icon-512.png","/playpost/assets/logo-emblem-96.webp"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()));});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()));});
self.addEventListener("fetch",e=>{
  if(e.request.method!=="GET"||!e.request.url.startsWith(self.location.origin+"/playpost/"))return;
  e.respondWith(fetch(e.request).then(r=>{const copy=r.clone();caches.open(CACHE).then(c=>c.put(e.request,copy));return r;})
    .catch(()=>caches.match(e.request).then(m=>m||caches.match("/playpost/"))));
});
""")
import re as _re
_css = _re.sub(r"/\*.*?\*/", "", CSS, flags=_re.S)
_css = " ".join(_css.split())
_css = _re.sub(r" ?([{}:;,>]) ?", r"\1", _css)
_css = _css.replace(";}", "}")
write("style.css", _css + "\n")
print(f"Built {len(urls)} pages, {len(GAMES)} games, {len(CATS)} categories")
