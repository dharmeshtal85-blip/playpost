# Maker promotion kit (2026-12-17, Dharmesh: "Log hamari website per
# promotion karen, aisa karna hai — na ki hamen un per jakar promotion karna")
# Makers promote Playpost themselves: personalised badge, embed widget,
# ready-to-post share kit, referral links with honest counters, press kit.
# Exec'd by build.py; uses BASE, GAMES, page, write, esc, breadcrumbs,
# new_urls from the build namespace. All copy original; no traffic promises;
# anti-spam rules stated on every tool page.

_kit_games = json.dumps([{"slug": g["slug"], "name": g["name"],
                          "category": g["category"],
                          "description": g["description"],
                          "minutes": g["minutes"],
                          "maker": g.get("maker", "")} for g in GAMES]).replace("</", "<\\/")

def _kit(body):
    return (body.replace("__BASE__", BASE)
                .replace("__COUNT__", str(DAILY_COUNT))
)

_PICKER = """
<label style="display:block;margin:14px 0 6px"><b style="color:#fff">Your game</b><br>
<input id="kit-game" list="kit-games" type="text" maxlength="90" autocomplete="off"
 placeholder="Start typing your game's name…" style="width:100%;max-width:520px;padding:13px 16px;border-radius:12px;margin-top:6px">
<datalist id="kit-games"></datalist></label>
<p class="fine" id="kit-game-note" role="status"></p>
<script src="__BASE__/assets/games-data.js"></script>
<script>
var PP_KIT_GAMES=PP_GAMES;
(function(){
var dl=document.getElementById("kit-games"),inp=document.getElementById("kit-game");
PP_KIT_GAMES.forEach(function(g){var o=document.createElement("option");o.value=g.name;dl.appendChild(o);});
window.ppKitGame=function(){
 var v=(inp.value||"").trim().toLowerCase();
 for(var i=0;i<PP_KIT_GAMES.length;i++){var g=PP_KIT_GAMES[i];
  if(g.name.toLowerCase()===v||g.slug===v)return g;}
 return null;};
window.ppKitSlug=function(){var g=ppKitGame();return g?g.slug:"";};
function note(){var g=ppKitGame(),n=document.getElementById("kit-game-note");
 n.innerHTML=g?("✓ <b>"+ppEsc(g.name)+"</b> — "+ppEsc(g.category)+" · ~"+g.minutes+" min · "+
  '<a href="__BASE__/games/'+g.slug+'/" style="color:var(--lime)">your Playpost page</a>')
  :"Pick your listed game above — everything below fills in for it. Not listed yet? "+
   '<a href="__BASE__/submit/" style="color:var(--lime)">Submit it free first</a>.';
 document.dispatchEvent(new CustomEvent("pp-kit-game"));}
inp.addEventListener("input",note);inp.addEventListener("change",note);
var q=new URLSearchParams(location.search).get("game");
if(q){for(var i=0;i<PP_KIT_GAMES.length;i++){if(PP_KIT_GAMES[i].slug===q){inp.value=PP_KIT_GAMES[i].name;break;}}}
note();})();
function ppCopy(id,btn){var t=document.getElementById(id);t.select();
 if(navigator.clipboard)navigator.clipboard.writeText(t.value);
 btn.textContent="Copied ✓";setTimeout(function(){btn.textContent=btn.getAttribute("data-label")||"Copy";},1800);}
</script>
"""

_RULES = """
<div class="prose"><h2>Fair-play rules</h2><ul>
<li>Promote on <b>your own</b> site, socials and community — places where people already follow you.</li>
<li>Say it is your game. Honest maker disclosure builds trust; pretending to be a fan does not.</li>
<li>No fake reviews, votes, ratings or plays, and no paid/incentivised clicks. Counters here are real or they are nothing.</li>
<li>The badge and widget may be used while your game is listed. Do not alter them to imply Playpost endorses or owns your game.</li>
<li>We cannot promise visitor numbers or clicks. What we can promise: a free listing (listing is always free; only Boost promotion is paid), honest counts, a $2 Boost discount for referral visitors you bring (3 visitors = Boost for $3 instead of $5, confirmed in our weekly manual check), and tools that make sharing take a minute.</li>
</ul></div>
"""

# Maker reward (2026-12-22, Dharmesh: "found Play system jaisa use karo"):
# makers who bring visitors earn a $2 Boost discount + weekly spotlight.
# Counts are the real Abacus ref-<slug> counters (from zero, once per
# session); rewards are checked and switched on manually by the Playpost
# team — no fake auto-system, no click/play guarantee.
_REWARD = _kit("""
<div class="prose"><h2>🎁 Share Playpost, earn a Boost discount</h2>
<p>Listing is always free — and now sharing pays you back in promotion. Put the badge on your site, post from the share kit, or send your referral link to your players. Every visitor who arrives through your link is counted honestly (once per browser session, real counter, starting from zero).</p>
<ul>
<li><b>Every 3 visitors you bring = a $2 discount.</b> Boost (20 counted plays in the Sponsored rotation at the top of the homepage, labelled Sponsored) costs you $3 instead of $5.</li>
<li><b>Top sharer of the week = homepage spotlight.</b> Each week we check the referral counters; the maker whose link brought the most new visitors that week is featured in the homepage Creator Spotlight.</li>
<li><b>Check your balance any time</b> on the <a href="__BASE__/refer/">referral page</a> — pick your game (or type its slug) to see your visitors and earned discounts.</li>
</ul>
<p class="fine">How rewards are switched on: we check the counters ourselves each week and add earned games to the top-spot rotation by hand — it is not an instant automatic system, and free reward plays may queue behind paid Boost sponsors. We promise the top placement, never a guaranteed number of clicks: clicks are in the readers' hands. Fake or incentivised traffic does not earn rewards. Paid Boost stays available any time on the <a href="__BASE__/advertise/">advertise page</a> if you want the top spot sooner.</p>
</div>
""")

_REWARD_SHORT = _kit("""
<div class="prose"><h2>🎁 This earns you a Boost discount</h2>
<p>Visitors arriving through your badge, share posts or referral link are counted honestly (once per session, from zero). <b>Every 3 visitors = a $2 discount</b> — Boost (20 counted plays in the Sponsored rotation at the top of the homepage) for $3 instead of $5 — and the maker who brings the most visitors each week gets the <b>homepage Creator Spotlight</b>. We check counters by hand each week and send your discounted payment link — top placement after payment is promised, clicks never are. See your visitors and earned discounts on the <a href="__BASE__/refer/">referral page</a>.</p></div>
""")

