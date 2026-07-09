#!/usr/bin/env python3
"""
Build a static, no-server browser for Cursor conversations, grouped by project.

Reads Cursor's local SQLite (no network): global chat store + per-workspace folder
mapping, renders one transcript page per conversation, and emits a searchable index
in the same design language as the Claude Code session browser.

IMPORTANT — cost is a ROUGH VISIBLE-TEXT EQUIVALENT, not a bill. Cursor's local
bubble token counters are currently zero, so this tokenizes the unique text rendered
in the transcript (~chars/4) and applies a model rate when one can be detected. It
cannot reconstruct replayed/cached conversation context, cache writes, hidden
file/codebase context, plan credits, or Cursor's final billed usage.

Rebuild any time:  python3 build_cursor.py
"""
import argparse, os, re, json, html, glob, shutil, sqlite3, tempfile, urllib.parse, webbrowser
from collections import Counter
from datetime import datetime
from pathlib import Path

from assets_data import (BASE_CSS, INDEX_CSS, INDEX_JS, PALETTE_CSS, PALETTE_JS,
                         TXN_CSS, TXN_JS, THEME_HEAD, THEME_BTN)  # shared design system

HOME = os.path.expanduser("~")
SOURCE_DIR = os.path.dirname(os.path.abspath(__file__))
CUR  = os.path.join(HOME, "Library", "Application Support", "Cursor", "User")
GLOBAL_DB = os.path.join(CUR, "globalStorage", "state.vscdb")
WS_DIR    = os.path.join(CUR, "workspaceStorage")
# Generated pages belong beside this script, wherever the repository was cloned.
OUT = SOURCE_DIR

# ---- visible-text cost profiles, USD per 1M tokens -----------------------
# Cursor's local model ids are not a billing ledger. These profiles only improve
# the relative ranking over pricing every conversation as Sonnet. Unknown ids use
# the explicit fallback below; update these values when provider prices change.
FALLBACK_PRICE_IN, FALLBACK_PRICE_OUT = 3.0, 15.0
FALLBACK_RATE_LABEL = "fallback Sonnet-class ($3 in / $15 out per 1M)"

NOW = datetime.now()
MONTHS = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

def esc(s): return html.escape(s if isinstance(s, str) else str(s))

def est_tokens_from_chars(n):
    return (max(0, n) + 3) // 4

def estimate_text(value):
    """Stable text form for rough token estimation of tool payloads."""
    if value in (None, ""):
        return ""
    if isinstance(value, (dict, list)):
        return json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    return str(value)

def model_display_name(model_id):
    mid = (model_id or "").lower()
    if mid in ("", "default", "auto"):
        return "Auto"
    if "composer-1.5" in mid:
        return "Composer 1.5"
    if "composer-2.5" in mid:
        return "Composer 2.5"
    if "fable-5" in mid:
        return "Claude Fable 5"
    m = re.search(r"(?:claude[-_])?(\d+)[.-](\d+)[-_]opus|opus[-_](\d+)[.-](\d+)", mid)
    if m:
        major, minor = (m.group(1), m.group(2)) if m.group(1) else (m.group(3), m.group(4))
        return f"Claude Opus {major}.{minor}"
    m = re.search(r"(?:claude[-_])?(\d+)[.-](\d+)[-_]sonnet|sonnet[-_](\d+)[.-](\d+)", mid)
    if m:
        major, minor = (m.group(1), m.group(2)) if m.group(1) else (m.group(3), m.group(4))
        return f"Claude Sonnet {major}.{minor}"
    return model_id.replace("-", " ").strip().title() if model_id else "Auto"

