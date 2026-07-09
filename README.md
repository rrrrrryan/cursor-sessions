# Cursor Conversations

A static, no-server browser for your local Cursor chats — grouped by project, with
transcripts and a **rough** cost estimate. Companion to the Claude Code session browser,
same design language.

## Use it

Open **`index.html`** (double-click, or `open index.html`). No server needed.
Rebuild after new chats: `python3 build_cursor.py`

Reads Cursor's local SQLite only (no network):
- `~/Library/Application Support/Cursor/User/globalStorage/state.vscdb` — conversations
  (`cursorDiskKV` keys `composerData:<id>` and `bubbleId:<composerId>:<bubbleId>`).
- `…/workspaceStorage/<hash>/{workspace.json, state.vscdb}` — maps each conversation to
  its project folder.

## ⚠️ Cost is an estimate, NOT a bill

Cursor does **not** store token usage locally — every message's `tokenCount` is `0`, and
billing is tracked server-side (and never broken down per project). So the cost here is
**estimated** by tokenizing the *visible* transcript text (~chars÷4) and pricing it at the
rate in `build_cursor.py` (`PRICE_IN` / `PRICE_OUT`, default Sonnet-class $3/$15 per 1M).

It **excludes the hidden file/codebase context Cursor sends to the model**, so real usage
is meaningfully higher. Treat it as a ballpark for your own reference — **do not invoice a
client off it.**

For accurate, auditable per-project spend, point Cursor at your own Anthropic API key and
use a **separate key per client project** — then each key's usage in the Anthropic Console
*is* that project's exact cost.

## Tuning

Edit the two lines at the top of `build_cursor.py`:
```python
PRICE_IN, PRICE_OUT = 3.0, 15.0        # $/1M tokens — set to the model you actually run
RATE_LABEL = "Sonnet-class ($3 in / $15 out per 1M)"
```