# Boost $5 card (2026-12-22, Dharmesh haan): maker pages had no buy
# button — makers landed here (Referral 36 / Promotion Kit 35 views on
# 2026-12-22) and had to click through to /advertise/ to pay. Same live
# PayPal link as Advertise/homepage; no click/play promise; free-reward
# line keeps the $5 value balance (3 visitors = $2 discount, Boost $3).
# New Year Boost sale (2026-12-28 haan): NY_SALE build.py se aata hai,
# 1 Jan ke baad title khud purana ho jayega. Price/link wahi.
_BOOST_CARD = ("""
<div style="max-width:740px;margin:26px 0;padding:26px;border:2px solid #a855f7;border-radius:20px;background:linear-gradient(150deg,#2a1454,#101a2e)">
<h2 style="color:#fff;font-size:26px;margin:0 0 6px">🎉 New Year Boost — want the top spot today?</h2>
<p style="color:var(--lime);font-size:34px;font-weight:850;margin:0 0 10px">Boost — $5</p>
<p style="color:#c4b5fd;margin:0 0 18px">Boost from $5 till Jan 1 — your game at the top of the homepage, labelled Sponsored. Listing stays free. No guaranteed clicks — honest counted plays.</p>
""" if NY_SALE else """
<div style="max-width:740px;margin:26px 0;padding:26px;border:2px solid var(--lime);border-radius:20px;background:linear-gradient(135deg,#12260a,#0b1a10)">
<h2 style="color:#fff;font-size:26px;margin:0 0 6px">Want the top spot today?</h2>
<p style="color:var(--lime);font-size:34px;font-weight:850;margin:0 0 10px">Boost — $5</p>
<p style="color:#dbe7c8;margin:0 0 18px">Your game at the top of the homepage, labelled Sponsored. Listing stays free. No guaranteed clicks — honest counted plays.</p>
""") + """
<p style="margin:0 0 12px"><a class="btn big" href="https://www.paypal.com/ncp/payment/H4FX7BBWDV8N4" rel="noopener noreferrer">Boost my game — $5</a></p>
<p class="fine" style="margin:0">Or earn a discount: every 3 visitors you bring = Boost for $3 instead of $5.</p>
</div>
"""

# ---- /makers/ hub ----
b = _kit("""
<div class="crumbs"><a href="__BASE__/">Front page</a> / Makers</div>
<section class="hero"><h1>Maker promotion kit</h1>
<p>Your game is listed on Playpost Daily. Now let your own players bring the next ones — badge, widget, ready-made posts and a referral link, all free, all yours to share.</p>
<p><a class="btn big" href="__BASE__/submit/">Not listed yet? Submit free</a>
<a class="btn ghost" href="__BASE__/badge/">Get your badge</a></p></section>
<div class="plans">
<div class="plan"><h3>🏅 Listed badge</h3><p>A personalised badge for your site or README that links players to your Playpost page — and to their next daily game after yours.</p><a class="btn" href="__BASE__/badge/">Make my badge</a></div>
<div class="plan"><h3>🧩 Embed widget</h3><p>One line of code puts your game card — or today's five daily games — on your site, blog or link-in-bio page. Updates itself daily.</p><a class="btn" href="__BASE__/widget/">Get the widget</a></div>
<div class="plan"><h3>📣 Share kit</h3><p>Ready-to-post text for X, Threads, Bluesky and WhatsApp, plus a share card image with your game's artwork. Copy, post, done.</p><a class="btn" href="__BASE__/share-kit/">Open share kit</a></div>
<div class="plan"><h3>🎁 Maker Promo Pack</h3><p>Seven ready-to-copy question-hook posts for Threads, X, Bluesky and Pinterest — plus a poster image. Type your game name, copy, post.</p><a class="btn" href="__BASE__/promo-pack/">Make my promo pack</a></div>
<div class="plan"><h3>🚀 Launch Week</h3><p>Newly listed maker games race every week, ranked by real ❤️ votes. The top 3 wear the Game of the Week badge — share your race link.</p><a class="btn" href="__BASE__/launch-week/">See the race</a></div>
<div class="plan"><h3>🔗 Referral link — earn a Boost discount</h3><p>Invite players and fellow makers with your own link. Visits are counted honestly (once per session): every 3 visitors earn you a $2 discount — Boost for $3 instead of $5.</p><a class="btn" href="__BASE__/refer/">Get my link</a></div>
<div class="plan"><h3>🗞️ Press kit</h3><p>Logos, screenshots, one-line descriptions and polite outreach templates for blogs, newsletters and directories.</p><a class="btn" href="__BASE__/press-kit/">Press kit</a></div>
<div class="plan"><h3>⭐ Creator spotlight</h3><p>Tell the story behind your game. Spotlight features are free while Playpost grows — each week the maker whose link brought the most visitors gets the homepage spotlight.</p><a class="btn" href="__BASE__/spotlight/">Get featured</a></div>
</div>
<div class="prose"><h2>The 10-minute launch checklist</h2><ol style="margin:0 0 12px 20px;color:#c8d4e6">
<li><b>Minute 1–2:</b> put the <a href="__BASE__/badge/">badge</a> where players finish your puzzle — that is the moment they want one more game.</li>
<li><b>Minute 3–5:</b> add the <a href="__BASE__/widget/">widget</a> to your homepage or about page.</li>
<li><b>Minute 6–8:</b> post once from the <a href="__BASE__/share-kit/">share kit</a> on the platform where your players already are.</li>
<li><b>Minute 9–10:</b> send your <a href="__BASE__/refer/">referral link</a> to one fellow maker whose game deserves listing too.</li>
</ol>
<p>Why it works: daily-game players are collectors. Someone who finishes your puzzle at 8:04 is looking for the 8:05 game. Playpost is where that next game lives — __COUNT__ of them, including yours. Every badge and widget you place sends players into that loop, and the loop sends players back to every listed game, yours included.</p>
</div>
""") + _REWARD + _BOOST_CARD + _RULES
ld = [{"@context": "https://schema.org", "@type": "WebPage",
       "name": "Playpost Daily Maker Promotion Kit", "url": BASE + "/makers/",
       "description": "Free badge, embed widget, share kit, referral links and press kit for daily game makers listed on Playpost Daily. Share and earn a Boost discount: every 3 referral visitors earn $2 off."},
      breadcrumbs([("Front page", "/"), ("Makers", "/makers/")])]
write("makers/index.html", page(
    "Maker Promotion Kit — Badge, Widget & Share Tools | Playpost Daily",
    "Daily game makers: promote your Playpost Daily listing with a free badge, widget, ready-made posts and referral link — and earn a $2 Boost discount for visitors you bring.",
    "/makers/", b, ld,
    keywords="promote my daily game, game maker promotion, listed badge, embed widget, share kit, referral link"))
new_urls.append("/makers/")

