# -*- coding: utf-8 -*-
"""Static assets (CSS/JS) for the Claude Code session browser, emitted by build.py."""

# ===========================================================================
# BASE_CSS — palette, reset, shared primitives, the animated mascot
# ===========================================================================

# Dark palette — single source of truth. Injected (via .replace, below) into BOTH
# an explicit [data-theme="dark"] rule (set by the toggle) and the OS
# prefers-color-scheme query, so a manual override and the system default share
# one definition and can never drift apart.
_DARK_VARS = """
    --bg:#1e1c19; --bg2:#171512;
    --glow1:rgba(207,125,97,.14); --glow2:rgba(150,110,70,.12);
    --card:#282520; --card2:#2f2b25; --card-h:#332e27;
    --ink:#ece6db; --muted:#a89d8d; --faint:#746b5d;
    --line:#38332c; --line2:#4a443b;
    --accent:#e0906f; --accent-ink:#eaa385; --accent-soft:rgba(224,144,111,.15);
    --good:#7fae7c; --warn:#d0a05f;
    --m-body:#cf7d61; --m-hi:#e2a487; --m-lo:#a85940; --m-eye:#1b1310; --m-spark:#fff6ec;
    --shadow:0 1px 2px rgba(0,0,0,.3), 0 10px 30px -14px rgba(0,0,0,.6);
    --shadow-sm:0 1px 2px rgba(0,0,0,.3);
  """

