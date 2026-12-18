/* Playpost embed widget — free for listed makers.
   Usage:
   <div data-playpost-widget data-game="your-slug"></div>
   <div data-playpost-widget data-mode="today"></div>
   <script async src="https://dharmeshtal85-blip.github.io/playpost/assets/widget.js"></script>
   Optional: data-theme="light", data-ref="your-slug".
   No cookies, no tracking beyond the link's UTM/ref tags. */
(function(){
var BASE="https://dharmeshtal85-blip.github.io/playpost";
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