# ---- /badge/ upgraded: personalised generator ----
b = _kit("""
<div class="crumbs"><a href="__BASE__/">Front page</a> / <a href="__BASE__/makers/">Makers</a> / Badge</div>
<section class="hero"><h1>The "Listed on Playpost Daily" badge</h1>
<p>Put it where players finish your puzzle. It links to your Playpost page, carries your referral tag, and sends finishers to their next daily game.</p></section>
<div class="prose">
__PICKER__
<label style="display:block;margin:10px 0"><b style="color:#fff">Style</b><br>
<select id="badge-theme" style="padding:11px 14px;border-radius:12px;margin-top:6px">
<option value="dark">Dark pill</option><option value="light">Light pill</option>
<option value="lime">Lime pill</option><option value="card">Card with artwork</option>
</select></label>
<h2>Preview</h2><p id="badge-preview" style="padding:18px;border:1px dashed var(--line);border-radius:16px"></p>
<h2>Copy this HTML into your site</h2>
<p><textarea id="badge-code" readonly rows="5" style="width:100%;padding:12px;border-radius:12px"></textarea></p>
<p><button class="btn" type="button" data-label="Copy badge HTML" onclick="ppCopy('badge-code',this)">Copy badge HTML</button>
<button class="btn ghost" type="button" id="badge-md-btn">Copy Markdown (README)</button>
<button class="btn ghost" type="button" id="badge-svg-btn">Download SVG</button></p>
<p class="fine">The link includes <code>ref=your-game</code> so visits from your badge are counted on your <a href="__BASE__/refer/">referral page</a>. Not listed yet? <a href="__BASE__/submit/">Submit your game — free</a>, then come back. Claiming or correcting a listing: open an issue on our <a href="https://github.com/dharmeshtal85-blip/playpost/issues" rel="noopener noreferrer">GitHub page</a>.</p>
</div>
<script>
(function(){
var BASE="__BASE__";
function badgeHtml(){
 var g=ppKitGame(),theme=document.getElementById("badge-theme").value;
 var slug=g?g.slug:"your-game",name=g?g.name:"Your Game";
 var url=BASE+(g?"/games/"+slug+"/":"/")+"?utm_source=maker_badge&utm_medium=badge&utm_campaign=maker_promotion&utm_content="+slug+"&ref="+slug;
 var logo=BASE+"/assets/logo-emblem.webp";
 if(theme==="card"){
  var thumb=g?BASE+"/assets/thumbs/"+slug+".webp":BASE+"/og-image-daily.png";
  return '<a href="'+url+'" target="_blank" rel="noopener noreferrer" style="display:inline-block;width:280px;background:#0b1220;color:#fff;text-decoration:none;font-family:Arial,sans-serif;border:2px solid #a3e635;border-radius:16px;overflow:hidden">'
   +'<img src="'+thumb+'" alt="'+name+' on Playpost Daily" width="280" height="175" style="display:block;width:100%;height:auto">'
   +'<span style="display:flex;align-items:center;gap:8px;padding:12px 14px;font-weight:700">'
   +'<img src="'+logo+'" alt="Playpost" width="24" height="24" style="border-radius:50%">'
   +name+' — listed on Playpost Daily</span></a>';}
 var styles={dark:"background:#0b1220;color:#fff;border:2px solid #a3e635",
  light:"background:#ffffff;color:#0b1220;border:2px solid #0b1220",
  lime:"background:#a3e635;color:#16260a;border:2px solid #a3e635"};
 return '<a href="'+url+'" target="_blank" rel="noopener noreferrer" style="display:inline-flex;align-items:center;gap:10px;'+styles[theme]
  +';text-decoration:none;font-family:Arial,sans-serif;font-weight:700;padding:10px 16px;border-radius:999px">'
  +'<img src="'+logo+'" alt="Playpost" width="28" height="28" style="border-radius:50%">'
  +(g?name+" — listed on Playpost Daily":"Listed on Playpost Daily — daily games")+'</a>';}
function render(){
 var h=badgeHtml();
 document.getElementById("badge-preview").innerHTML=h;
 document.getElementById("badge-code").value=h;}
document.addEventListener("pp-kit-game",render);
document.getElementById("badge-theme").addEventListener("change",render);
document.getElementById("badge-md-btn").addEventListener("click",function(){
 var g=ppKitGame(),slug=g?g.slug:"your-game";
 var md="[![Listed on Playpost Daily]("+BASE+"/assets/logo-emblem.webp)]("+BASE+(g?"/games/"+slug+"/":"/")
  +"?utm_source=maker_badge&utm_medium=readme&utm_campaign=maker_promotion&ref="+slug+")";
 if(navigator.clipboard)navigator.clipboard.writeText(md);
 this.textContent="Copied ✓";var b=this;setTimeout(function(){b.textContent="Copy Markdown (README)";},1800);});
document.getElementById("badge-svg-btn").addEventListener("click",function(){
 var g=ppKitGame(),name=(g?g.name:"Your Game").replace(/&/g,"&amp;").replace(/</g,"&lt;");
 var svg='<svg xmlns="http://www.w3.org/2000/svg" width="420" height="64" viewBox="0 0 420 64">'
  +'<rect width="420" height="64" rx="32" fill="#0b1220" stroke="#a3e635" stroke-width="3"/>'
  +'<circle cx="34" cy="32" r="17" fill="#a3e635"/><text x="34" y="40" font-family="Arial" font-size="20" font-weight="bold" fill="#16260a" text-anchor="middle">P</text>'
  +'<text x="62" y="40" font-family="Arial" font-size="19" font-weight="bold" fill="#ffffff">'+name+' — listed on Playpost Daily</text></svg>';
 var a=document.createElement("a");
 a.href=URL.createObjectURL(new Blob([svg],{type:"image/svg+xml"}));
 a.download="listed-on-playpost-badge.svg";document.body.appendChild(a);a.click();a.remove();});
render();})();
</script>
""").replace("__PICKER__", _kit(_PICKER)) + _REWARD_SHORT + _BOOST_CARD + _RULES
ld = [breadcrumbs([("Front page", "/"), ("Makers", "/makers/"), ("Listed badge", "/badge/")])]
write("badge/index.html", page(
    "Listed on Playpost Daily Badge for Game Makers | Playpost Daily",
    "Get a free personalised Listed on Playpost Daily badge for your daily game: pick your game, choose a style, copy the HTML, Markdown or SVG.",
    "/badge/", b, ld,
    keywords="listed on playpost badge, daily game badge, game maker badge, badge generator"))
new_urls.append("/badge/")

# ---- widget data + script + /widget/ + /embed/ ----
write("assets/widget-data.json", json.dumps({
    "base": BASE, "count": DAILY_COUNT,
    "games": [{"slug": g["slug"], "name": g["name"], "category": g["category"],
               "description": g["description"], "minutes": g["minutes"]}
              for g in GAMES]}, separators=(",", ":")))