def rate_for_model(model_id):
    """Return (input, output, label) for model-equivalent visible text."""
    mid = (model_id or "").lower()
    if mid in ("", "default", "auto"):
        return 1.25, 6.0, "Auto ($1.25 in / $6 out per 1M)"
    if "composer-1.5" in mid:
        return 3.5, 17.5, "Composer 1.5 list rate ($3.50 in / $17.50 out per 1M)"
    if "fable-5" in mid:
        return 10.0, 50.0, "Claude Fable 5 ($10 in / $50 out per 1M)"
    if "opus" in mid and re.search(r"4[._-](?:5|6|7|8)", mid):
        return 5.0, 25.0, "Claude Opus 4.x ($5 in / $25 out per 1M)"
    if "sonnet" in mid and re.search(r"4[._-](?:5|6)", mid):
        return 3.0, 15.0, "Claude Sonnet 4.x ($3 in / $15 out per 1M)"
    return FALLBACK_PRICE_IN, FALLBACK_PRICE_OUT, FALLBACK_RATE_LABEL

def fmt_dt(ms):
    if not ms: return ""
    d = datetime.fromtimestamp(ms/1000)
    return f"{MONTHS[d.month-1]} {d.day}, {d.year}"
def fmt_dt_time(ms):
    if not ms: return ""
    d = datetime.fromtimestamp(ms/1000); h = d.hour % 12 or 12; ap = "AM" if d.hour < 12 else "PM"
    return f"{MONTHS[d.month-1]} {d.day}, {d.year} · {h}:{d.minute:02d} {ap}"
def human_tokens(n):
    if not n: return "0"
    if n < 1000: return str(n)
    if n < 1_000_000: return f"{n/1000:.1f}k".replace(".0k","k")
    return f"{n/1_000_000:.2f}M"
def fmt_cost(c):
    if c <= 0: return "$0"
    if c < 0.01: return "<$0.01"
    if c < 1000: return f"${c:.2f}"
    return "$" + format(round(c), ",")

def snip(t, n=160):
    return re.sub(r"\s+", " ", t or "").strip()[:n]

# ---------------------------------------------------------------------------
# tiny markdown (escape-first, safe subset)
# ---------------------------------------------------------------------------
def md(text):
    if not text: return ""
    text = text.replace("\r\n", "\n")
    parts = text.split("```")
    out = []
    for i, seg in enumerate(parts):
        if i % 2 == 1:
            nl = seg.find("\n")
            lang = seg[:nl].strip() if nl >= 0 else ""
            code = seg[nl+1:] if nl >= 0 else seg
            lbl = f'<span class="lang">{esc(lang)}</span>' if lang else ""
            out.append(f"<pre>{lbl}<code>{esc(code)}</code></pre>")
        else:
            s = esc(seg)
            s = re.sub(r"`([^`\n]+)`", lambda m: f'<code class="ic">{m.group(1)}</code>', s)
            s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
            s = re.sub(r"(?<!\w)\*([^*\n]+)\*(?!\w)", r"<em>\1</em>", s)
            s = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)",
                       lambda m: f'<a href="{m.group(2)}" target="_blank" rel="noopener">{m.group(1)}</a>', s)
            s = s.replace("\n", "<br>")
            out.append(s)
    return "".join(out)

# ---------------------------------------------------------------------------
# read Cursor's SQLite
# ---------------------------------------------------------------------------
def open_ro(path):
    c = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    c.text_factory = lambda b: b.decode("utf-8", "replace") if isinstance(b, bytes) else b
    return c

def snapshot_global():
    """Consistent read even while Cursor is running."""
    tmp = tempfile.NamedTemporaryFile(suffix=".vscdb", delete=False).name
    src = open_ro(GLOBAL_DB); dst = sqlite3.connect(tmp)
    src.backup(dst); src.close()
    dst.text_factory = lambda b: b.decode("utf-8", "replace") if isinstance(b, bytes) else b
    return dst, tmp

def folder_map():
    """composerId -> project folder path, from each workspace's storage."""
    m = {}
    for wd in glob.glob(os.path.join(WS_DIR, "*")):
        wj, db = os.path.join(wd, "workspace.json"), os.path.join(wd, "state.vscdb")
        if not os.path.exists(db) or not os.path.exists(wj):
            continue
        try:
            folder = json.load(open(wj)).get("folder")
        except Exception:
            folder = None
        if not folder:
            continue
        path = urllib.parse.unquote(folder.replace("file://", ""))
        try:
            c = open_ro(db)
            row = c.execute("SELECT value FROM ItemTable WHERE key='composer.composerData'").fetchone()
            c.close()
            if row and row[0]:
                for comp in json.loads(row[0]).get("allComposers", []):
                    cid = comp.get("composerId")
                    if cid:
                        m[cid] = path
        except Exception:
            pass
    return m