BASE_CSS = r"""
:root{
  --font: ui-sans-serif, -apple-system, "SF Pro Text", "Segoe UI", Roboto, sans-serif;
  --mono: ui-monospace, "SF Mono", "JetBrains Mono", Menlo, Consolas, monospace;

  --bg:#f3efe7; --bg2:#eae3d6;
  --glow1:rgba(193,115,90,.13); --glow2:rgba(212,165,116,.16);
  --card:#fffdf8; --card2:#faf5ec; --card-h:#f6efe2;
  --ink:#2c2822; --muted:#7d7365; --faint:#a99d8c;
  --line:#e8e0d1; --line2:#d9cdb9;
  --accent:#bf6f55; --accent-ink:#9c4f34; --accent-soft:#f2e3da;
  --good:#5c8a5a; --warn:#b6823a;

  --m-body:#c1735a; --m-hi:#d98d6b; --m-lo:#a3543c; --m-eye:#33261f; --m-spark:#fff6ec;

  --shadow:0 1px 2px rgba(60,44,30,.05), 0 8px 24px -12px rgba(60,44,30,.22);
  --shadow-sm:0 1px 2px rgba(60,44,30,.06);
  --radius:16px; --radius-sm:10px;
}
/* Dark mode applies via an explicit toggle override first, then the OS default
   (which a user who forced light mode opts out of). Values come from _DARK_VARS. */
:root[data-theme="dark"]{__DARK_VARS__}
@media (prefers-color-scheme: dark){
  :root:not([data-theme="light"]){__DARK_VARS__}
}

*{box-sizing:border-box;}
html{-webkit-text-size-adjust:100%;}
body{
  margin:0; font-family:var(--font); font-size:15px; line-height:1.55; color:var(--ink);
  background:
    radial-gradient(1100px 620px at 12% -8%, var(--glow1), transparent 60%),
    radial-gradient(1000px 700px at 112% 6%, var(--glow2), transparent 55%),
    var(--bg);
  background-attachment:fixed;
  -webkit-font-smoothing:antialiased; text-rendering:optimizeLegibility;
}
body::before{
  content:""; position:fixed; inset:0; z-index:0; pointer-events:none; opacity:.5;
  background-image:radial-gradient(currentColor .5px, transparent .5px);
  background-size:22px 22px; color:var(--line2); mask-image:linear-gradient(#000,transparent 70%);
  -webkit-mask-image:linear-gradient(#000,transparent 70%);
}
a{color:inherit; text-decoration:none;}
::selection{background:var(--accent-soft);}

.pill{
  display:inline-flex; align-items:center; gap:5px; height:21px; padding:0 8px;
  font-size:11.5px; line-height:1; color:var(--muted); background:var(--card2);
  border:1px solid var(--line); border-radius:999px; white-space:nowrap;
  font-variant-numeric:tabular-nums;
}
.pill svg{width:12px;height:12px;}
.pill.accent{color:var(--accent-ink); background:var(--accent-soft); border-color:transparent;}
.pill.cost{color:var(--accent-ink); background:var(--accent-soft); border-color:transparent; font-weight:600; font-variant-numeric:tabular-nums;}
.pill.dot::before{content:""; width:6px;height:6px;border-radius:50%; background:var(--accent);}

.copy{
  display:inline-flex; align-items:center; gap:6px; height:28px; padding:0 10px;
  font-family:var(--font); font-size:12.5px; color:var(--muted); cursor:pointer;
  background:var(--card2); border:1px solid var(--line2); border-radius:8px;
  transition:background .12s,color .12s,border-color .12s;
}
.copy:hover{background:var(--card-h); color:var(--ink); border-color:var(--accent);}
.copy:active{transform:translateY(1px);}
.copy.done{color:var(--good); border-color:var(--good);}
.copy svg{width:13px;height:13px;}

pre{margin:0; font-family:var(--mono); font-size:12.5px; line-height:1.5; white-space:pre-wrap; word-break:break-word;}
code.ic{font-family:var(--mono); font-size:.88em; background:var(--card2); border:1px solid var(--line); padding:.05em .35em; border-radius:5px;}

/* ---- mascot ---- */
.mascot{display:block; image-rendering:pixelated;}
.mascot rect{transform-box:fill-box; transform-origin:center;}
.m-bob{transform-box:fill-box; transform-origin:center bottom; animation:m-bob 2.6s ease-in-out infinite;}
.m-eye{animation:m-blink 4.6s infinite;}
.m-spark{animation:m-tw 2.9s ease-in-out infinite;}
.m-leg-0{animation:m-legA 1.15s ease-in-out infinite;}
.m-leg-1{animation:m-legB 1.15s ease-in-out infinite;}
@keyframes m-bob{0%,100%{transform:translateY(0)} 50%{transform:translateY(-6%)}}
@keyframes m-blink{0%,93%,100%{transform:scaleY(1)} 96.5%{transform:scaleY(.1)}}
@keyframes m-tw{0%,100%{opacity:.3; transform:scale(.65)} 50%{opacity:1; transform:scale(1)}}
@keyframes m-legA{0%,100%{transform:translateY(0)} 50%{transform:translateY(16%)}}
@keyframes m-legB{0%,100%{transform:translateY(16%)} 50%{transform:translateY(0)}}

@media (prefers-reduced-motion: reduce){
  .m-bob,.m-eye,.m-spark,.m-leg-0,.m-leg-1{animation:none !important;}
  *{transition:none !important;}
}

/* ---- theme toggle (index header + transcript topbar) --------------------- */
.theme-toggle{
  flex:none; margin-left:auto; width:34px; height:34px; padding:0;
  display:inline-flex; align-items:center; justify-content:center;
  border:1px solid var(--line2); border-radius:9px; background:var(--card);
  color:var(--muted); cursor:pointer; box-shadow:var(--shadow-sm);
  transition:color .15s ease, border-color .15s ease, background .15s ease;
}
.theme-toggle:hover{color:var(--accent-ink); border-color:var(--accent); background:var(--card-h);}
.theme-toggle:active{transform:translateY(1px);}
.theme-toggle svg{width:17px; height:17px; display:block;}
/* Light mode shows the moon (→ go dark); dark mode shows the sun (→ go light). */
.theme-toggle .ic-sun{display:none;}
:root[data-theme="dark"] .theme-toggle .ic-sun{display:block;}
:root[data-theme="dark"] .theme-toggle .ic-moon{display:none;}
@media (prefers-color-scheme: dark){
  :root:not([data-theme="light"]) .theme-toggle .ic-sun{display:block;}
  :root:not([data-theme="light"]) .theme-toggle .ic-moon{display:none;}
}
"""

# Fold the dark palette into both the toggle-override rule and the OS-default query.
BASE_CSS = BASE_CSS.replace("__DARK_VARS__", _DARK_VARS)