_widget_js = r"""/* Playpost embed widget — free for listed makers.
   Usage:
   <div data-playpost-widget data-game="your-slug"></div>
   <div data-playpost-widget data-mode="today"></div>
   <script async src="__BASE__/assets/widget.js"></script>
   Optional: data-theme="light", data-ref="your-slug".
   No cookies, no tracking beyond the link's UTM/ref tags. */
(function(){
var BASE="__BASE__";
function esc(s){return String(s).replace(/[&<>"']/g,function(c){
 return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c];});}
function dropGames(games){
 try{var f=new Intl.DateTimeFormat("en-US",{timeZone:"America/Los_Angeles",
  year:"numeric",month:"2-digit",day:"2-digit",hour:"2-digit",hour12:false});
 var o={};f.formatToParts(new Date()).forEach(function(x){o[x.type]=x.value;});
 var d=new Date(Date.UTC(+o.year,+o.month-1,+o.day));
 if(+o.hour<6)d.setUTCDate(d.getUTCDate()-1);
 var seed=d.getUTCFullYear()*10000+(d.getUTCMonth()+1)*100+d.getUTCDate();
 var rnd=function(){seed=(seed*1103515245+12345)%2147483648;return seed/2147483648;};
 var pool=games.slice();
 for(var i=pool.length-1;i>0;i--){var j=Math.floor(rnd()*(i+1));
  var t=pool[i];pool[i]=pool[j];pool[j]=t;}
 return pool.slice(0,5);}catch(e){return games.slice(0,5);}}
function link(g,ref){
 return BASE+"/games/"+g.slug+"/?utm_source=maker_widget&utm_medium=embed"
  +"&utm_campaign=maker_promotion&utm_content="+encodeURIComponent(g.slug)
  +(ref?"&ref="+encodeURIComponent(ref):"");}
function card(g,ref,light){
 var bg=light?"#ffffff":"#0b1220",fg=light?"#0b1220":"#ffffff",
     mut=light?"#475569":"#9fb0c7",line=light?"#e2e8f0":"#1f2d4a";
 return '<a href="'+link(g,ref)+'" target="_blank" rel="noopener noreferrer" style="display:flex;gap:12px;align-items:center;'
  +'background:'+bg+';color:'+fg+';text-decoration:none;font-family:Arial,Helvetica,sans-serif;'
  +'border:1px solid '+line+';border-radius:14px;padding:10px;max-width:420px">'
  +'<img src="'+BASE+'/assets/thumbs/'+g.slug+'.webp" alt="" width="96" height="60" loading="lazy" '
  +'style="width:96px;height:60px;object-fit:cover;border-radius:9px;flex:0 0 auto">'
  +'<span style="min-width:0"><b style="display:block;font-size:16px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">'
  +esc(g.name)+'</b><span style="display:block;font-size:13px;color:'+mut+';margin-top:2px">'
  +esc(g.category)+' · ~'+g.minutes+' min · free daily game</span>'
  +'<span style="display:inline-block;margin-top:7px;background:#a3e635;color:#16260a;font-weight:800;'
  +'font-size:13px;padding:5px 14px;border-radius:999px">Play today &#8599;</span></span></a>';}
function render(el,data){
 var light=el.getAttribute("data-theme")==="light";
 var ref=el.getAttribute("data-ref")||el.getAttribute("data-game")||"";
 var mode=el.getAttribute("data-mode")||(el.getAttribute("data-game")?"game":"today");
 var html="";
 if(mode==="today"){
  var games=dropGames(data.games);
  html='<div style="font-family:Arial,Helvetica,sans-serif;max-width:420px">'
   +'<div style="font-weight:900;font-size:15px;margin-bottom:8px;color:'+(light?"#0b1220":"#ffffff")+'">'
   +'Today&#8217;s 5 daily games</div>'
   +games.map(function(g){return '<div style="margin-bottom:8px">'+card(g,ref,light)+'</div>';}).join("")
   +'<a href="'+BASE+'/today/?utm_source=maker_widget&utm_medium=embed&utm_campaign=maker_promotion'
   +(ref?"&ref="+encodeURIComponent(ref):"")+'" target="_blank" rel="noopener noreferrer" '
   +'style="font-size:13px;font-weight:700;color:'+(light?"#3f6212":"#a3e635")+'">More on Playpost &#8594;</a></div>';
 }else{
  var slug=el.getAttribute("data-game"),g=null;
  for(var i=0;i<data.games.length;i++)if(data.games[i].slug===slug)g=data.games[i];
  if(!g)g=data.games[0];
  html=card(g,ref,light)
   +'<div style="font-family:Arial,Helvetica,sans-serif;font-size:12px;margin-top:6px">'
   +'<a href="'+BASE+'/?utm_source=maker_widget&utm_medium=embed&utm_campaign=maker_promotion'
   +(ref?"&ref="+encodeURIComponent(ref):"")+'" target="_blank" rel="noopener noreferrer" '
   +'style="color:'+(light?"#3f6212":"#a3e635")+';font-weight:700">Listed on Playpost Daily — '
   +data.count+' free daily games</a></div>';
 }
 el.innerHTML=html;}
function init(){
 var els=document.querySelectorAll("[data-playpost-widget]");
 if(!els.length)return;
 fetch(BASE+"/assets/widget-data.json").then(function(r){return r.json();})
  .then(function(data){els.forEach(function(el){render(el,data);});})
  .catch(function(){els.forEach(function(el){
   el.innerHTML='<a href="'+BASE+'/" target="_blank" rel="noopener noreferrer">Playpost — free daily games</a>';});});}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",init);
else init();
})();
"""
write("assets/widget.js", _widget_js.replace("__BASE__", BASE))

b = _kit("""
<div class="crumbs"><a href="__BASE__/">Front page</a> / <a href="__BASE__/makers/">Makers</a> / Widget</div>
<section class="hero"><h1>Embed widget for makers</h1>
<p>One line of code. Your game card — or today's five daily games, refreshed every morning — on your site, blog or link-in-bio page. No cookies, no account, updates itself.</p></section>
<div class="prose">
__PICKER__
<label style="display:block;margin:10px 0"><b style="color:#fff">Widget type</b><br>
<select id="widget-mode" style="padding:11px 14px;border-radius:12px;margin-top:6px">
<option value="game">My game card</option>
<option value="today">Today's 5 daily games</option></select>
<select id="widget-theme" style="padding:11px 14px;border-radius:12px;margin-top:6px">
<option value="dark">Dark</option><option value="light">Light</option></select></label>
<h2>Preview</h2>
<div id="widget-preview" style="padding:18px;border:1px dashed var(--line);border-radius:16px"></div>
<h2>Copy this into your page</h2>
<p><textarea id="widget-code" readonly rows="4" style="width:100%;padding:12px;border-radius:12px"></textarea></p>
<p><button class="btn" type="button" data-label="Copy widget code" onclick="ppCopy('widget-code',this)">Copy widget code</button></p>
<h2>No JavaScript? Use the iframe</h2>
<p><textarea id="widget-iframe" readonly rows="3" style="width:100%;padding:12px;border-radius:12px"></textarea></p>
<p><button class="btn ghost" type="button" data-label="Copy iframe code" onclick="ppCopy('widget-iframe',this)">Copy iframe code</button></p>
<p class="fine">Works on WordPress, Ghost, Substack embeds that allow HTML, GitHub Pages and plain HTML. Links carry your referral tag, counted on your <a href="__BASE__/refer/">referral page</a>.</p>
</div>
<script>
(function(){
var BASE="__BASE__";
function attrs(){
 var g=ppKitGame(),slug=g?g.slug:"your-game";
 var mode=document.getElementById("widget-mode").value;
 var theme=document.getElementById("widget-theme").value;
 return {slug:slug,mode:mode,theme:theme};}
function render(){
 var a=attrs();
 var div='<div data-playpost-widget data-mode="'+a.mode+'" data-game="'+a.slug
  +'" data-theme="'+a.theme+'" data-ref="'+a.slug+'"></div>';
 document.getElementById("widget-code").value=div
  +'\\n<script async src="'+BASE+'/assets/widget.js"><\\/script>';
 document.getElementById("widget-iframe").value=
  '<iframe src="'+BASE+'/embed/?mode='+a.mode+'&game='+a.slug+'&theme='+a.theme+'&ref='+a.slug
  +'" width="440" height="'+(a.mode==="today"?560:150)+'" style="border:0;max-width:100%" '
  +'loading="lazy" title="Playpost daily games"></iframe>';
 var p=document.getElementById("widget-preview");
 p.innerHTML=div;
 var s=document.createElement("script");s.src=BASE+"/assets/widget.js";p.appendChild(s);}
document.addEventListener("pp-kit-game",render);
document.getElementById("widget-mode").addEventListener("change",render);
document.getElementById("widget-theme").addEventListener("change",render);
render();})();
</script>
""").replace("__PICKER__", _kit(_PICKER)) + _RULES
ld = [breadcrumbs([("Front page", "/"), ("Makers", "/makers/"), ("Embed widget", "/widget/")])]
write("widget/index.html", page(
    "Embed Widget for Daily Game Makers | Playpost Daily",
    "Free embed widget for listed makers: your game card or today's five daily games on your own site, one line of code, no cookies.",
    "/widget/", b, ld,
    keywords="daily game widget, embed game card, maker widget, playpost widget"))
new_urls.append("/widget/")