# ---------------------------------------------------------------------------
# render one tool call bubble
# ---------------------------------------------------------------------------
COPY_SVG = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            'stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="13" height="13" rx="2"/>'
            '<path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>')

def render_tool(tf):
    name = tf.get("name") or tf.get("tool") or "tool"
    args = tf.get("rawArgs")
    if not args:
        p = tf.get("params")
        args = json.dumps(p, indent=1, ensure_ascii=False) if isinstance(p, (dict, list)) else (p or "")
    args = str(args)[:2500]
    result = tf.get("result")
    if isinstance(result, (dict, list)):
        result = json.dumps(result, ensure_ascii=False)
    result = str(result or "")
    trunc = len(result) > 6000
    result = result[:6000]
    err = " err" if str(tf.get("status", "")).lower() in ("error", "failed") else ""
    res_html = ""
    if result.strip():
        more = '<div class="trunc">… output truncated</div>' if trunc else ""
        res_html = (f'<div class="tool-res{err}"><div class="tf-k res-k">result</div>'
                    f'<pre>{esc(result)}</pre>{more}</div>')
    body = f'<div class="tool-in"><div class="tfields"><div class="tf">{_box(args)}</div></div></div>'
    icon = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
            'stroke-linejoin="round"><path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.1 2.1-2.6-.7-.7-2.6z"/></svg>')
    return (f'<details class="tool"><summary><span class="ticon">{icon}</span>'
            f'<span class="tname">{esc(name)}</span></summary>{body}{res_html}</details>')

def _box(text, mono=True):
    cls = "tbox mono" if mono else "tbox"
    return f'<div class="{cls}"><pre>{esc(text)}</pre></div>'

def extract_thinking(v):
    if not v: return ""
    if isinstance(v, str): return v
    if isinstance(v, list):
        out = []
        for x in v:
            if isinstance(x, str): out.append(x)
            elif isinstance(x, dict): out.append(x.get("text") or x.get("content") or "")
        return "\n".join(p for p in out if p)
    if isinstance(v, dict): return v.get("text") or v.get("content") or ""
    return ""

