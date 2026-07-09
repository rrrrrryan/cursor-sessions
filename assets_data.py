# -*- coding: utf-8 -*-
"""Static assets (CSS/JS) for the Cursor session browser."""

# ===========================================================================
# BASE_CSS — palette, reset, shared primitives, the animated mascot
# ===========================================================================

# Dark palette — single source of truth. Injected (via .replace, below) into BOTH
# an explicit [data-theme="dark"] rule (set by the toggle) and the OS
# prefers-color-scheme query, so a manual override and the system default share
# one definition and can never drift apart.
_DARK_VARS = """
    --bg:#0b0b0b; --bg2:#060606;
    --glow1:rgba(255,255,255,.055); --glow2:rgba(255,255,255,.025);
    --card:#151515; --card2:#1d1d1d; --card-h:#252525;
    --ink:#f5f5f3; --muted:#b1b1ad; --faint:#72726e;
    --line:#2b2b2a; --line2:#41413f;
    --accent:#fff; --accent-ink:#fff; --accent-soft:rgba(255,255,255,.105); --theme-delight:#f6c84a;
    --good:#0ca30c; --warn:#db9300;
    --term-accent:#6da7ec; --term-success:#0ca30c; --term-danger:#ec7e7e;
    --term-warning:#db9300; --term-pro:#a096eb;
    --git-added:#32d74b; --git-removed:#ff2c56; --git-modified:#ffd014;
    --m-body:#c9c9c6; --m-hi:#f4f4f1; --m-lo:#858582; --m-eye:#171717; --m-spark:#fff;
    --mascot-halo:rgba(255,255,255,.10); --mascot-ring:rgba(255,255,255,.28);
    --shadow:0 1px 2px rgba(0,0,0,.42), 0 10px 30px -14px rgba(0,0,0,.82);
    --shadow-sm:0 1px 2px rgba(0,0,0,.42);
  """