_embed = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,follow">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: https:; connect-src 'self' https:; object-src 'none'; base-uri 'self'; upgrade-insecure-requests">
<title>Playpost widget</title>
<style>body{margin:8px;background:transparent;font-family:Arial,Helvetica,sans-serif}</style>
</head><body>
<div id="w"></div>
<script>
(function(){var q=new URLSearchParams(location.search);
var el=document.getElementById("w");
el.setAttribute("data-playpost-widget","");
el.setAttribute("data-mode",q.get("mode")==="today"?"today":"game");
if(q.get("game"))el.setAttribute("data-game",q.get("game"));
if(q.get("theme")==="light")el.setAttribute("data-theme","light");
if(q.get("ref"))el.setAttribute("data-ref",q.get("ref"));})();
</script>
<script async src="__BASE__/assets/widget.js"></script>
</body></html>
"""
write("embed/index.html", _embed.replace("__BASE__", BASE))

# ---- /share-kit/ ----
b = _kit("""
<div class="crumbs"><a href="__BASE__/">Front page</a> / <a href="__BASE__/makers/">Makers</a> / Share kit</div>
<section class="hero"><h1>Share kit — ready-made posts</h1>
<p>Pick your game, pick a platform, copy, post. Honest maker disclosure is baked into every template.</p></section>
<div class="prose">
__PICKER__
<label style="display:block;margin:10px 0"><b style="color:#fff">Angle</b><br>
<select id="share-angle" style="padding:11px 14px;border-radius:12px;margin-top:6px">
<option value="listed">Just listed</option>
<option value="morning">Morning ritual</option>
<option value="challenge">Challenge your players</option>
<option value="collection">Part of a set</option>
</select></label>
<h2>Your post</h2>
<p><textarea id="share-text" readonly rows="5" style="width:100%;padding:12px;border-radius:12px"></textarea></p>
<p><button class="btn" type="button" data-label="Copy post" onclick="ppCopy('share-text',this)">Copy post</button>
<a class="btn ghost" id="share-x" target="_blank" rel="noopener noreferrer">Post on X</a>
<a class="btn ghost" id="share-threads" target="_blank" rel="noopener noreferrer">Threads</a>
<a class="btn ghost" id="share-bluesky" target="_blank" rel="noopener noreferrer">Bluesky</a>
<a class="btn ghost" id="share-wa" target="_blank" rel="noopener noreferrer">WhatsApp</a></p>
<h2>Share card image</h2>
<p>A 1200×630 card with your game's own artwork — attach it to the post.</p>
<p><button class="btn" type="button" id="share-card-btn">Download share card (PNG)</button></p>
<p class="fine">Post where your players already follow you, once per platform per announcement. Repeating the same post daily reads as spam and gets muted — a fresh angle each week beats volume. Want a whole week of posts at once? The <a href="__BASE__/promo-pack/">Maker Promo Pack</a> writes 7 question-hook posts (Threads, X, Bluesky, Pinterest) plus a poster image from just your game name and category.</p>
</div>
<script>
(function(){
var BASE="__BASE__";
function link(g,src){return BASE+"/games/"+g.slug+"/?utm_source="+src
 +"&utm_medium=social&utm_campaign=maker_share&utm_content="+g.slug+"&ref="+g.slug;}
function text(){
 var g=ppKitGame();if(!g)return "Pick your game above and your post appears here.";
 var angle=document.getElementById("share-angle").value;
 var url=link(g,"maker_share");
 var lines={
  listed:"🎮 My daily game "+g.name+" is now listed on Playpost Daily, alongside __COUNT__ free daily games. One puzzle a day, ~"+g.minutes+" minutes, no sign-up. Play today's: "+url,
  morning:"☕ Morning ritual update: "+g.name+" (my daily "+g.category.toLowerCase()+" game) is on Playpost now. Finish it, then find your next puzzle in the same place: "+url,
  challenge:"🏆 Today's "+g.name+" puzzle is live — I made it, so no spoilers from me. Beat it, then keep the streak going with more daily games on Playpost Daily: "+url,
  collection:"🧩 "+g.name+" is part of my daily set on Playpost — free "+g.category.toLowerCase()+" puzzle every morning, plus __COUNT__ more daily games when you want one more: "+url};
 return lines[angle];}
function render(){
 var t=text(),g=ppKitGame();
 document.getElementById("share-text").value=t;
 var enc=encodeURIComponent(t);
 document.getElementById("share-x").href="https://twitter.com/intent/tweet?text="+enc;
 document.getElementById("share-threads").href="https://www.threads.net/intent/post?text="+enc;
 document.getElementById("share-bluesky").href="https://bsky.app/intent/compose?text="+enc;
 document.getElementById("share-wa").href="https://wa.me/?text="+enc;}
document.addEventListener("pp-kit-game",render);
document.getElementById("share-angle").addEventListener("change",render);
document.getElementById("share-card-btn").addEventListener("click",function(){
 var g=ppKitGame();if(!g)return;
 var c=document.createElement("canvas");c.width=1200;c.height=630;
 var x=c.getContext("2d");
 x.fillStyle="#070b14";x.fillRect(0,0,1200,630);
 var grad=x.createLinearGradient(0,0,1200,630);
 grad.addColorStop(0,"#14264a");grad.addColorStop(1,"#070b14");
 x.fillStyle=grad;x.fillRect(0,0,1200,630);
 function rr(a,b,w,h,r){x.beginPath();x.moveTo(a+r,b);
  x.arcTo(a+w,b,a+w,b+h,r);x.arcTo(a+w,b+h,a,b+h,r);
  x.arcTo(a,b+h,a,b,r);x.arcTo(a,b,a+w,b,r);x.closePath();}
 function finish(){
  x.fillStyle="#a3e635";x.font="800 40px Arial";x.fillText("PLAYPOST",64,96);
  x.fillStyle="#ffffff";x.font="800 74px Arial";
  var name=g.name;while(x.measureText(name).width>640&&name.length>4)name=name.slice(0,-1);
  x.fillText(name,64,220);
  x.fillStyle="#9fb0c7";x.font="400 36px Arial";
  x.fillText(g.category+" · ~"+g.minutes+" min · one puzzle a day",64,286);
  x.fillStyle="#a3e635";rr(64,340,300,72,36);x.fill();
  x.fillStyle="#16260a";x.font="800 34px Arial";x.fillText("Play today →",104,388);
  x.fillStyle="#ffffff";x.font="700 30px Arial";
  x.fillText("dharmeshtal85-blip.github.io/playpost",64,560);
  c.toBlob(function(blob){if(!blob)return;
   var a=document.createElement("a");a.href=URL.createObjectURL(blob);
   a.download=g.slug+"-on-playpost.png";document.body.appendChild(a);a.click();a.remove();
  },"image/png");}
 var loaded=0;
 function one(){if(++loaded>=2)finish();}
 var img=new Image();
 img.onload=function(){x.save();rr(760,90,380,238,20);x.clip();
  x.drawImage(img,760,90,380,238);x.restore();
  x.strokeStyle="#a3e635";x.lineWidth=3;rr(760,90,380,238,20);x.stroke();one();};
 img.onerror=one;img.src=BASE+"/assets/thumbs/"+g.slug+".webp";
 var logo=new Image();
 logo.onload=function(){x.save();rr(1052,470,96,96,20);x.clip();
  x.drawImage(logo,1052,470,96,96);x.restore();one();};
 logo.onerror=one;logo.src=BASE+"/assets/logo-emblem.webp";});
render();})();
</script>
""").replace("__PICKER__", _kit(_PICKER)) + _REWARD_SHORT + _BOOST_CARD + _RULES
ld = [breadcrumbs([("Front page", "/"), ("Makers", "/makers/"), ("Share kit", "/share-kit/")])]
write("share-kit/index.html", page(
    "Share Kit for Daily Game Makers | Playpost Daily",
    "Ready-made social posts and a share card image for makers listed on Playpost Daily: X, Threads, Bluesky and WhatsApp templates with honest disclosure.",
    "/share-kit/", b, ld,
    keywords="share my game, social post templates, game promotion kit, share card"))
new_urls.append("/share-kit/")

# ---- /refer/ ----
b = _kit("""
<div class="crumbs"><a href="__BASE__/">Front page</a> / <a href="__BASE__/makers/">Makers</a> / Referral</div>
<section class="hero"><h1>Your referral link</h1>
<p>Invite players to your listing and fellow makers to submit — with a link that carries your name. Visits are counted honestly: once per browser session, no cookies, no fake numbers. And they earn you a discount: <b>every 3 visitors = $2 off Boost</b> — $3 instead of $5.</p></section>
<div class="prose">
__PICKER__
<h2>Invite players (to your game page)</h2>
<p><textarea id="ref-player" readonly rows="2" style="width:100%;padding:12px;border-radius:12px"></textarea></p>
<p><button class="btn" type="button" data-label="Copy player link" onclick="ppCopy('ref-player',this)">Copy player link</button></p>
<h2>Invite a fellow maker (to submit free)</h2>
<p><textarea id="ref-maker" readonly rows="2" style="width:100%;padding:12px;border-radius:12px"></textarea></p>
<p><button class="btn" type="button" data-label="Copy maker invite link" onclick="ppCopy('ref-maker',this)">Copy maker invite link</button></p>
<h2>Your reward balance</h2>
<p id="ref-count" role="status">Pick your game above — or type its slug (the last part of its Playpost page address) — to see your referral visitors and earned discounts.</p>
<p class="fine"><b>How it works:</b> every 3 visitors who arrive through your badge, widget, share posts or referral link earn you a <b>$2 discount</b> — Boost (20 counted plays in the Sponsored rotation at the top of the homepage) for $3 instead of $5. The maker whose link brings the most visitors each week is featured in the homepage <a href="__BASE__/spotlight/">Creator Spotlight</a>. We check the counters by hand each week and send your discounted payment link — it is not instant or automatic. We promise the top placement after payment, never a guaranteed number of clicks. Listing stays free; paid Boost is optional on the <a href="__BASE__/advertise/">advertise page</a>.</p>
</div>
<script>
(function(){
var BASE="__BASE__";
function render(){
 var g=ppKitGame(),slug=g?g.slug:"your-game";
 document.getElementById("ref-player").value=BASE+(g?"/games/"+slug+"/":"/")
  +"?utm_source=maker_referral&utm_medium=link&utm_campaign=maker_promotion&ref="+slug;
 document.getElementById("ref-maker").value=BASE+"/submit/?utm_source=maker_referral"
  +"&utm_medium=link&utm_campaign=maker_invite&ref="+slug;
 var note=document.getElementById("ref-count");
 if(!g){note.textContent="Pick your game above — or type its slug — to see your referral visitors and earned discounts.";return;}
 note.textContent="Checking your count…";
 fetch("https://abacus.jasoncameron.dev/info/playpost-dharmesh/ref-"+slug)
  .then(function(r){return r.json();})
  .then(function(d){var n=(d&&d.value>0)?d.value:0;
   var earned=Math.floor(n/3),next=3-(n%3);
   note.innerHTML="<b style='color:#fff;font-size:22px'>"+n+"</b> referral visitor"+(n===1?"":"s")
    +" counted so far &nbsp;·&nbsp; <b style='color:var(--lime);font-size:22px'>"+earned+"</b> $2 discount"+(earned===1?"":"s")+" earned (Boost $3 instead of $5)"
    +" earned<br><span class='fine'>"+(n===0
      ?"Share your badge, widget or a post — your first 3 visitors earn your first $2 discount."
      :"Next $2 discount in "+next+" more visitor"+(next===1?"":"s")+". Discounts are confirmed by hand in our weekly check.")
    +"</span>";})
  .catch(function(){note.textContent="Count unavailable right now — your links still work.";});}
document.addEventListener("pp-kit-game",render);
render();})();
</script>
""").replace("__PICKER__", _kit(_PICKER)) + _BOOST_CARD + _RULES
ld = [breadcrumbs([("Front page", "/"), ("Makers", "/makers/"), ("Referral link", "/refer/")])]
write("refer/index.html", page(
    "Maker Referral Link — Invite Players & Makers | Playpost Daily",
    "Get your Playpost referral link and earn a Boost discount: every 3 visitors you bring earn $2 off — Boost for $3 instead of $5. Honest once-per-session counts.",
    "/refer/", b, ld,
    keywords="maker referral link, earn boost discount, invite players, refer a game maker"))
new_urls.append("/refer/")

# ---- /press-kit/ ----
b = _kit("""
<div class="crumbs"><a href="__BASE__/">Front page</a> / <a href="__BASE__/makers/">Makers</a> / Press kit</div>
<section class="hero"><h1>Press & outreach kit</h1>
<p>Everything a blog, newsletter or directory needs to write about Playpost Daily — and polite templates for makers introducing their own game.</p></section>
<div class="prose">
<h2>Fact sheet</h2><ul>
<li><b>What:</b> Playpost Daily — a directory of __COUNT__ free daily games in one place. Every daily game. One stop.</li>
<li><b>How it works:</b> players browse sections (word, geography, logic, trivia, sports, movies, music, fandom), tap Play, and land on the maker's own site. Playpost never hosts or copies games.</li>
<li><b>Drops:</b> new listings twice a day, 6 AM &amp; 6 PM Pacific. Listing is always free for makers; only Boost promotion is paid, and Boost payments are live through PayPal.</li>
<li><b>Languages:</b> English, Deutsch, Español, हिन्दी, Português, Français, Italiano, Nederlands, 日本語.</li>
<li><b>Honest numbers:</b> play counts, upvotes and ratings are real counters from zero — never seeded or faked. Sponsored spots are always labelled.</li>
<li><b>Contact:</b> GitHub issues on <a href="https://github.com/dharmeshtal85-blip/playpost/issues" rel="noopener noreferrer">github.com/dharmeshtal85-blip/playpost</a>, X <a href="https://x.com/DharmeshTay87" rel="noopener noreferrer">@DharmeshTay87</a>, Threads <a href="https://www.threads.com/@sherplay.gamer.free" rel="noopener noreferrer">@sherplay.gamer.free</a>.</li>
</ul>
<h2>Boilerplate (copy freely)</h2>
<p><textarea id="press-boiler" readonly rows="4" style="width:100%;padding:12px;border-radius:12px">Playpost Daily is a free directory of __COUNT__ daily games — word puzzles, geography, trivia, logic and more — organised like a morning paper. Every game plays free in the browser on its maker's own site, with new listings dropping twice a day. Every daily game. One stop.</textarea></p>
<p><button class="btn" type="button" data-label="Copy boilerplate" onclick="ppCopy('press-boiler',this)">Copy boilerplate</button></p>
<h2>Logos & images</h2>
<p><a class="btn ghost" href="__BASE__/assets/logo-emblem.webp" download>Logo emblem (WebP)</a>
<a class="btn ghost" href="__BASE__/icon-512.png" download>App icon 512 (PNG)</a>
<a class="btn ghost" href="__BASE__/og-image-daily.png" download>Share image 1200×630 (PNG)</a></p>
<p class="fine">Use the logo to link to Playpost Daily or to show your game is listed. Do not redraw it or imply Playpost owns or endorses your game.</p>
<h2>Outreach templates (for makers)</h2>
<p>Write to people who already cover daily games or already follow you. One personal line beats a blast — and always say the game is yours.</p>
<h3>To a newsletter / blog</h3>
<p><textarea id="press-mail" readonly rows="7" style="width:100%;padding:12px;border-radius:12px">Subject: A daily game your readers might like — [Your Game]