# ---------------------------------------------------------------------------
# parse one composer into a session dict (+ rendered transcript)
# ---------------------------------------------------------------------------
def parse_composer(cid, comp, folder, get_bubble):
    name = (comp.get("name") or "").strip() or "Untitled conversation"
    created = comp.get("createdAt")
    updated = comp.get("lastUpdatedAt") or created
    mode = comp.get("unifiedMode") or comp.get("forceMode") or ""
    files_changed = comp.get("filesChangedCount")
    headers = comp.get("fullConversationHeadersOnly") or []

    turns, pending = [], []
    n_user = n_asst = n_tool = 0
    in_chars = out_chars = 0
    first_prompt = ""
    detected_models = Counter()

    def flush():
        nonlocal n_asst
        if pending:
            n_asst += 1
            turns.append('<div class="turn asst"><div class="who">Cursor</div>' + "".join(pending) + '</div>')
            pending.clear()

    for h in headers:
        b = get_bubble(cid, h.get("bubbleId"))
        if not b:
            continue
        if h.get("type") == 1:  # user
            flush()
            txt = (b.get("text") or "").strip()
            if not txt:
                continue
            n_user += 1; in_chars += len(txt)
            if not first_prompt:
                first_prompt = txt
            turns.append(f'<div class="turn user"><div class="who">You</div>'
                         f'<div class="bubble">{md(txt)}</div></div>')
        else:                    # assistant bubble = one block
            model_info = b.get("modelInfo")
            if isinstance(model_info, dict) and model_info.get("modelName"):
                detected_models[model_info["modelName"]] += 1
            txt = (b.get("text") or "").strip()
            if txt:
                out_chars += len(txt); pending.append(f'<div class="bubble">{md(txt)}</div>')
            th = extract_thinking(b.get("allThinkingBlocks") or b.get("thinking")).strip()
            if th:
                out_chars += len(th)
                pending.append('<details class="think"><summary>Thought for a moment</summary>'
                               f'<div class="think-body">{md(th)}</div></details>')
            tf = b.get("toolFormerData")
            if isinstance(tf, dict):
                n_tool += 1
                pending.append(render_tool(tf))
                out_chars += len(estimate_text(tf.get("rawArgs") or tf.get("params")))
                in_chars  += len(estimate_text(tf.get("result")))
            for cb in (b.get("codeBlocks") or []):
                if not isinstance(cb, dict):
                    continue
                code = cb.get("content") or cb.get("code") or cb.get("text") or ""
                if code:
                    # Some Cursor versions also include the same code in bubble text.
                    # Render the structured block, but do not count duplicated text twice.
                    if code not in txt:
                        out_chars += len(code)
                    lang = cb.get("languageId") or cb.get("language") or ""
                    lbl = f'<span class="lang">{esc(lang)}</span>' if lang else ""
                    pending.append(f'<div class="bubble"><pre>{lbl}<code>{esc(code[:8000])}</code></pre></div>')
    flush()

    model_config = comp.get("modelConfig")
    configured_model = model_config.get("modelName") if isinstance(model_config, dict) else None
    model_id = detected_models.most_common(1)[0][0] if detected_models else (configured_model or "default")
    price_in, price_out, rate_label = rate_for_model(model_id)
    tok_in = est_tokens_from_chars(in_chars)
    tok_out = est_tokens_from_chars(out_chars)
    cost = (tok_in * price_in + tok_out * price_out) / 1_000_000.0

    return {
        "id": cid, "title": name, "folder": folder,
        "repo_name": os.path.basename(folder.rstrip("/")) if folder else "(no project)",
        "mode": mode, "created": created, "updated": updated,
        "files_changed": files_changed,
        "n_user": n_user, "n_asst": n_asst, "n_tool": n_tool,
        "tok_in": tok_in, "tok_out": tok_out, "cost": cost,
        "model_id": model_id, "model": model_display_name(model_id),
        "rate_label": rate_label,
        "first_prompt": first_prompt,
        "transcript": "\n".join(turns),
    }

# ---------------------------------------------------------------------------
# page assembly
# ---------------------------------------------------------------------------
def pill(t, cls="", title=""):
    tt = f' title="{esc(title)}"' if title else ""
    return f'<span class="pill {cls}"{tt}>{t}</span>'

MASCOT_ASSETS = (
    "pointer-light.png", "pointer-dark.png",
    "caret-light.png", "caret-dark.png",
    "patch-light.png", "patch-dark.png",
)

def cursor_mascot(asset_root, compact=False):
    root = asset_root.rstrip("/")
    cls = "cursor-mascot compact" if compact else "cursor-mascot"
    return (
        f'<button class="{cls}" data-mascot-toggle type="button" '
        'aria-label="Pointer, the Cursor mascot. Click to meet Caret." '
        'title="Pointer, the Cursor mascot. Click to meet Caret.">'
        '<span class="mascot-set" data-mascot-name="pointer" aria-hidden="true">'
        f'<img class="mascot-light" src="{root}/pointer-light.png" alt="" width="458" height="640">'
        f'<img class="mascot-dark" src="{root}/pointer-dark.png" alt="" width="457" height="640">'
        '</span>'
        '<span class="mascot-set" data-mascot-name="caret" aria-hidden="true">'
        f'<img class="mascot-light" src="{root}/caret-light.png" alt="" width="640" height="560">'
        f'<img class="mascot-dark" src="{root}/caret-dark.png" alt="" width="640" height="542">'
        '</span>'
        '<span class="mascot-set" data-mascot-name="patch" aria-hidden="true">'
        f'<img class="mascot-light" src="{root}/patch-light.png" alt="" width="581" height="640">'
        f'<img class="mascot-dark" src="{root}/patch-dark.png" alt="" width="592" height="640">'
        '</span>'
        '</button>'
    )

