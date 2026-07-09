# Cursor Conversations

A static, no-server browser for your local Cursor chats — grouped by project, with
transcripts and a **rough visible-text cost equivalent**. Companion to the Claude Code session browser,
same design language.

Every page header has a three-character Cursor mascot family — Pointer, Caret, and Patch —
with matched light/dark artwork. Click the character to cycle the family; the selection
and theme preference are saved locally. The interface is monochrome, while transcript
code uses the Claude reference terminal colors for semantic states.

Theme and mascot settings also travel with internal links, so they stay consistent when
the site is opened directly with `file://` and local storage is scoped per file. The build
also creates **`palette.html`**, an interactive reference for every light/dark UI, mascot,
terminal, and diff token.

## First run

The generated site contains private local conversation data, so `index.html`, `s/`, and
`assets/` are intentionally absent from Git and created separately on each machine.
After cloning, run:

```bash
cd cursor-sessions
python3 build_cursor.py --open
```

That command reads this Mac's Cursor storage, generates the private site inside the
current checkout, and opens `index.html` in the default browser. The builder uses only
the Python 3 standard library and works no matter where the repository was cloned.

Cursor must have been opened on the Mac and have local conversation data. If its storage
does not exist yet, the builder explains what to do and exits without generating a site.

## Refresh it

Re-run `python3 build_cursor.py --open` after new chats accumulate. Leave off `--open`
when you only want to rebuild. No server is required; the generated pages work directly
over `file://`.

Reads Cursor's local SQLite only (no network):
- `~/Library/Application Support/Cursor/User/globalStorage/state.vscdb` — conversations
  (`cursorDiskKV` keys `composerData:<id>` and `bubbleId:<composerId>:<bubbleId>`).
- `…/workspaceStorage/<hash>/{workspace.json, state.vscdb}` — maps each conversation to
  its project folder.

## ⚠️ Cost is an estimate, NOT a bill

Cursor's local bubble records currently report zero for both values in `tokenCount`.
Newer composer records can contain context snapshots, but they are not a complete ledger
of billed requests. The page therefore **estimates** unique *visible* transcript text
(~chars÷4) and applies the detected model's rate when possible.

It cannot reconstruct repeated conversation history, cache reads or writes, hidden
file/codebase context, plan credits, or every model Cursor may have selected. The real
charge can be higher or lower. Treat it as a comparison aid — **not billed spend, and not
something to invoice a client from.** Cursor's usage dashboard is the billing source of
truth.

The estimator does count model-generated tool arguments as output and tool results as
input. It also counts stored reasoning text when Cursor exposes it. Structured code blocks
that duplicate assistant text are counted only once.

## Tuning

Model-rate profiles live near the top of `build_cursor.py`. Unknown models use the explicit
fallback:
```python
FALLBACK_PRICE_IN, FALLBACK_PRICE_OUT = 3.0, 15.0
FALLBACK_RATE_LABEL = "fallback Sonnet-class ($3 in / $15 out per 1M)"
```