Hi [Name], I make [Your Game], a free daily [category] puzzle (~[X] minutes, one puzzle a day, no sign-up). It is listed on Playpost Daily alongside __COUNT__ daily games: [your Playpost link]

No ask beyond a look — if it fits a future roundup, I would be grateful. Happy to share how it is made or what players do with it.

Thanks for covering daily games either way,
[Your name]</textarea></p>
<p><button class="btn" type="button" data-label="Copy email template" onclick="ppCopy('press-mail',this)">Copy email template</button></p>
<h3>To a fellow maker</h3>
<p><textarea id="press-dm" readonly rows="4" style="width:100%;padding:12px;border-radius:12px">Hi [Name] — my daily game just got listed free on Playpost Daily (a directory of __COUNT__ daily games, drops twice a day). Yours would fit right in: __BASE__/submit/ — two minutes, no fee. The badge/widget kit is handy too: __BASE__/makers/</textarea></p>
<p><button class="btn" type="button" data-label="Copy DM template" onclick="ppCopy('press-dm',this)">Copy DM template</button></p>
</div>
<script>
function ppCopy(id,btn){var t=document.getElementById(id);t.select();
 if(navigator.clipboard)navigator.clipboard.writeText(t.value);
 btn.textContent="Copied ✓";setTimeout(function(){btn.textContent=btn.getAttribute("data-label")||"Copy";},1800);}