CURSOR_MASCOT = cursor_mascot("assets/mascots")
TXN_MASCOT = cursor_mascot("../assets/mascots", compact=True)

def build_txn(s):
    cid = s["id"]
    span = fmt_dt_time(s["updated"]) if fmt_dt(s["created"]) == fmt_dt(s["updated"]) else \
           f'{fmt_dt(s["created"])} → {fmt_dt(s["updated"])}'
    subs = [pill(esc(span))]
    subs.append(pill(f'{s["n_user"] + s["n_asst"]} messages'))
    if s["n_tool"]:
        subs.append(pill(f'{s["n_tool"]} tool calls'))
    if s["mode"]:
        subs.append(pill(esc(s["mode"]), "accent"))
    if s["model"]:
        subs.append(pill(esc(s["model"])))
    if s["cost"] > 0:
        subs.append(pill("≈ " + esc(fmt_cost(s["cost"])), "cost",
                         title="visible-text model-rate equivalent — not a bill"))

    kv = []
    def add(k, v, mono=False):
        if v not in (None, "", 0):
            kv.append(f'<div><div class="k">{esc(k)}</div><div class="v{" mono" if mono else ""}">{v}</div></div>')
    add("Project", esc(s["repo_name"]))
    add("Folder", esc(s["folder"]) if s["folder"] else "(not tied to a workspace)", mono=True)
    add("Mode", esc(s["mode"]))
    add("Model", esc(s["model"]))
    add("Created", esc(fmt_dt_time(s["created"])))
    add("Last active", esc(fmt_dt_time(s["updated"])))
    add("Messages", f'{s["n_user"]} from you · {s["n_asst"]} from Cursor')
    if s["n_tool"]:
        add("Tool calls", str(s["n_tool"]))
    if s["files_changed"]:
        add("Files changed", str(s["files_changed"]))
    add("Est. tokens", f'{human_tokens(s["tok_out"])} out · {human_tokens(s["tok_in"])} in (visible text)')
    if s["cost"] > 0:
        kv.append('<div><div class="k">Est. cost</div>'
                  f'<div class="v"><span class="costv">{esc(fmt_cost(s["cost"]))}</span>'
                  '<div class="costbd">visible-text equivalent — not billed spend</div></div></div>')
    add("Pricing profile", esc(s["rate_label"]))

    disclaimer = ('<div class="linkrow"><div class="sys-note" style="width:100%">'
                  f'Cost &amp; tokens are a <b>visible-text model-rate equivalent</b>: unique rendered text (~chars÷4) at '
                  f'{esc(s["rate_label"])}. Cursor billing also depends on replayed/cached context, cache writes and reads, '
                  f'hidden file/codebase context, the actual model used, and plan credits, so the real charge may be higher '
                  f'or lower. Use Cursor\'s usage dashboard as the billing source of truth.</div></div>')

    crumb = f'<b>{esc(s["repo_name"])}</b>' + (f' · {esc(fmt_dt(s["updated"]))}' if s["updated"] else "")
    transcript = s["transcript"] or '<p style="color:var(--faint)">No renderable messages in this conversation.</p>'
    title = esc(s["title"])
    return (
        "<!doctype html><html lang=\"en\"><head>\n<meta charset=\"UTF-8\">\n"
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
        f"<meta name=\"color-scheme\" content=\"light dark\">\n{THEME_HEAD}"
        f"<title>{title} — Cursor conversation</title>\n"
        "<link rel=\"stylesheet\" href=\"../assets/base.css\">\n"
        "<link rel=\"stylesheet\" href=\"../assets/transcript.css\">\n"
        "</head><body>\n<div class=\"page\">\n"
        "  <div class=\"topbar\">\n"
        "    <a class=\"back\" href=\"../index.html\"><svg width=\"15\" height=\"15\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M19 12H5M12 19l-7-7 7-7\"/></svg> All conversations</a>\n"
        f"    <div class=\"crumb\">{crumb}</div>\n    {TXN_MASCOT}\n    {THEME_BTN}\n  </div>\n"
        f"  <div class=\"head\"><h1>{title}</h1><div class=\"sub\">{''.join(subs)}</div></div>\n"
        "  <div class=\"meta\">\n"
        "    <div class=\"resume\">\n"
        f"      <div class=\"cmd id\"><span class=\"lbl\">Conversation ID</span><code>{esc(cid)}</code>"
        f"<button class=\"copy\" data-copy=\"{esc(cid)}\">{COPY_SVG}<span class=\"lab\">Copy</span></button></div>\n"
        "    </div>\n"
        f"    <div class=\"kv\">{''.join(kv)}</div>\n{disclaimer}\n  </div>\n"
        "  <div class=\"tctl\"><h3>Transcript</h3><span class=\"spacer\"></span>"
        "<button class=\"txtbtn\" id=\"expandAll\">Expand all</button>"
        "<button class=\"txtbtn\" id=\"collapseAll\">Collapse all</button></div>\n"
        f"  {transcript}\n</div>\n<script src=\"../assets/transcript.js\"></script>\n</body></html>\n"
    )