# ===========================================================================
# INDEX_CSS — grouped-by-repo index layout
# ===========================================================================
INDEX_CSS = r"""
.page{position:relative; z-index:1; max-width:920px; margin:0 auto; padding:0 22px;}

header.top{padding:52px 0 8px; display:flex; gap:20px; align-items:center;}
header.top .mascot{flex:none; filter:drop-shadow(0 6px 10px rgba(120,60,30,.18));}
.hgroup h1{margin:0; font-size:27px; font-weight:680; letter-spacing:-.02em; line-height:1.1;}
.hgroup h1 .dim{color:var(--faint); font-weight:600;}
.hgroup .lede{margin:7px 0 0; font-size:13.5px; color:var(--muted); max-width:60ch;}
.hgroup .lede b{color:var(--accent-ink); font-weight:600; font-variant-numeric:tabular-nums;}

.toolbar{position:sticky; top:0; z-index:20; margin:22px 0 0; padding:11px 0;
  background:color-mix(in srgb, var(--bg) 82%, transparent);
  backdrop-filter:blur(10px) saturate(1.1); -webkit-backdrop-filter:blur(10px) saturate(1.1);
  border-bottom:1px solid var(--line);}
.toolbar .row{display:flex; gap:9px; align-items:center; flex-wrap:wrap;}
.toolbar .row + .row{margin-top:10px;}

.search{position:relative; flex:1; min-width:200px;}
.search .si{position:absolute; left:12px; top:50%; transform:translateY(-50%); color:var(--faint); display:flex; pointer-events:none;}
.search input{width:100%; height:38px; padding:0 36px; font-family:inherit; font-size:14px; color:var(--ink);
  background:var(--card); border:1px solid var(--line2); border-radius:10px; outline:none;
  box-shadow:var(--shadow-sm); transition:border-color .12s, box-shadow .12s;}
.search input::placeholder{color:var(--faint);}
.search input::-webkit-search-cancel-button{display:none;}
.search input:focus{border-color:var(--accent); box-shadow:0 0 0 3px var(--accent-soft);}
.search .clr{position:absolute; right:7px; top:50%; transform:translateY(-50%); width:26px;height:26px;
  display:none; align-items:center; justify-content:center; border:0; background:transparent; color:var(--faint); cursor:pointer; border-radius:7px;}
.search .clr:hover{background:var(--card-h); color:var(--ink);}
.search.has .clr{display:flex;}

.seg{display:inline-flex; background:var(--card); border:1px solid var(--line2); border-radius:9px; overflow:hidden; box-shadow:var(--shadow-sm);}
.seg button{height:38px; padding:0 12px; font-family:inherit; font-size:13px; color:var(--muted); background:transparent; border:0; cursor:pointer; transition:background .12s,color .12s;}
.seg button + button{border-left:1px solid var(--line);}
.seg button:hover{background:var(--card-h); color:var(--ink);}
.seg button[aria-pressed="true"]{background:var(--accent-soft); color:var(--accent-ink); font-weight:600;}

.chip{display:inline-flex; align-items:center; gap:6px; height:32px; padding:0 11px; font-family:inherit; font-size:12.5px;
  color:var(--muted); background:transparent; border:1px solid var(--line2); border-radius:999px; cursor:pointer; transition:background .12s,color .12s,border-color .12s;}
.chip:hover{background:var(--card-h); color:var(--ink);}
.chip[aria-pressed="true"]{background:var(--accent-soft); color:var(--accent-ink); border-color:transparent; font-weight:600;}
.chip .c{font-size:11.5px; color:var(--faint); font-variant-numeric:tabular-nums;}
.chip[aria-pressed="true"] .c{color:var(--accent-ink);}
.spacer{flex:1;}
.txtbtn{background:none; border:0; color:var(--muted); font-family:inherit; font-size:12.5px; cursor:pointer; padding:6px 4px;}
.txtbtn:hover{color:var(--accent-ink);}

main{position:relative; z-index:1; min-height:60vh; padding-bottom:70px;}
.count{margin:18px 2px 4px; font-size:12px; color:var(--faint);}

.repo{background:var(--card); border:1px solid var(--line); border-radius:var(--radius); box-shadow:var(--shadow); margin-top:16px; overflow:hidden;}
.repo-head{display:grid; grid-template-columns:38px 1fr auto; gap:13px; align-items:center; padding:13px 15px; cursor:pointer; user-select:none;}
.repo-head:hover{background:var(--card2);}
.avatar{width:38px;height:38px; border-radius:11px; display:flex; align-items:center; justify-content:center;
  font-size:16px; font-weight:680; color:#fff; text-transform:uppercase; box-shadow:inset 0 -2px 4px rgba(0,0,0,.12);}
.repo-meta h2{margin:0; font-size:15.5px; font-weight:640; letter-spacing:-.01em; display:flex; align-items:center; gap:8px; flex-wrap:wrap;}
.repo-meta .path{font-size:11.5px; color:var(--faint); font-family:var(--mono); margin-top:2px; word-break:break-all;}
.repo-right{display:flex; align-items:center; gap:12px; color:var(--muted); font-size:12px; white-space:nowrap;}
.repo-right .n{font-variant-numeric:tabular-nums;}
.chev{color:var(--faint); transition:transform .15s; display:flex;}
.repo.collapsed .chev{transform:rotate(-90deg);}
.repo.collapsed .repo-body{display:none;}
.gh{color:var(--muted);} .gh:hover{color:var(--accent-ink);}

.repo-body{border-top:1px solid var(--line); padding:5px;}
.srow{display:grid; grid-template-columns:66px 1fr auto; gap:14px; align-items:baseline; padding:9px 11px; border-radius:11px; transition:background .1s;}
.srow:hover{background:var(--card-h);}
.srow .date{text-align:right; font-size:12px; color:var(--muted); font-variant-numeric:tabular-nums; white-space:nowrap;}
.srow .main{min-width:0;}
.srow .t{font-size:14.5px; color:var(--ink); line-height:1.35;}
.srow:hover .t{color:var(--accent-ink);}
.srow .snip{font-size:12px; color:var(--faint); white-space:nowrap; overflow:hidden; text-overflow:ellipsis; margin-top:1px;}
.srow .badges{display:flex; align-items:center; gap:6px; white-space:nowrap;}

.mono-id{font-family:var(--mono); font-size:11px; color:var(--faint);}
.empty{padding:60px 0; text-align:center; color:var(--muted);}
.empty p{margin:0 0 14px;}

footer{position:relative; z-index:1; max-width:920px; margin:0 auto; padding:26px 22px 60px; font-size:12px; color:var(--faint);}
footer code{font-family:var(--mono); color:var(--muted);}

@media (max-width:620px){
  header.top{padding-top:34px; gap:14px;}
  .srow{grid-template-columns:1fr auto; gap:8px;}
  .srow .date{grid-column:1; text-align:left; order:2; font-size:11px;}
  .srow .main{grid-column:1; order:1;}
  .srow .badges{grid-column:2; grid-row:1/3; order:3;}
  .srow .snip{white-space:normal;}
}
"""