</script>
""") + _RULES
ld = [breadcrumbs([("Front page", "/"), ("Makers", "/makers/"), ("Press kit", "/press-kit/")])]
write("press-kit/index.html", page(
    "Press Kit — Playpost Daily, Daily Games Directory",
    "Playpost Daily press kit: fact sheet, boilerplate, logos and polite outreach templates for blogs, newsletters, directories and game makers.",
    "/press-kit/", b, ld,
    keywords="playpost press kit, daily games directory press, media kit"))
new_urls.append("/press-kit/")

# ---- /promo-pack/ (2026-12-24): 7 ready-to-copy posts + poster ----
# Template-based, runs entirely in the maker's browser: no AI API, no
# account, no auto-posting. Honest wording throughout — ready posts, never
# guaranteed players/plays. Listing stays free; Boost mentioned as optional.
_promo_cats = [c for c in CATS if c != "Action"]
_promo_opts = "".join(f'<option value="{esc(c)}">{esc(c)}</option>' for c in _promo_cats)
b = _kit("""
<div class="crumbs"><a href="__BASE__/">Front page</a> / <a href="__BASE__/makers/">Makers</a> / Promo pack</div>
<section class="hero"><h1>🎁 Maker Promo Pack — 7 posts, ready to copy</h1>
<p>Type your game name, pick its category, paste your Playpost page link (or just your slug). You get seven question-hook posts for Threads, X, Bluesky and Pinterest, plus a poster image — copy, post where your players already follow you, done. Free, no account, nothing posts itself.</p></section>
<div class="prose">
<label style="display:block;margin:14px 0 6px"><b style="color:#fff">Your game name</b><br>
<input id="pp-name" list="pp-games" type="text" maxlength="60" autocomplete="off" placeholder="e.g. WordJump" style="width:100%;max-width:520px;padding:13px 16px;border-radius:12px;margin-top:6px">
<datalist id="pp-games"></datalist></label>
<label style="display:block;margin:14px 0 6px"><b style="color:#fff">Category</b><br>
<select id="pp-cat" style="padding:12px 14px;border-radius:12px;margin-top:6px">__CATOPTS__</select></label>
<label style="display:block;margin:14px 0 6px"><b style="color:#fff">Your Playpost page URL — or just your slug</b><br>
<input id="pp-url" type="text" maxlength="200" autocomplete="off" placeholder="wordjump  —  or  __BASE__/games/wordjump/" style="width:100%;max-width:520px;padding:13px 16px;border-radius:12px;margin-top:6px"></label>
<p class="fine" id="pp-note" role="status">Fill the three boxes and your 7 posts appear below. Not listed yet? <a href="__BASE__/submit/">Submit your game free first</a> — listing is always free.</p>
<div id="pp-posts"></div>
<h2>Poster image</h2>
<p>A 1200×630 poster with your game name and category — attach it to any of the posts above.</p>
<p><button class="btn" type="button" id="pp-poster">Download poster (PNG)</button></p>
<h2>Honest fine print</h2>
<p>These are ready-made posts, not a promise: no tool can guarantee players, clicks or plays, and we never claim otherwise. What the pack does is save you the blank-page hour — a playable question, a reply invite, and a tracked link so you can see visits arrive. Post once per platform, say the game is yours, and reply to everyone who answers. Want the top spot on the homepage as well? Optional <a href="__BASE__/advertise/">Boost starts at $5</a> — placement promised, clicks never guaranteed. Listing itself is always free.</p>
</div>
<style>
.pp-post{border:1px solid var(--line);background:var(--surface);border-radius:16px;padding:16px;margin:14px 0}
.pp-post h3{margin:0 0 8px;color:#fff;font-size:16px}
.pp-post textarea{width:100%;border-radius:12px;padding:12px}
.pp-meta{display:flex;gap:10px;align-items:center;margin-top:10px;flex-wrap:wrap}
.pp-count{color:var(--faint);font-size:13px}.pp-count.over{color:#f87171;font-weight:800}
</style>
<script src="__BASE__/assets/games-data.js"></script>
<script>
(function(){
var BASE="__BASE__";
var nameEl=document.getElementById("pp-name"),catEl=document.getElementById("pp-cat"),
    urlEl=document.getElementById("pp-url"),note=document.getElementById("pp-note"),
    box=document.getElementById("pp-posts");
var dl=document.getElementById("pp-games");
if(window.PP_GAMES)PP_GAMES.forEach(function(g){var o=document.createElement("option");o.value=g.name;dl.appendChild(o);});
var Q={
"Word":"Can you find today's hidden word before your coffee goes cold?",
"Trivia and guessing":"How many of today's questions can you get right — no Googling?",
"Logic":"Today's grid has exactly one solution. Can you find it without guessing?",
"Geography":"Can you name today's place from the clues alone?",
"Movies and music":"One frame, one guess — can you name today's film?",
"Fandom":"True fans only: can you guess today's character from the first clue?",
"Sports":"Can you fill today's grid without a single wrong pick?",
"Rare answers":"Everyone says the obvious answer. Can you think of the rare one?",
"Arcade":"Sixty seconds, one daily challenge — what score can you post?"};
function slugOf(){var v=(urlEl.value||"").trim();
 var m=v.match(/\\/games\\/([a-z0-9-]+)/i);if(m)return m[1].toLowerCase();
 if(/^[a-z0-9-]+$/i.test(v))return v.toLowerCase();return "";}
function link(src){var v=(urlEl.value||"").trim(),slug=slugOf(),u;
 if(slug)u=BASE+"/games/"+slug+"/";
 else if(/^https?:\\/\\//i.test(v))u=v;
 else u=BASE+"/";
 return u+(u.indexOf("?")===-1?"?":"&")+"utm_source="+src+"&utm_medium=social&utm_campaign=maker_promo_pack"+(slug?"&ref="+slug:"");}
function posts(name,cat){
 var q=Q[cat]||"Can you beat today's puzzle?";
 var c=cat.toLowerCase();
 return [
 {p:"Threads",src:"threads",t:q+"\\n\\nThat's today's "+name+" — my free daily "+c+" game, one puzzle a day, no sign-up. Play it, then reply with your score (no spoilers!): "+link("threads")},
 {p:"X",src:"x",t:q+"\\n\\nToday's "+name+" is live — my free daily "+c+" game on Playpost Daily. Reply with your score 👇 "+link("x")},
 {p:"Bluesky",src:"bluesky",t:"Morning puzzle check ☕ "+q+"\\n\\nI made "+name+", a free daily "+c+" game — one puzzle a day in your browser. Try today's and tell me how you did: "+link("bluesky")},
 {p:"Pinterest",src:"pinterest",t:name+" — free daily "+c+" game. "+q+" One fresh puzzle every day, plays in your browser, no download and no sign-up. Save this pin for your morning routine and play today's: "+link("pinterest")},
 {p:"Threads",src:"threads",t:"Honest question: how long did today's "+name+" take you?\\n\\nIt's my daily "+c+" game — most people finish with their coffee. Beat it and reply with your time: "+link("threads")},
 {p:"X",src:"x",t:"New daily game alert 🚀 "+name+" just joined Playpost Daily alongside __COUNT__ free daily games. "+q+" "+link("x")},
 {p:"Pinterest",src:"pinterest",t:"Your next morning ritual: "+name+", a free daily "+c+" puzzle. "+q+" New puzzle every day, phone-friendly, no app to install. Play today's here: "+link("pinterest")}];}
function render(){
 var name=(nameEl.value||"").trim(),cat=catEl.value;
 if(!name||!(urlEl.value||"").trim()){box.innerHTML="";
  note.textContent="Fill the three boxes and your 7 posts appear below. Not listed yet? Listing is always free — submit first, then come back.";return;}
 note.innerHTML="✓ 7 posts ready for <b>"+ppEsc(name)+"</b>. Copy one, post it where your players already are, and reply to everyone who answers. One post per platform — repeats read as spam.";
 box.innerHTML=posts(name,cat).map(function(x,i){
  var over=x.p==="X"&&x.t.length>280;
  return '<div class="pp-post"><h3>Post '+(i+1)+' · '+x.p+'</h3>'+
  '<textarea readonly rows="5" id="pp-post-'+i+'">'+ppEsc(x.t)+'</textarea>'+
  '<div class="pp-meta"><button class="btn" type="button" data-copy-post="'+i+'">Copy post</button>'+
  '<span class="pp-count'+(over?" over":"")+'">'+x.t.length+' characters'+(x.p==="X"?" / 280 for X":"")+'</span></div></div>';}).join("");}
box.addEventListener("click",function(e){var b=e.target.closest("[data-copy-post]");if(!b)return;
 var t=document.getElementById("pp-post-"+b.getAttribute("data-copy-post"));t.select();
 if(navigator.clipboard)navigator.clipboard.writeText(t.value);
 b.textContent="Copied ✓";setTimeout(function(){b.textContent="Copy post";},1800);});
function autofill(){var v=(nameEl.value||"").trim().toLowerCase();if(!window.PP_GAMES||!v)return;
 for(var i=0;i<PP_GAMES.length;i++){var g=PP_GAMES[i];
  if(g.name.toLowerCase()===v){catEl.value=g.category;
   if(!(urlEl.value||"").trim())urlEl.value=g.slug;break;}}}
[nameEl,catEl,urlEl].forEach(function(el){el.addEventListener("input",function(){autofill();render();});
 el.addEventListener("change",function(){autofill();render();});});
var q=new URLSearchParams(location.search).get("game");
if(q&&window.PP_GAMES){for(var i=0;i<PP_GAMES.length;i++){if(PP_GAMES[i].slug===q){
 nameEl.value=PP_GAMES[i].name;catEl.value=PP_GAMES[i].category;urlEl.value=q;break;}}}
render();
document.getElementById("pp-poster").addEventListener("click",function(){
 var name=(nameEl.value||"").trim()||"My Daily Game",cat=catEl.value,slug=slugOf();
 var c=document.createElement("canvas");c.width=1200;c.height=630;var x=c.getContext("2d");
 var grad=x.createLinearGradient(0,0,1200,630);
 grad.addColorStop(0,"#14264a");grad.addColorStop(1,"#070b14");
 x.fillStyle=grad;x.fillRect(0,0,1200,630);
 function rr(a,b2,w,h,r){x.beginPath();x.moveTo(a+r,b2);
  x.arcTo(a+w,b2,a+w,b2+h,r);x.arcTo(a+w,b2+h,a,b2+h,r);
  x.arcTo(a,b2+h,a,b2,r);x.arcTo(a,b2,a+w,b2,r);x.closePath();}
 function finish(){
  x.fillStyle="#a3e635";x.font="800 40px Arial";x.fillText("PLAYPOST DAILY",64,96);
  x.fillStyle="#ffffff";x.font="800 76px Arial";
  var n=name;while(x.measureText(n).width>660&&n.length>4)n=n.slice(0,-1);
  x.fillText(n,64,224);
  x.fillStyle="#9fb0c7";x.font="400 36px Arial";
  x.fillText(cat+" · one puzzle a day · free",64,290);
  x.font="400 32px Arial";
  var question=Q[cat]||"Can you beat today's puzzle?",words=question.split(" "),line="",yy=356;
  words.forEach(function(w){if(x.measureText(line+" "+w).width>640){x.fillText(line,64,yy);yy+=44;line=w;}
   else line=line?line+" "+w:w;});
  if(line)x.fillText(line,64,yy);
  x.fillStyle="#a3e635";rr(64,470,300,72,36);x.fill();
  x.fillStyle="#16260a";x.font="800 34px Arial";x.fillText("Play today →",104,518);
  x.fillStyle="#ffffff";x.font="700 28px Arial";
  x.fillText("dharmeshtal85-blip.github.io/playpost",64,592);
  c.toBlob(function(blob){if(!blob)return;
   var a=document.createElement("a");a.href=URL.createObjectURL(blob);
   a.download=(slug||"my-game")+"-promo-poster.png";
   document.body.appendChild(a);a.click();a.remove();},"image/png");}
 if(slug){var img=new Image();
  img.onload=function(){x.save();rr(760,90,380,238,20);x.clip();
   x.drawImage(img,760,90,380,238);x.restore();
   x.strokeStyle="#a3e635";x.lineWidth=3;rr(760,90,380,238,20);x.stroke();finish();};
  img.onerror=finish;img.src=BASE+"/assets/thumbs/"+slug+".webp";}
 else finish();});
})();
</script>
""").replace("__CATOPTS__", _promo_opts) + _RULES
ld = [breadcrumbs([("Front page", "/"), ("Makers", "/makers/"), ("Promo pack", "/promo-pack/")])]
write("promo-pack/index.html", page(
    "Maker Promo Pack — 7 Ready-to-Post Social Posts | Playpost Daily",
    "Daily game makers: type your game name and category, get 7 ready-to-copy question-hook posts for Threads, X, Bluesky and Pinterest plus a poster image. Free, no account, no auto-posting.",
    "/promo-pack/", b, ld,
    keywords="promote my game, social media posts for game makers, maker promo pack, daily game promotion"))
new_urls.append("/promo-pack/")