def build_index(sessions_json, repos_json, n, n_repos, span, grand_total):
    return (
        "<!doctype html><html lang=\"en\"><head>\n<meta charset=\"UTF-8\">\n"
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
        f"<meta name=\"color-scheme\" content=\"light dark\">\n{THEME_HEAD}<title>Cursor Conversations</title>\n"
        "<link rel=\"stylesheet\" href=\"assets/base.css\">\n<link rel=\"stylesheet\" href=\"assets/index.css\">\n"
        "</head><body>\n<div class=\"page\">\n  <header class=\"top\">\n"
        f"    {CURSOR_MASCOT}\n    <div class=\"hgroup\">\n"
        "      <h1>Cursor <span class=\"dim\">conversations</span></h1>\n"
        f"      <p class=\"lede\">Every Cursor chat on this Mac — <b>{n}</b> conversations across <b>{n_repos}</b> projects, {span}. "
        f"Grouped by project. <b>Cost is a rough visible-text equivalent</b> (~{esc(fmt_cost(grand_total))}, using detected "
        "model profiles where available) — not billed spend. Cursor's usage dashboard is the source of truth.</p>\n"
        f"    </div>\n    {THEME_BTN}\n  </header>\n"
        "  <div class=\"toolbar\">\n    <div class=\"row\">\n"
        "      <div class=\"search\"><span class=\"si\"><svg width=\"16\" height=\"16\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\"><circle cx=\"11\" cy=\"11\" r=\"7\"/><path d=\"M21 21l-4.3-4.3\"/></svg></span>\n"
        "        <input id=\"q\" type=\"text\" placeholder=\"Search titles, prompts, projects, IDs…\" autocomplete=\"off\" spellcheck=\"false\">\n"
        "        <button class=\"clr\" id=\"clr\" aria-label=\"Clear\"><svg width=\"15\" height=\"15\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\"><path d=\"M6 6l12 12M18 6L6 18\"/></svg></button></div>\n"
        "      <div class=\"seg\" role=\"group\" aria-label=\"Sort\">\n"
        "        <button data-sort=\"recent\" aria-pressed=\"true\">Recent</button><button data-sort=\"oldest\" aria-pressed=\"false\">Oldest</button>\n"
        "        <button data-sort=\"msgs\" aria-pressed=\"false\">Most active</button><button data-sort=\"cost\" aria-pressed=\"false\">Costliest</button>\n"
        "      </div>\n    </div>\n    <div class=\"row\">\n"
        f"      <button class=\"chip\" data-cat=\"all\" aria-pressed=\"true\">All <span class=\"c\">{n}</span></button>\n"
        "      <span class=\"spacer\"></span>\n      <button class=\"txtbtn\" id=\"expand\">Expand all</button>\n"
        "      <button class=\"txtbtn\" id=\"collapse\">Collapse all</button>\n    </div>\n  </div>\n"
        "  <main>\n    <p class=\"count\" id=\"count\"></p>\n    <div id=\"list\"></div>\n"
        "    <div class=\"empty\" id=\"empty\" hidden><p>No conversations match your search.</p></div>\n  </main>\n</div>\n"
        f"<footer>Generated {fmt_dt(int(NOW.timestamp()*1000))} from Cursor's local storage. Re-run <code>python3 build_cursor.py</code> to refresh. Cost is an estimate, not a bill. · <a href=\"palette.html\">Cursor palette</a></footer>\n"
        f"<script>window.SESSIONS={sessions_json};window.REPOS={repos_json};</script>\n<script src=\"assets/index.js\"></script>\n</body></html>\n"
    )

