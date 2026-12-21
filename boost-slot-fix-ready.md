# Boost slot fix — preview taiyaar, Dharmesh ke haan par live (2026-12-21)

Dharmesh feedback: upar Sponsored wala badhiya hai, khali game boost wala slot sudhar do, baki sab badhiya, website bhari na ho.
Preview: ~/workspace/playpost-ui-screenshots/boost-slot-fix-mobile.png + boost-slot-fix-pc.png
LIVE NAHI kiya. build.py abhi nahi badla (drop run galti se live na kar de).

## Homepage size
- Abhi index.html 206,817 byte, style.css 39,041 byte (alag file, cache hoti hai)
- Naya slot HTML +169 byte, naya CSS +1,837 byte style.css me (ek baar load, cache)
- Koi nayi photo/JS nahi — sirf CSS gradient. Speed par load nahi.

## Haan mile to build.py me ye badlav
1. CSS (style.css banta hai build.py se): .sponbuy.v2 wale rule jodo — preview wala CSS /tmp se dobara banao ya is file ke neeche wala.
2. Homepage 2 khali slot naye card se badlo (neeche HTML).
3. Sponsored head line: "The biggest spots on Playpost Daily — your game at the top of the homepage, always labelled Sponsored."
4. Promote pricecard: "20/75/250 counted plays" hatao → "Top sponsored spot" / "Homepage + section top spots" / "The big top slot + Spotlight".
5. Advertise page wording (boost-copy-draft.md wali): counted plays/refund vaada hatao, "game ko top par dikhayenge", play gin kar dikhayenge, click ka pakka vaada nahi. PayPal button/link waisi hi.
6. maker_kit.py press-kit line: "Boost payments are opening soon" → "Boost payments are live through PayPal."
7. Spotlight page line 2368 "with counted plays" → "at the top of the homepage".
8. python3 build.py, homepage size pehle/baad, commit, push, live verify, screenshot.

## Naya slot HTML
<a class="sponbuy v2" href="{BASE}/advertise/"><span class="sponvisual"><span class="sponlabel big">Sponsored</span><span class="sponplus">+</span><span class="sponvisual-text">Your game<br>here</span></span><span class="sponbuy-body"><h3>Launch — the top slot</h3><p>We put your game at the top of the homepage — the first thing every visitor sees.</p><span class="price">Launch $39 →</span></span></a>
<a class="sponbuy alt v2" href="{BASE}/advertise/"><span class="sponvisual"><span class="sponlabel big">Sponsored</span><span class="sponplus">+</span><span class="sponvisual-text">Boost your<br>game</span></span><span class="sponbuy-body"><h3>Boost — top spot</h3><p>A sponsored spot at the top of the homepage, labelled Sponsored. Plays counted honestly.</p><span class="price">From $5 →</span></span></a>

## Naya CSS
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