# ===========================================================================
# INDEX_JS — grouping, search, sort, filter, collapse
# ===========================================================================
INDEX_JS = r"""
(function(){
  var S = window.SESSIONS || [], R = window.REPOS || {};
  var AV = ['#bf6f55','#c98a3f','#7d8a4e','#4f8a86','#6a7bb0','#9a6bab','#b0637f','#7a8b5a','#c07a4e','#5f9b6e'];
  function avColor(k){var h=0;for(var i=0;i<k.length;i++)h=(h*31+k.charCodeAt(i))>>>0;return AV[h%AV.length];}
  function esc(s){return (s||'').replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
  function fmtCost(c){if(!c||c<=0)return '$0'; if(c<0.01)return '<$0.01'; if(c<1000)return '$'+c.toFixed(2); return '$'+Math.round(c).toLocaleString();}
  function fmtDate(ms){if(!ms)return '';var d=new Date(ms),M=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
    var now=new Date(), sameYear=d.getFullYear()===now.getFullYear();
    return M[d.getMonth()]+' '+d.getDate()+(sameYear?'':', '+d.getFullYear());}
  S.forEach(function(s){s._h=((s.t||'')+' '+(s.fp||'')+' '+(s.rn||'')+' '+(s.br||'')+' '+s.id).toLowerCase();});

  var state={q:'',sort:'recent',cat:'all',open:{}};
  var elList=document.getElementById('list'), elCount=document.getElementById('count'),
      elEmpty=document.getElementById('empty'), elQ=document.getElementById('q');

  function pass(s){
    if(state.cat==='pr' && !s.pr) return false;
    if(state.cat==='wt' && !s.wt) return false;
    var q=state.q.trim().toLowerCase();
    if(q && s._h.indexOf(q)<0) return false;
    return true;
  }
  function sortSessions(arr){
    if(state.sort==='oldest') arr.sort(function(a,b){return (a.d||0)-(b.d||0);});
    else if(state.sort==='msgs') arr.sort(function(a,b){return (b.u+b.a+b.tl)-(a.u+a.a+a.tl);});
    else if(state.sort==='cost') arr.sort(function(a,b){return (b.co||0)-(a.co||0);});
    else arr.sort(function(a,b){return (b.d||0)-(a.d||0);});
    return arr;
  }
  function badges(s){
    var b='';
    var msgs=(s.u||0)+(s.a||0);
    if(s.co>=0.01) b+='<span class="pill cost" title="estimated cost at list prices">'+fmtCost(s.co)+'</span>';
    b+='<span class="pill" title="'+msgs+' messages">'+msgs+' msg</span>';
    if(s.tl) b+='<span class="pill" title="'+s.tl+' tool calls">'+s.tl+' ⚙</span>';
    if(s.m) b+='<span class="pill dot">'+esc(s.m)+'</span>';
    if(s.pr) b+='<span class="pill accent" title="'+s.pr+' pull request(s)">PR</span>';
    if(s.wt) b+='<span class="pill" title="worktree branch">⛓</span>';
    return b;
  }
  function srow(s){
    var snip = s.fp && s.fp!==s.t ? '<div class="snip">'+esc(s.fp)+'</div>' : '';
    return '<a class="srow" href="s/'+s.id+'.html">'+
      '<span class="date">'+fmtDate(s.d)+'</span>'+
      '<span class="main"><div class="t">'+esc(s.t)+'</div>'+snip+'</span>'+
      '<span class="badges">'+badges(s)+'</span></a>';
  }
  function render(){
    var groups={};
    S.filter(pass).forEach(function(s){(groups[s.r]=groups[s.r]||[]).push(s);});
    var keys=Object.keys(groups);
    // order repos
    keys.sort(function(a,b){
      var ga=groups[a], gb=groups[b];
      if(state.sort==='oldest') return Math.min.apply(null,ga.map(function(x){return x.d||0;})) - Math.min.apply(null,gb.map(function(x){return x.d||0;}));
      if(state.sort==='msgs') return gb.length-ga.length;
      if(state.sort==='cost') return gb.reduce(function(t,x){return t+(x.co||0);},0) - ga.reduce(function(t,x){return t+(x.co||0);},0);
      return Math.max.apply(null,gb.map(function(x){return x.d||0;})) - Math.max.apply(null,ga.map(function(x){return x.d||0;}));
    });
    var shown=0, h='';
    keys.forEach(function(k){
      var g=sortSessions(groups[k]); shown+=g.length;
      var meta=R[k]||{n:k,p:'',gh:''};
      var last=Math.max.apply(null,g.map(function(x){return x.d||0;}));
      var collapsed = state.open[k]===false; // default open
      var ghlink = meta.gh?'<a class="gh pill" href="https://github.com/'+esc(meta.gh)+'" target="_blank" rel="noopener" onclick="event.stopPropagation()">↗ '+esc(meta.gh)+'</a>':'';
      h+='<section class="repo'+(collapsed?' collapsed':'')+'" data-k="'+esc(k)+'">'+
          '<div class="repo-head" role="button" tabindex="0">'+
            '<div class="avatar" style="background:'+avColor(k)+'">'+esc((meta.n||'?').charAt(0))+'</div>'+
            '<div class="repo-meta"><h2>'+esc(meta.n||k)+' '+ghlink+'</h2>'+
              (meta.p?'<div class="path">'+esc(meta.p)+'</div>':'')+'</div>'+
            '<div class="repo-right"><span class="n">'+g.length+' session'+(g.length>1?'s':'')+'</span>'+
              '<span>'+fmtDate(last)+'</span>'+
              '<span class="chev"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"/></svg></span>'+
            '</div></div>'+
          '<div class="repo-body">'+g.map(srow).join('')+'</div></section>';
    });
    elList.innerHTML=h;
    var tot=S.length;
    elCount.textContent = (shown===tot?tot+' sessions':shown+' of '+tot+' sessions')+' · '+keys.length+' repo'+(keys.length===1?'':'s');
    elEmpty.hidden = shown>0;
    if(shown===0) elList.innerHTML='';
  }
  // events
  elQ.addEventListener('input',function(){state.q=elQ.value; elQ.parentNode.classList.toggle('has',!!elQ.value); render();});
  elQ.addEventListener('keydown',function(e){if(e.key==='Escape'){elQ.value='';state.q='';elQ.parentNode.classList.remove('has');render();}});
  document.getElementById('clr').addEventListener('click',function(){elQ.value='';state.q='';elQ.parentNode.classList.remove('has');render();elQ.focus();});
  document.querySelectorAll('.seg button').forEach(function(b){b.addEventListener('click',function(){
    state.sort=b.dataset.sort; document.querySelectorAll('.seg button').forEach(function(x){x.setAttribute('aria-pressed', x===b);}); render();});});
  document.querySelectorAll('.chip').forEach(function(b){b.addEventListener('click',function(){
    state.cat=b.dataset.cat; document.querySelectorAll('.chip').forEach(function(x){x.setAttribute('aria-pressed', x===b);}); render();});});
  elList.addEventListener('click',function(e){
    var head=e.target.closest('.repo-head'); if(!head) return;
    var sec=head.closest('.repo'), k=sec.dataset.k;
    var willCollapse=!sec.classList.contains('collapsed'); state.open[k]=!willCollapse; sec.classList.toggle('collapsed');
  });
  elList.addEventListener('keydown',function(e){
    if((e.key==='Enter'||e.key===' ') && e.target.classList.contains('repo-head')){e.preventDefault(); e.target.click();}
  });
  document.getElementById('expand').addEventListener('click',function(){document.querySelectorAll('.repo').forEach(function(s){s.classList.remove('collapsed'); state.open[s.dataset.k]=true;});});
  document.getElementById('collapse').addEventListener('click',function(){document.querySelectorAll('.repo').forEach(function(s){s.classList.add('collapsed'); state.open[s.dataset.k]=false;});});
  document.addEventListener('keydown',function(e){if(e.key==='/' && document.activeElement!==elQ){e.preventDefault(); elQ.focus();}});
  render();
})();
"""