def build_palette():
    return (
        "<!doctype html><html lang=\"en\"><head>\n<meta charset=\"UTF-8\">\n"
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
        f"<meta name=\"color-scheme\" content=\"light dark\">\n{THEME_HEAD}"
        "<title>The Cursor Conversations Palette</title>\n"
        "<link rel=\"stylesheet\" href=\"assets/base.css\">\n"
        "<link rel=\"stylesheet\" href=\"assets/palette.css\">\n"
        "</head><body>\n<div class=\"palette-page\">\n"
        "  <header class=\"palette-top\">\n"
        f"    {CURSOR_MASCOT}\n"
        "    <div class=\"palette-heading\"><h1>Cursor Conversations <span class=\"dim\">palette</span></h1>"
        "<p>The complete token system behind this viewer: black-and-white surfaces and typography, grayscale mascot materials, and the preserved light/neon terminal semantics.</p></div>\n"
        "    <div class=\"palette-actions\"><a class=\"palette-back\" href=\"index.html\">← Conversations</a>"
        f"{THEME_BTN}</div>\n  </header>\n"
        "  <div class=\"palette-hint\">Click a <b>swatch</b> to copy its CSS variable or a <b>light/dark value</b> to copy the exact color. Toggle the theme to watch every live swatch update.</div>\n"
        "  <main id=\"palette-main\"></main>\n"
        "  <div class=\"palette-footer\">Palette source of truth: <code>assets_data.py</code>. Terminal colors intentionally match the Claude Sessions reference in both themes.</div>\n"
        "</div>\n<div class=\"palette-toast\" id=\"palette-toast\" role=\"status\" aria-live=\"polite\"></div>\n"
        "<script src=\"assets/palette.js\"></script>\n</body></html>\n"
    )

# ---------------------------------------------------------------------------
def index_url(output_dir=OUT):
    return Path(output_dir, "index.html").expanduser().resolve().as_uri()


def open_index(output_dir=OUT, opener=None):
    """Open the generated index and return its file URL."""
    url = index_url(output_dir)
    opened = (opener or webbrowser.open)(url)
    if not opened:
        print(f"Could not open a browser automatically. Open this URL instead:\n{url}")
    return url


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Build a private local browser for this Mac's Cursor conversations."
    )
    parser.add_argument(
        "--open", dest="open_after_build", action="store_true",
        help="open the generated index in the default browser",
    )
    parser.add_argument(
        "--output", default=OUT, metavar="DIR",
        help="generated output directory (default: this repository)",
    )
    return parser.parse_args(argv)