BASE_CSS = r"""
:root{
  --font: ui-sans-serif, -apple-system, "SF Pro Text", "Segoe UI", Roboto, sans-serif;
  --mono: ui-monospace, "SF Mono", "JetBrains Mono", Menlo, Consolas, monospace;

  --bg:#f7f7f5; --bg2:#ededeb;
  --glow1:rgba(0,0,0,.035); --glow2:rgba(255,255,255,.85);
  --card:#fff; --card2:#f2f2f0; --card-h:#eaeae8;
  --ink:#111; --muted:#5f5f5c; --faint:#92928e;
  --line:#e1e1de; --line2:#cacac6;
  --accent:#151515; --accent-ink:#111; --accent-soft:#e9e9e7; --theme-delight:#f6c84a;
  --good:#006300; --warn:#734500;

  /* Claude's terminal semantic ramp, kept separate from Cursor's monochrome UI. */
  --term-accent:#184f95; --term-success:#006300; --term-danger:#8e2626;
  --term-warning:#734500; --term-pro:#4a3aa7;
  --git-added:#1e9e3c; --git-removed:#cd2054; --git-modified:#98801f;

  --m-body:#2d2d2d; --m-hi:#5e5e5c; --m-lo:#0c0c0c; --m-eye:#0d0d0d; --m-spark:#fff;
  --mascot-halo:rgba(0,0,0,.055); --mascot-ring:rgba(0,0,0,.22);

  --shadow:0 1px 2px rgba(0,0,0,.045), 0 8px 24px -12px rgba(0,0,0,.20);
  --shadow-sm:0 1px 2px rgba(0,0,0,.065);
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

.txtbtn{
  appearance:none; -webkit-appearance:none; background:transparent; border:0;
  color:var(--muted); font-family:inherit; font-size:12.5px; cursor:pointer; padding:6px 4px;
}
.txtbtn:hover{color:var(--accent-ink);}
.txtbtn:focus-visible{outline:2px solid var(--accent); outline-offset:2px; border-radius:5px;}

pre{margin:0; font-family:var(--mono); font-size:12.5px; line-height:1.5; white-space:pre-wrap; word-break:break-word;}
code.ic{font-family:var(--mono); font-size:.88em; background:var(--card2); border:1px solid var(--line); padding:.05em .35em; border-radius:5px;}

/* ---- Cursor mascot family: Pointer, Caret, and Patch ---- */
.cursor-mascot{
  position:relative; flex:none; width:108px; height:104px; padding:0;
  display:grid; place-items:center; isolation:isolate;
  border:0; border-radius:24px; background:transparent; color:var(--ink); cursor:pointer;
  -webkit-tap-highlight-color:transparent;
}
.cursor-mascot::before{
  content:""; position:absolute; z-index:-1; inset:11px 3px 7px;
  border:1px solid var(--mascot-ring); border-radius:46% 54% 50% 50%;
  background:radial-gradient(circle at 48% 48%, var(--mascot-halo), transparent 68%);
  transform:rotate(-7deg); transition:transform .28s ease, border-color .28s ease, background .28s ease;
}
.cursor-mascot::after{
  content:""; position:absolute; top:14px; right:7px; width:6px; height:6px;
  border-radius:50%; background:var(--accent); box-shadow:-75px 54px 0 -1px var(--mascot-ring);
  animation:m-tw 2.9s ease-in-out infinite;
}
.cursor-mascot:focus-visible{outline:2px solid var(--accent); outline-offset:3px;}
.cursor-mascot:hover::before,.cursor-mascot:focus-visible::before{
  transform:rotate(4deg) scale(1.03); border-color:var(--accent);
}
.cursor-mascot .mascot-set{
  position:absolute; inset:0; display:none; place-items:center; pointer-events:none;
}
:root:not([data-mascot]) .mascot-set[data-mascot-name="pointer"],
:root[data-mascot="pointer"] .mascot-set[data-mascot-name="pointer"],
:root[data-mascot="caret"] .mascot-set[data-mascot-name="caret"],
:root[data-mascot="patch"] .mascot-set[data-mascot-name="patch"]{display:grid;}
.cursor-mascot img{
  display:block; object-fit:contain;
  filter:drop-shadow(0 8px 10px rgba(0,0,0,.24)) drop-shadow(0 0 1px rgba(255,255,255,.18));
  transform-origin:center 82%; will-change:transform;
}
.mascot-set[data-mascot-name="pointer"] img{width:74px; height:104px; animation:m-bob 3.1s ease-in-out infinite;}
.mascot-set[data-mascot-name="caret"] img{width:104px; height:90px; animation:m-caret-idle 3.8s ease-in-out infinite;}
.mascot-set[data-mascot-name="patch"] img{width:94px; height:98px; animation:m-patch-idle 4.2s ease-in-out infinite;}
.cursor-mascot .mascot-dark{display:none;}
:root[data-theme="dark"] .cursor-mascot .mascot-light{display:none;}
:root[data-theme="dark"] .cursor-mascot .mascot-dark{display:block;}
@media (prefers-color-scheme: dark){
  :root:not([data-theme="light"]) .cursor-mascot .mascot-light{display:none;}
  :root:not([data-theme="light"]) .cursor-mascot .mascot-dark{display:block;}
}
@keyframes m-bob{0%,100%{transform:translateY(1px) rotate(-.6deg)} 50%{transform:translateY(-4px) rotate(.8deg)}}
@keyframes m-caret-idle{0%,78%,100%{transform:translateY(2px) scale(1)} 84%{transform:translateY(-2px) scale(1.015,.985)} 90%{transform:translateY(1px) scale(.99,1.01)}}
@keyframes m-patch-idle{0%,100%{transform:translateY(1px) rotate(-.7deg)} 45%{transform:translateY(-2px) rotate(.7deg)} 55%{transform:translateY(-2px) rotate(1.3deg)}}
@keyframes m-tw{0%,100%{opacity:.28; transform:scale(.7)} 50%{opacity:1; transform:scale(1)}}
@keyframes m-pointer-play{0%,100%{transform:translateY(0) rotate(0) scale(1)} 32%{transform:translate(4px,-7px) rotate(5deg) scale(1.04)} 58%{transform:translate(-2px,1px) rotate(-3deg) scale(.98,1.02)} 78%{transform:translateY(-2px) rotate(1deg)}}
@keyframes m-caret-play{0%,100%{transform:translateY(1px) scale(1)} 24%{transform:translateY(5px) scale(1.08,.9)} 48%{transform:translateY(-10px) rotate(-3deg) scale(.94,1.08)} 72%{transform:translateY(2px) rotate(2deg) scale(1.04,.96)}}
@keyframes m-patch-play{0%,100%{transform:translateY(0) rotate(0) scale(1)} 25%{transform:translate(-4px,-2px) rotate(-6deg) scale(1.02)} 52%{transform:translate(4px,-5px) rotate(7deg) scale(1.04)} 76%{transform:translate(-1px,1px) rotate(-2deg) scale(.99)}}
.cursor-mascot:hover .mascot-set[data-mascot-name="pointer"] img,
.cursor-mascot:focus-visible .mascot-set[data-mascot-name="pointer"] img,
.cursor-mascot.is-performing .mascot-set[data-mascot-name="pointer"] img{animation:m-pointer-play .78s cubic-bezier(.22,.8,.24,1);}
.cursor-mascot:hover .mascot-set[data-mascot-name="caret"] img,
.cursor-mascot:focus-visible .mascot-set[data-mascot-name="caret"] img,
.cursor-mascot.is-performing .mascot-set[data-mascot-name="caret"] img{animation:m-caret-play .74s cubic-bezier(.2,.85,.24,1);}
.cursor-mascot:hover .mascot-set[data-mascot-name="patch"] img,
.cursor-mascot:focus-visible .mascot-set[data-mascot-name="patch"] img,
.cursor-mascot.is-performing .mascot-set[data-mascot-name="patch"] img{animation:m-patch-play .82s cubic-bezier(.2,.82,.25,1);}

@media (prefers-reduced-motion: reduce){
  .cursor-mascot img,.cursor-mascot::after{animation:none !important;}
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
.theme-toggle:hover{
  color:var(--theme-delight);
  border-color:color-mix(in srgb,var(--theme-delight) 58%,var(--line2));
  background:var(--card-h);
}
.theme-toggle:active{transform:translateY(1px);}
.theme-toggle:focus-visible{outline:2px solid var(--accent); outline-offset:2px;}
.theme-toggle svg{
  width:17px; height:17px; display:block;
  transition:transform .24s cubic-bezier(.2,.8,.2,1),filter .18s ease;
}
.theme-toggle:hover svg{filter:drop-shadow(0 0 5px color-mix(in srgb,var(--theme-delight) 48%,transparent));}
.theme-toggle:hover .ic-moon{transform:translateY(-.5px) rotate(-9deg) scale(1.04);}
.theme-toggle:hover .ic-sun{transform:rotate(20deg) scale(1.07);}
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
footer a{color:var(--muted); text-decoration:underline; text-underline-offset:2px;}
footer a:hover{color:var(--accent-ink);}

@media (max-width:620px){
  header.top{padding-top:34px; gap:14px;}
  .cursor-mascot{width:82px; height:82px;}
  .mascot-set[data-mascot-name="pointer"] img{width:58px; height:82px;}
  .mascot-set[data-mascot-name="caret"] img{width:82px; height:70px;}
  .mascot-set[data-mascot-name="patch"] img{width:72px; height:76px;}
  .cursor-mascot::after{right:2px; top:10px; box-shadow:-57px 43px 0 -1px var(--mascot-ring);}
  .srow{grid-template-columns:1fr; gap:6px; padding:11px 14px;}
  .srow .date{grid-column:1; grid-row:auto; text-align:left; order:2; font-size:11px;}
  .srow .main{grid-column:1; grid-row:auto; order:1; min-width:0;}
  .srow .badges{grid-column:1; grid-row:auto; order:3; justify-content:flex-start; flex-wrap:wrap;}
  .srow .snip{white-space:normal;}
}
"""