# ===========================================================================
# TXN_CSS — transcript page
# ===========================================================================
TXN_CSS = r"""
.page{position:relative; z-index:1; max-width:860px; margin:0 auto; padding:0 22px 90px;}
.topbar{position:sticky; top:0; z-index:20; display:flex; align-items:center; gap:12px; padding:12px 0;
  background:color-mix(in srgb, var(--bg) 82%, transparent); backdrop-filter:blur(10px); -webkit-backdrop-filter:blur(10px);
  border-bottom:1px solid var(--line);}
.topbar .back{display:inline-flex; align-items:center; gap:7px; height:32px; padding:0 12px; font-size:13px; color:var(--muted);
  background:var(--card); border:1px solid var(--line2); border-radius:8px; box-shadow:var(--shadow-sm);}
.topbar .back:hover{color:var(--accent-ink); border-color:var(--accent);}
.topbar .crumb{font-size:12.5px; color:var(--faint); min-width:0; overflow:hidden; text-overflow:ellipsis; white-space:nowrap;}
.topbar .crumb b{color:var(--muted); font-weight:600;}
.topbar .mascot{margin-left:auto; flex:none;}

.head{padding:26px 0 6px;}
.head h1{margin:0; font-size:23px; font-weight:680; letter-spacing:-.02em; line-height:1.22;}
.head .sub{margin:8px 0 0; font-size:13px; color:var(--muted); display:flex; flex-wrap:wrap; gap:8px 10px; align-items:center;}

.meta{background:var(--card); border:1px solid var(--line); border-radius:var(--radius); box-shadow:var(--shadow); padding:16px; margin-top:18px;}
.resume{display:flex; flex-wrap:wrap; gap:10px; align-items:center; margin-bottom:15px;}
.resume .cmd{flex:1; min-width:220px; display:flex; align-items:center; gap:10px; background:var(--card2); border:1px solid var(--line2); border-radius:10px; padding:9px 12px;}
.resume .cmd .lbl{font-size:11px; color:var(--faint); text-transform:uppercase; letter-spacing:.06em;}
.resume .cmd code{font-family:var(--mono); font-size:12.5px; color:var(--ink); word-break:break-all; flex:1;}
.resume .cmd.id code{color:var(--accent-ink);}

.kv{display:grid; grid-template-columns:repeat(auto-fit,minmax(150px,1fr)); gap:12px 18px; border-top:1px solid var(--line); padding-top:14px;}
.kv .k{font-size:11px; color:var(--faint); text-transform:uppercase; letter-spacing:.05em; margin-bottom:3px;}
.kv .v{font-size:13px; color:var(--ink); word-break:break-word;}
.kv .v.mono{font-family:var(--mono); font-size:12px;}
.kv .v a{color:var(--accent-ink);} .kv .v a:hover{text-decoration:underline;}
.kv .v .costv{color:var(--accent-ink); font-weight:700; font-size:14px; font-variant-numeric:tabular-nums;}
.kv .costbd{font-size:11px; color:var(--faint); margin-top:3px; font-variant-numeric:tabular-nums;}
.linkrow{display:flex; flex-wrap:wrap; gap:8px; margin-top:14px; border-top:1px solid var(--line); padding-top:14px;}

.tctl{display:flex; align-items:center; gap:10px; margin:26px 2px 6px;}
.tctl h3{margin:0; font-size:12px; color:var(--faint); text-transform:uppercase; letter-spacing:.06em; font-weight:600;}
.tctl .spacer{flex:1;}

.turn{margin:16px 0;}
.turn .who{display:flex; align-items:center; gap:8px; font-size:12px; font-weight:600; color:var(--muted); margin-bottom:6px;}
.turn .who .ts{margin-left:auto; font-weight:400; color:var(--faint); font-size:11.5px;}
.turn .mdl{font-weight:500; color:var(--accent-ink); background:var(--accent-soft); border-radius:999px; padding:1px 8px; font-size:11px;}

.bubble{background:var(--card); border:1px solid var(--line); border-radius:14px; padding:3px 16px; box-shadow:var(--shadow-sm);}
.turn.user .who{color:var(--accent-ink);}
.turn.user .bubble{background:var(--accent-soft); border-color:transparent;}
.bubble p{margin:.7em 0;} .bubble h1,.bubble h2,.bubble h3{font-size:1.05em; margin:1em 0 .4em;}
.bubble ul,.bubble ol{margin:.6em 0; padding-left:1.4em;} .bubble li{margin:.2em 0;}
.bubble pre{background:var(--card2); border:1px solid var(--line); border-radius:10px; padding:11px 13px; margin:.7em 0; overflow-x:auto;}
.bubble pre .lang{display:block; font-size:10.5px; color:var(--faint); text-transform:uppercase; letter-spacing:.05em; margin-bottom:6px;}
.bubble blockquote{margin:.7em 0; padding-left:12px; border-left:3px solid var(--line2); color:var(--muted);}
.bubble a{color:var(--accent-ink); text-decoration:underline;}
.msg-img{max-width:100%; border-radius:10px; margin:8px 0; border:1px solid var(--line);}

details.think,details.tool{margin:8px 0; border:1px solid var(--line); border-radius:11px; background:var(--card2); overflow:hidden;}
details.think summary,details.tool summary{cursor:pointer; padding:8px 13px; font-size:12.5px; color:var(--muted); list-style:none; display:flex; align-items:center; gap:8px;}
details summary::-webkit-details-marker{display:none;}
details summary::before{content:"\25b8"; color:var(--faint); font-size:10px; transition:transform .12s;}
details[open] summary::before{transform:rotate(90deg);}
details.think summary{font-style:italic;}
.think-body{padding:2px 14px 12px; font-size:13px; color:var(--muted); border-top:1px solid var(--line);}
.ticon{display:inline-flex; align-items:center; color:var(--accent); flex:none; opacity:.85;}
.ticon svg{width:14px; height:14px;}
.tname{font-family:var(--mono); font-weight:600; color:var(--accent-ink); font-size:12px; flex:none;}
.thint{color:var(--faint); font-size:11.5px; font-family:var(--mono); overflow:hidden; text-overflow:ellipsis; white-space:nowrap; min-width:0;}

/* tool input as a field layout */
.tool-in{border-top:1px solid var(--line);}
.tfields{padding:12px 14px; display:flex; flex-direction:column; gap:11px;}
.tf-k{display:block; font-size:10px; text-transform:uppercase; letter-spacing:.06em; color:var(--faint); font-weight:700;}
.tf-inline{display:flex; align-items:baseline; gap:8px; flex-wrap:wrap;}
.tf-inline .tf-k{flex:none; align-self:center;}
.tf .tbox{margin-top:6px;}
.tbox{background:var(--bg2); border:1px solid var(--line2); border-radius:10px; overflow:hidden;}
.tbox pre{padding:11px 13px; white-space:pre-wrap; word-break:break-word; font-family:var(--font); font-size:12.5px; line-height:1.55; color:var(--ink); max-height:460px; overflow:auto;}
.tbox.mono pre{font-family:var(--mono); font-size:12px; line-height:1.5;}
.tbox .trunc{border-top:1px solid var(--line2);}
.strv{font-size:13px; color:var(--ink);}
.pathv{font-family:var(--mono); font-size:12px; color:var(--accent-ink); word-break:break-all;}
.num{font-family:var(--mono); font-size:12.5px; color:var(--accent-ink); font-weight:600;}
.tag{display:inline-flex; align-items:center; font-size:11.5px; padding:2px 9px; border-radius:999px; background:var(--card-h); border:1px solid var(--line2); color:var(--muted); font-family:var(--mono);}
.tf-inline .tag + .tag{margin-left:5px;}
.tag.type{background:var(--accent-soft); border-color:transparent; color:var(--accent-ink); font-weight:600;}
.bool{font-family:var(--mono); font-size:12px; font-weight:700; padding:2px 9px; border-radius:6px; letter-spacing:.02em;}
.bool.t{color:var(--good); background:color-mix(in srgb,var(--good) 15%,transparent);}
.bool.f{color:#c0563d; background:color-mix(in srgb,#c0563d 15%,transparent);}
.diff .del{color:#b5654e;} .diff .add{color:var(--good);}

/* tool result */
.tool-res{border-top:1px dashed var(--line2);}
.res-k{padding:9px 14px 0; color:var(--faint);}
.tool-res pre{padding:6px 14px 12px; color:var(--muted); max-height:340px; overflow:auto; white-space:pre-wrap; word-break:break-word;}
.tool-res.err pre{color:#b5654e;}
.trunc{padding:6px 14px; font-size:11px; color:var(--faint);}
.sys-note{font-size:12px; color:var(--warn); background:color-mix(in srgb,var(--warn) 12%, transparent); border:1px solid color-mix(in srgb,var(--warn) 30%, transparent); border-radius:9px; padding:7px 12px;}

.turn.cmd{display:flex; align-items:baseline; gap:10px; flex-wrap:wrap; margin:12px 0; padding-left:2px;}
.cmd-chip{font-family:var(--mono); font-size:12px; font-weight:600; color:var(--accent-ink); background:var(--accent-soft); border-radius:7px; padding:2px 10px; flex:none;}
.cmd-out{font-family:var(--mono); font-size:12px; color:var(--muted);}

@media (max-width:600px){ .head h1{font-size:20px;} .resume .cmd{min-width:0;} }
"""