def main(open_after_build=False, output_dir=OUT):
    output_dir = os.path.abspath(os.path.expanduser(os.fspath(output_dir)))
    if not os.path.exists(GLOBAL_DB):
        raise SystemExit(
            f"Cursor storage was not found at:\n  {GLOBAL_DB}\n\n"
            "Open Cursor on this Mac and start at least one conversation, then rerun:\n"
            "  python3 build_cursor.py --open"
        )
    print("Reading Cursor storage…")
    fmap = folder_map()
    db, tmp = snapshot_global()

    # bubble lookup
    def get_bubble(cid, bid):
        row = db.execute("SELECT value FROM cursorDiskKV WHERE key=?", (f"bubbleId:{cid}:{bid}",)).fetchone()
        if not row or not row[0]:
            return None
        try:
            return json.loads(row[0])
        except Exception:
            return None

    os.makedirs(os.path.join(output_dir, "assets"), exist_ok=True)
    os.makedirs(os.path.join(output_dir, "assets", "mascots"), exist_ok=True)
    os.makedirs(os.path.join(output_dir, "s"), exist_ok=True)
    for mascot_name in MASCOT_ASSETS:
        mascot_src = os.path.join(SOURCE_DIR, "source_assets", "mascots", mascot_name)
        mascot_dst = os.path.join(output_dir, "assets", "mascots", mascot_name)
        if not os.path.exists(mascot_src):
            raise SystemExit(f"Mascot asset not found at {mascot_src}")
        if os.path.abspath(mascot_src) != os.path.abspath(mascot_dst):
            shutil.copy2(mascot_src, mascot_dst)

    manifest, repos = [], {}
    grand_total = 0.0
    all_first = all_last = None
    kept = 0

    rows = db.execute("SELECT key,value FROM cursorDiskKV WHERE key LIKE 'composerData:%' AND value IS NOT NULL").fetchall()
    for key, val in rows:
        try:
            comp = json.loads(val)
        except Exception:
            continue
        cid = comp.get("composerId") or key.split(":", 1)[1]
        folder = fmap.get(cid, "")
        s = parse_composer(cid, comp, folder, get_bubble)
        if s["n_user"] == 0 and s["n_asst"] == 0:
            continue
        kept += 1
        with open(os.path.join(output_dir, "s", cid + ".html"), "w") as fh:
            fh.write(build_txn(s))

        rkey = folder or "(no project)"
        r = repos.setdefault(rkey, {"n": s["repo_name"], "p": folder, "gh": ""})
        grand_total += s["cost"]
        if s["created"] and (all_first is None or s["created"] < all_first): all_first = s["created"]
        if s["updated"] and (all_last is None or s["updated"] > all_last): all_last = s["updated"]

        manifest.append({
            "id": cid, "t": s["title"], "r": rkey, "rn": s["repo_name"],
            "fp": snip(s["first_prompt"]), "d": s["updated"] or 0, "f": s["created"] or 0,
            "u": s["n_user"], "a": s["n_asst"], "tl": s["n_tool"], "im": 0,
            "m": s["model"], "pr": 0, "wt": "", "br": "", "to": s["tok_out"], "sz": 0,
            "co": round(s["cost"], 4),
        })

    db.close()
    try: os.unlink(tmp)
    except Exception: pass

    manifest.sort(key=lambda x: x["d"], reverse=True)
    span = f"{fmt_dt(all_first)} – {fmt_dt(all_last)}" if all_first and all_last else ""
    sj = json.dumps(manifest, separators=(",", ":"), ensure_ascii=False)
    rj = json.dumps(repos, separators=(",", ":"), ensure_ascii=False)
    with open(os.path.join(output_dir, "index.html"), "w") as fh:
        fh.write(build_index(sj, rj, kept, len(repos), span, grand_total))
    with open(os.path.join(output_dir, "palette.html"), "w") as fh:
        fh.write(build_palette())

    for name, data in [("base.css", BASE_CSS), ("index.css", INDEX_CSS), ("index.js", INDEX_JS),
                       ("transcript.css", TXN_CSS), ("transcript.js", TXN_JS),
                       ("palette.css", PALETTE_CSS), ("palette.js", PALETTE_JS)]:
        with open(os.path.join(output_dir, "assets", name), "w") as fh:
            fh.write(data)

    print(f"Done. {kept} conversations in {len(repos)} projects.")
    print(f"Est. total (rough): {fmt_cost(grand_total)}")
    url = index_url(output_dir)
    print(f"Open: {url}")
    if open_after_build:
        open_index(output_dir)
    return os.path.join(output_dir, "index.html")

if __name__ == "__main__":
    args = parse_args()
    main(open_after_build=args.open_after_build, output_dir=args.output)