# ===========================================================================
# INDEX_JS — grouping, search, sort, filter, collapse
# ===========================================================================
INDEX_JS = r"""
(function(){
  var S = window.SESSIONS || [], R = window.REPOS || {};
  var AV = ['#161616','#2d2d2d','#444','#5a5a5a','#707070','#868686','#383838','#646464','#4e4e4e','#242424'];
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
    if(s.co>=0.01) b+='<span class="pill cost" title="visible-text model-rate equivalent — not billed spend">'+fmtCost(s.co)+'</span>';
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
.topbar .cursor-mascot.compact{width:48px; height:44px; margin-left:auto; border-radius:14px;}
.topbar .cursor-mascot.compact::before{inset:3px 1px 2px; border-radius:48% 52% 50% 50%;}
.topbar .cursor-mascot.compact::after{top:3px; right:1px; width:4px; height:4px; box-shadow:-38px 27px 0 -1px var(--mascot-ring);}
.topbar .cursor-mascot.compact .mascot-set[data-mascot-name="pointer"] img{width:30px; height:42px;}
.topbar .cursor-mascot.compact .mascot-set[data-mascot-name="caret"] img{width:46px; height:38px;}
.topbar .cursor-mascot.compact .mascot-set[data-mascot-name="patch"] img{width:41px; height:42px;}
.topbar .theme-toggle{margin-left:0;}

.head{padding:26px 0 6px;}
.head h1{margin:0; font-size:23px; font-weight:680; letter-spacing:-.02em; line-height:1.22;}
.head .sub{margin:8px 0 0; font-size:13px; color:var(--muted); display:flex; flex-wrap:wrap; gap:8px 10px; align-items:center;}

.meta{background:var(--card); border:1px solid var(--line); border-radius:var(--radius); box-shadow:var(--shadow); padding:16px; margin-top:18px;}
.resume{display:flex; flex-wrap:wrap; gap:10px; align-items:center; margin-bottom:15px;}
.resume .cmd{flex:1; min-width:220px; display:flex; align-items:center; gap:10px; background:var(--card2); border:1px solid var(--line2); border-radius:10px; padding:9px 12px;}
.resume .cmd .lbl{font-size:11px; color:var(--faint); text-transform:uppercase; letter-spacing:.06em;}
.resume .cmd code{font-family:var(--mono); font-size:12.5px; color:var(--term-success); word-break:break-all; flex:1;}
.resume .cmd.id code{color:var(--term-pro);}

.kv{display:grid; grid-template-columns:repeat(auto-fit,minmax(150px,1fr)); gap:12px 18px; border-top:1px solid var(--line); padding-top:14px;}
.kv .k{font-size:11px; color:var(--faint); text-transform:uppercase; letter-spacing:.05em; margin-bottom:3px;}
.kv .v{font-size:13px; color:var(--ink); word-break:break-word;}
.kv .v.mono{font-family:var(--mono); font-size:12px;}
.kv .v a{color:var(--term-accent);} .kv .v a:hover{text-decoration:underline;}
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
.bubble a{color:var(--term-accent); text-decoration:underline;}
.msg-img{max-width:100%; border-radius:10px; margin:8px 0; border:1px solid var(--line);}

details.think,details.tool{margin:8px 0; border:1px solid var(--line); border-radius:11px; background:var(--card2); overflow:hidden;}
details.think summary,details.tool summary{cursor:pointer; padding:8px 13px; font-size:12.5px; color:var(--muted); list-style:none; display:flex; align-items:center; gap:8px;}
details summary::-webkit-details-marker{display:none;}
details summary::before{content:"\25b8"; color:var(--faint); font-size:10px; transition:transform .12s;}
details[open] summary::before{transform:rotate(90deg);}
details.think summary{font-style:italic;}
.think-body{padding:2px 14px 12px; font-size:13px; color:var(--muted); border-top:1px solid var(--line);}
.ticon{display:inline-flex; align-items:center; color:var(--term-pro); flex:none; opacity:.9;}
.ticon svg{width:14px; height:14px;}
.tname{font-family:var(--mono); font-weight:600; color:var(--term-accent); font-size:12px; flex:none;}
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
.pathv{font-family:var(--mono); font-size:12px; color:var(--term-success); word-break:break-all;}
.num{font-family:var(--mono); font-size:12.5px; color:var(--term-pro); font-weight:600;}
.tag{display:inline-flex; align-items:center; font-size:11.5px; padding:2px 9px; border-radius:999px; background:var(--card-h); border:1px solid var(--line2); color:var(--muted); font-family:var(--mono);}
.tf-inline .tag + .tag{margin-left:5px;}
.tag.type{background:color-mix(in srgb,var(--term-pro) 12%,transparent); border-color:transparent; color:var(--term-pro); font-weight:600;}
.bool{font-family:var(--mono); font-size:12px; font-weight:700; padding:2px 9px; border-radius:6px; letter-spacing:.02em;}
.bool.t{color:var(--term-success); background:color-mix(in srgb,var(--term-success) 15%,transparent);}
.bool.f{color:var(--term-danger); background:color-mix(in srgb,var(--term-danger) 15%,transparent);}
.diff .del{color:var(--git-removed);} .diff .add{color:var(--git-added);}

/* tool result */
.tool-res{border-top:1px dashed var(--line2);}
.res-k{padding:9px 14px 0; color:var(--faint);}
.tool-res pre{padding:6px 14px 12px; color:var(--muted); max-height:340px; overflow:auto; white-space:pre-wrap; word-break:break-word;}
.tool-res.err pre{color:var(--term-danger);}
.trunc{padding:6px 14px; font-size:11px; color:var(--faint);}
.sys-note{font-size:12px; color:var(--term-warning); background:color-mix(in srgb,var(--term-warning) 12%, transparent); border:1px solid color-mix(in srgb,var(--term-warning) 30%, transparent); border-radius:9px; padding:7px 12px;}

.turn.cmd{display:flex; align-items:baseline; gap:10px; flex-wrap:wrap; margin:12px 0; padding-left:2px;}
.cmd-chip{font-family:var(--mono); font-size:12px; font-weight:600; color:var(--term-accent); background:color-mix(in srgb,var(--term-accent) 11%,transparent); border-radius:7px; padding:2px 10px; flex:none;}
.cmd-out{font-family:var(--mono); font-size:12px; color:var(--term-success);}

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
# PALETTE — Cursor design-token reference page
# ===========================================================================
PALETTE_CSS = r"""
.palette-page{position:relative; z-index:1; max-width:1040px; margin:0 auto; padding:0 22px 76px;}
.palette-top{padding:52px 0 12px; display:flex; gap:20px; align-items:center;}
.palette-heading{min-width:0;}
.palette-heading h1{margin:0; font-size:29px; font-weight:700; letter-spacing:-.025em; line-height:1.1;}
.palette-heading h1 .dim{color:var(--faint); font-weight:600;}
.palette-heading p{margin:8px 0 0; max-width:68ch; color:var(--muted); font-size:13.5px;}
.palette-actions{margin-left:auto; display:flex; align-items:center; gap:9px; flex:none;}
.palette-actions .theme-toggle{margin-left:0;}
.palette-back{display:inline-flex; align-items:center; height:34px; padding:0 11px; border:1px solid var(--line2); border-radius:9px; background:var(--card); color:var(--muted); box-shadow:var(--shadow-sm); font-size:12.5px;}
.palette-back:hover{color:var(--accent-ink); border-color:var(--accent); background:var(--card-h);}
.palette-hint{margin:16px 0 0; padding:11px 13px; border:1px solid var(--line); border-radius:10px; background:var(--card2); color:var(--faint); font-size:12.5px;}
.palette-hint b{color:var(--ink);}
.palette-section{margin-top:38px;}
.palette-section h2{margin:0; font-size:19px; font-weight:680; letter-spacing:-.015em;}
.palette-section .sub{margin:4px 0 15px; max-width:74ch; color:var(--faint); font-size:13px;}
.palette-grid{display:grid; grid-template-columns:repeat(auto-fill,minmax(250px,1fr)); gap:14px;}
.palette-token{overflow:hidden; display:flex; flex-direction:column; min-height:222px; background:var(--card); border:1px solid var(--line); border-radius:14px; box-shadow:var(--shadow);}
.palette-swatch{height:78px; position:relative; cursor:pointer; border-bottom:1px solid var(--line); background-color:var(--card2); background-image:linear-gradient(45deg,var(--line) 25%,transparent 25%),linear-gradient(-45deg,var(--line) 25%,transparent 25%),linear-gradient(45deg,transparent 75%,var(--line) 75%),linear-gradient(-45deg,transparent 75%,var(--line) 75%); background-size:16px 16px; background-position:0 0,0 8px,8px -8px,-8px 0;}
.palette-swatch::before{content:""; position:absolute; inset:0; background:var(--swatch);}
.palette-swatch::after{content:"copy var"; position:absolute; right:9px; bottom:8px; padding:2px 6px; border-radius:5px; background:var(--card); color:var(--faint); font-size:9px; letter-spacing:.06em; text-transform:uppercase; opacity:0; transition:opacity .14s ease;}
.palette-swatch:hover::after{opacity:1;}
.palette-token-body{padding:12px 14px 14px; display:flex; flex:1; flex-direction:column;}
.palette-var{font-family:var(--mono); font-size:13px; font-weight:700; color:var(--ink);}
.palette-values{display:flex; gap:6px; flex-wrap:wrap; margin:8px 0 10px;}
.palette-hex{display:inline-flex; align-items:center; gap:5px; padding:2px 8px; border:1px solid var(--line); border-radius:7px; background:var(--card2); color:var(--muted); font-family:var(--mono); font-size:10.5px; cursor:pointer;}
.palette-hex .mode{color:var(--faint); font-family:var(--font); font-size:9px; letter-spacing:.05em; text-transform:uppercase;}
.palette-hex.active{border-color:var(--accent); color:var(--accent-ink); font-weight:700;}
.palette-hex.done{border-color:var(--term-success); color:var(--term-success);}
.palette-role{color:var(--muted); font-size:12.5px; line-height:1.48;}
.palette-example{margin-top:auto; padding-top:11px; border-top:1px dashed var(--line); color:var(--muted); font-size:12px;}
.palette-terminal{display:flex; gap:9px; flex-wrap:wrap; align-items:center; font-family:var(--mono);}
.palette-terminal .accent{color:var(--term-accent);}.palette-terminal .success{color:var(--term-success);}.palette-terminal .danger{color:var(--term-danger);}.palette-terminal .warning{color:var(--term-warning);}.palette-terminal .pro{color:var(--term-pro);}
.palette-ui-demo{display:flex; gap:8px; align-items:center; flex-wrap:wrap;}
.palette-ui-demo .button{padding:5px 10px; border-radius:7px; background:var(--accent); color:var(--bg); font-weight:650;}
.palette-ui-demo .chip{padding:3px 9px; border-radius:999px; background:var(--accent-soft); color:var(--accent-ink);}
.palette-toast{position:fixed; z-index:80; left:50%; bottom:24px; transform:translate(-50%,140%); padding:9px 14px; border-radius:9px; background:var(--ink); color:var(--bg); box-shadow:0 12px 28px rgba(0,0,0,.28); font-family:var(--mono); font-size:12px; transition:transform .25s ease;}
.palette-toast.show{transform:translate(-50%,0);}
.palette-footer{margin-top:38px; padding-top:18px; border-top:1px solid var(--line); color:var(--faint); font-size:12.5px;}
.palette-footer code{font-family:var(--mono); color:var(--muted);}
@media (max-width:680px){.palette-top{align-items:flex-start; flex-wrap:wrap;}.palette-top>.cursor-mascot{width:82px;height:82px;}.palette-heading{flex:1;min-width:200px;}.palette-actions{width:100%;justify-content:flex-end;}.palette-grid{grid-template-columns:1fr;}}
"""

PALETTE_JS = r"""
(function(){
  var GROUPS=[
    {name:"Canvas & atmosphere",sub:"Neutral page foundations and the barely-there monochrome glows behind them.",tokens:[
      {v:"--bg",l:"#f7f7f5",d:"#0b0b0b",role:"Primary page canvas — soft near-white in light mode and an ink-black field in dark mode."},
      {v:"--bg2",l:"#ededeb",d:"#060606",role:"Recessed wells behind terminal fields, code, and inset content."},
      {v:"--glow1",l:"rgba(0,0,0,.035)",d:"rgba(255,255,255,.055)",role:"Top-left atmospheric glow; intentionally achromatic."},
      {v:"--glow2",l:"rgba(255,255,255,.85)",d:"rgba(255,255,255,.025)",role:"Counter-glow that keeps both themes dimensional without adding hue."}
    ]},
    {name:"Surfaces",sub:"The grayscale planes that establish elevation and hover state.",tokens:[
      {v:"--card",l:"#fff",d:"#151515",role:"Primary cards, panels, and controls."},
      {v:"--card2",l:"#f2f2f0",d:"#1d1d1d",role:"Secondary surfaces, pills, and tool bodies."},
      {v:"--card-h",l:"#eaeae8",d:"#252525",role:"Hover and lifted interaction surface."}
    ]},
    {name:"Ink & structure",sub:"Text hierarchy and the two border strengths used throughout the browser.",tokens:[
      {v:"--ink",l:"#111",d:"#f5f5f3",role:"Primary text and the strongest monochrome mark."},
      {v:"--muted",l:"#5f5f5c",d:"#b1b1ad",role:"Secondary copy, metadata, and supporting labels."},
      {v:"--faint",l:"#92928e",d:"#72726e",role:"Tertiary labels, timestamps, and placeholders."},
      {v:"--line",l:"#e1e1de",d:"#2b2b2a",role:"Quiet dividers and card borders."},
      {v:"--line2",l:"#cacac6",d:"#41413f",role:"Stronger control and input borders."}
    ]},
    {name:"Monochrome interaction",sub:"Black-and-white identity tokens, plus the one yellow moment of delight.",tokens:[
      {v:"--accent",l:"#151515",d:"#fff",role:"Primary action fill and focus identity.",ex:'<div class="palette-ui-demo"><span class="button">Action</span></div>'},
      {v:"--accent-ink",l:"#111",d:"#fff",role:"High-emphasis labels and selected values."},
      {v:"--accent-soft",l:"#e9e9e7",d:"rgba(255,255,255,.105)",role:"Selected pills and low-emphasis active fills.",ex:'<div class="palette-ui-demo"><span class="chip">Selected</span></div>'},
      {v:"--theme-delight",l:"#f6c84a",d:"#f6c84a",role:"The moon/sun hover glow. Identical across themes so the icon swap never flickers in hue.",ex:'<span style="color:var(--theme-delight);font-size:20px">☀︎</span>'}
    ]},
    {name:"Mascot neutrals",sub:"The grayscale material ramp shared by Pointer, Caret, and Patch.",tokens:[
      {v:"--m-body",l:"#2d2d2d",d:"#c9c9c6",role:"Primary character body."},
      {v:"--m-hi",l:"#5e5e5c",d:"#f4f4f1",role:"Clay highlight and light-facing planes."},
      {v:"--m-lo",l:"#0c0c0c",d:"#858582",role:"Grounding shadow and dimensional low tone."},
      {v:"--m-eye",l:"#0d0d0d",d:"#171717",role:"Eyes and facial detail."},
      {v:"--m-spark",l:"#fff",d:"#fff",role:"Pure-white cursor patches and spark details."},
      {v:"--mascot-halo",l:"rgba(0,0,0,.055)",d:"rgba(255,255,255,.10)",role:"Soft field behind the active mascot."},
      {v:"--mascot-ring",l:"rgba(0,0,0,.22)",d:"rgba(255,255,255,.28)",role:"Fine orbit ring around the mascot."}
    ]},
    {name:"Terminal semantics",sub:"Preserved exactly from the Claude terminal reference: restrained in light mode, neon in dark mode.",tokens:[
      {v:"--term-accent",l:"#184f95",d:"#6da7ec",role:"Commands, tool names, filenames, and links.",ex:'<div class="palette-terminal"><span class="accent">python3</span></div>'},
      {v:"--term-success",l:"#006300",d:"#0ca30c",role:"Paths, strings, successful output, and true values.",ex:'<div class="palette-terminal"><span class="success">serve.py</span></div>'},
      {v:"--term-danger",l:"#8e2626",d:"#ec7e7e",role:"Errors and destructive terminal states.",ex:'<div class="palette-terminal"><span class="danger">error</span></div>'},
      {v:"--term-warning",l:"#734500",d:"#db9300",role:"Warnings and cautionary system notes.",ex:'<div class="palette-terminal"><span class="warning">warning</span></div>'},
      {v:"--term-pro",l:"#4a3aa7",d:"#a096eb",role:"Reasoning, premium, and secondary tool emphasis.",ex:'<div class="palette-terminal"><span class="pro">thinking</span></div>'}
    ]},
    {name:"Diff & version control",sub:"High-signal additions, removals, and modifications in both themes.",tokens:[
      {v:"--git-added",l:"#1e9e3c",d:"#32d74b",role:"Added lines and positive diffs.",ex:'<div class="palette-terminal"><span style="color:var(--git-added)">+250</span></div>'},
      {v:"--git-removed",l:"#cd2054",d:"#ff2c56",role:"Removed lines and negative diffs.",ex:'<div class="palette-terminal"><span style="color:var(--git-removed)">-12</span></div>'},
      {v:"--git-modified",l:"#98801f",d:"#ffd014",role:"Modified files and changed states.",ex:'<div class="palette-terminal"><span style="color:var(--git-modified)">modified</span></div>'}
    ]}
  ];

  function card(token){
    return '<article class="palette-token">'+
      '<div class="palette-swatch" style="--swatch:var('+token.v+')" data-copy="var('+token.v+')" title="Copy var('+token.v+')"></div>'+
      '<div class="palette-token-body"><div class="palette-var">'+token.v+'</div>'+
      '<div class="palette-values"><button class="palette-hex" data-theme-chip="light" data-copy="'+token.l+'"><span class="mode">light</span>'+token.l+'</button>'+
      '<button class="palette-hex" data-theme-chip="dark" data-copy="'+token.d+'"><span class="mode">dark</span>'+token.d+'</button></div>'+
      '<div class="palette-role">'+token.role+'</div>'+(token.ex?'<div class="palette-example">'+token.ex+'</div>':'')+'</div></article>';
  }
  var main=document.getElementById('palette-main'), html='';
  GROUPS.forEach(function(group){
    html+='<section class="palette-section"><h2>'+group.name+'</h2><p class="sub">'+group.sub+'</p><div class="palette-grid">'+group.tokens.map(card).join('')+'</div></section>';
  });
  main.innerHTML=html;

  function currentDark(){
    var theme=document.documentElement.getAttribute('data-theme');
    return theme?theme==='dark':window.matchMedia&&matchMedia('(prefers-color-scheme: dark)').matches;
  }
  function markActive(){
    var dark=currentDark();
    document.querySelectorAll('[data-theme-chip]').forEach(function(chip){
      chip.classList.toggle('active',chip.getAttribute('data-theme-chip')===(dark?'dark':'light'));
    });
  }
  new MutationObserver(markActive).observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']});
  var media=window.matchMedia&&matchMedia('(prefers-color-scheme: dark)');
  if(media&&media.addEventListener)media.addEventListener('change',markActive);
  markActive();

  var toast=document.getElementById('palette-toast'), toastTimer;
  function legacyCopy(value){
    var area=document.createElement('textarea');area.value=value;area.style.cssText='position:fixed;opacity:0';document.body.appendChild(area);area.select();
    try{document.execCommand('copy');}catch(_){}document.body.removeChild(area);
  }
  function copied(value,element){
    toast.textContent='Copied '+value;toast.classList.add('show');clearTimeout(toastTimer);toastTimer=setTimeout(function(){toast.classList.remove('show');},1500);
    if(element&&element.classList.contains('palette-hex')){element.classList.add('done');setTimeout(function(){element.classList.remove('done');},900);}
  }
  main.addEventListener('click',function(event){
    var element=event.target.closest('[data-copy]');if(!element)return;var value=element.getAttribute('data-copy');
    if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(value).then(function(){copied(value,element);},function(){legacyCopy(value);copied(value,element);});
    else{legacyCopy(value);copied(value,element);}
  });
})();
"""

# ===========================================================================
# THEME — inline <head> snippet + toggle button, inlined into every page by both
# build scripts. The snippet applies any saved choice before first paint (no
# flash of the wrong theme), then wires the button on DOMContentLoaded. State:
# no attribute = follow the OS; data-theme="dark"/"light" = explicit override.
# ===========================================================================
THEME_HEAD = r"""<script>
(function(){
  var e=document.documentElement, queryTheme="", queryMascot="";
  try{
    var params=new URL(location.href).searchParams;
    queryTheme=params.get("theme")||"";
    queryMascot=params.get("mascot")||"";
  }catch(_){}
  try{
    var savedTheme=queryTheme||localStorage.getItem("theme");
    if(savedTheme==="light"||savedTheme==="dark")e.setAttribute("data-theme",savedTheme);
  }catch(_){if(queryTheme==="light"||queryTheme==="dark")e.setAttribute("data-theme",queryTheme);}
  try{
    var savedMascot=queryMascot||localStorage.getItem("cursor-mascot");
    if(savedMascot==="pointer"||savedMascot==="caret"||savedMascot==="patch")e.setAttribute("data-mascot",savedMascot);
  }catch(_){if(queryMascot==="pointer"||queryMascot==="caret"||queryMascot==="patch")e.setAttribute("data-mascot",queryMascot);}

  var M=[["pointer","Pointer"],["caret","Caret"],["patch","Patch"]];
  function resolvedTheme(){
    return e.getAttribute("data-theme")||((window.matchMedia&&matchMedia("(prefers-color-scheme: dark)").matches)?"dark":"light");
  }
  function mascotIndex(){
    var id=e.getAttribute("data-mascot")||"pointer";
    for(var i=0;i<M.length;i++)if(M[i][0]===id)return i;
    return 0;
  }
  function syncTheme(){
    var b=document.querySelector("[data-theme-toggle]");
    if(!b)return;
    var dark=resolvedTheme()==="dark", label=dark?"Switch to light mode":"Switch to dark mode";
    b.setAttribute("aria-pressed",dark?"true":"false");
    b.setAttribute("aria-label",label);
    b.title=label;
  }
  function syncMascot(){
    var i=mascotIndex(), current=M[i], next=M[(i+1)%M.length], buttons=document.querySelectorAll("[data-mascot-toggle]");
    e.setAttribute("data-mascot",current[0]);
    for(var j=0;j<buttons.length;j++){
      var label=current[1]+", the Cursor mascot. Click to meet "+next[1]+".";
      buttons[j].setAttribute("aria-label",label);
      buttons[j].title=label;
    }
  }
  function withSettings(href){
    try{
      var url=new URL(href,location.href);
      var internal=(url.protocol==="file:"&&location.protocol==="file:")||url.origin===location.origin;
      if(!internal)return href;
      url.searchParams.set("theme",resolvedTheme());
      url.searchParams.set("mascot",M[mascotIndex()][0]);
      return url.href;
    }catch(_){return href;}
  }
  function writeSettings(){
    var theme=resolvedTheme(), mascot=M[mascotIndex()][0];
    try{localStorage.setItem("theme",theme);localStorage.setItem("cursor-mascot",mascot);}catch(_){}
    try{history.replaceState(null,"",withSettings(location.href));}catch(_){}
  }
  function syncLinks(){
    var links=document.querySelectorAll("a[href]");
    for(var i=0;i<links.length;i++){
      var href=links[i].getAttribute("href");
      if(href&&href.charAt(0)!=="#")links[i].setAttribute("href",withSettings(href));
    }
  }

  window.__carrySettings=withSettings;
  window.__syncSettingsLinks=syncLinks;
  window.__toggleTheme=function(){
    e.setAttribute("data-theme",resolvedTheme()==="dark"?"light":"dark");
    syncTheme();writeSettings();syncLinks();
  };
  window.__cycleMascot=function(button){
    e.setAttribute("data-mascot",M[(mascotIndex()+1)%M.length][0]);
    button.classList.remove("is-performing");void button.offsetWidth;
    button.classList.add("is-performing");
    window.setTimeout(function(){button.classList.remove("is-performing");},900);
    syncMascot();writeSettings();syncLinks();
  };

  document.addEventListener("DOMContentLoaded",function(){
    var themeButton=document.querySelector("[data-theme-toggle]");
    if(themeButton)themeButton.addEventListener("click",window.__toggleTheme);
    var mascotButtons=document.querySelectorAll("[data-mascot-toggle]");
    for(var i=0;i<mascotButtons.length;i++)(function(button){
      button.addEventListener("click",function(){window.__cycleMascot(button);});
    })(mascotButtons[i]);
    document.addEventListener("click",function(event){
      var target=event.target&&event.target.closest?event.target.closest("a[href]"):null;
      if(target)target.setAttribute("href",withSettings(target.getAttribute("href")));
    },true);
    syncTheme();syncMascot();writeSettings();syncLinks();
  });
})();
</script>
"""

THEME_BTN = (
    '<button class="theme-toggle" data-theme-toggle type="button" aria-label="Toggle dark mode" title="Toggle dark mode">'
    '<svg class="ic-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>'
    '<svg class="ic-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M4.93 19.07l1.41-1.41M17.66 6.34l1.41-1.41"/></svg>'
    '</button>'
)