# ===========================================================================
# TXN_JS — copy buttons + expand/collapse all
# ===========================================================================
TXN_JS = r"""
(function(){
  function flash(btn){var t=btn.querySelector('.lab'); var old=t?t.textContent:''; btn.classList.add('done');
    if(t)t.textContent='Copied'; setTimeout(function(){btn.classList.remove('done'); if(t)t.textContent=old;},1300);}
  function legacyCopy(v){
    var ta=document.createElement('textarea'); ta.value=v; ta.setAttribute('readonly','');
    ta.style.cssText='position:fixed;top:0;left:0;width:1px;height:1px;opacity:0'; document.body.appendChild(ta);
    ta.focus(); ta.select(); try{ta.setSelectionRange(0,v.length);}catch(e){}
    var ok=false; try{ok=document.execCommand('copy');}catch(e){} document.body.removeChild(ta); return ok;
  }
  document.querySelectorAll('[data-copy]').forEach(function(btn){
    btn.addEventListener('click',function(){
      var v=btn.getAttribute('data-copy');
      if(navigator.clipboard && navigator.clipboard.writeText){
        navigator.clipboard.writeText(v).then(function(){flash(btn);}, function(){legacyCopy(v); flash(btn);});
      } else { legacyCopy(v); flash(btn); }
    });
  });
  // click the code text to select it (manual copy fallback)
  document.querySelectorAll('.cmd code').forEach(function(c){
    c.addEventListener('click',function(){
      var r=document.createRange(); r.selectNodeContents(c);
      var s=window.getSelection(); s.removeAllRanges(); s.addRange(r);
    });
  });
  var ex=document.getElementById('expandAll'), co=document.getElementById('collapseAll');
  if(ex)ex.addEventListener('click',function(){document.querySelectorAll('details.tool,details.think').forEach(function(d){d.open=true;});});
  if(co)co.addEventListener('click',function(){document.querySelectorAll('details.tool,details.think').forEach(function(d){d.open=false;});});
})();
"""

# ===========================================================================
# THEME — inline <head> snippet + toggle button, inlined into every page by both
# build scripts. The snippet applies any saved choice before first paint (no
# flash of the wrong theme), then wires the button on DOMContentLoaded. State:
# no attribute = follow the OS; data-theme="dark"/"light" = explicit override.
# ===========================================================================
THEME_HEAD = (
    "<script>(function(){var e=document.documentElement;"
    "try{var t=localStorage.getItem('theme');if(t==='light'||t==='dark')e.setAttribute('data-theme',t);}catch(_){}"
    "function r(){return e.getAttribute('data-theme')||((window.matchMedia&&matchMedia('(prefers-color-scheme: dark)').matches)?'dark':'light');}"
    "function s(){var b=document.querySelector('[data-theme-toggle]');if(!b)return;var d=r()==='dark';"
    "b.setAttribute('aria-pressed',d?'true':'false');var l=d?'Switch to light mode':'Switch to dark mode';"
    "b.setAttribute('aria-label',l);b.title=l;}"
    "window.__toggleTheme=function(){var n=r()==='dark'?'light':'dark';e.setAttribute('data-theme',n);"
    "try{localStorage.setItem('theme',n);}catch(_){}s();};"
    "document.addEventListener('DOMContentLoaded',function(){var b=document.querySelector('[data-theme-toggle]');"
    "if(b)b.addEventListener('click',window.__toggleTheme);s();});})();</script>\n"
)

THEME_BTN = (
    '<button class="theme-toggle" data-theme-toggle type="button" aria-label="Toggle dark mode" title="Toggle dark mode">'
    '<svg class="ic-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>'
    '<svg class="ic-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M4.93 19.07l1.41-1.41M17.66 6.34l1.41-1.41"/></svg>'
    '</button>'
)

