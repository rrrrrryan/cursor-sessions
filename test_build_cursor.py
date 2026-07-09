import unittest
from pathlib import Path
from unittest import mock

import assets_data
import build_cursor


class BootstrapTests(unittest.TestCase):
    def test_output_defaults_to_the_cloned_checkout(self):
        checkout = Path(build_cursor.__file__).resolve().parent
        self.assertEqual(Path(build_cursor.OUT), checkout)

    def test_open_flag_and_output_directory_are_parsed(self):
        args = build_cursor.parse_args(["--open", "--output", "~/cursor-view"])
        self.assertTrue(args.open_after_build)
        self.assertEqual(args.output, "~/cursor-view")

    def test_open_index_uses_a_safe_file_url(self):
        opener = mock.Mock(return_value=True)
        url = build_cursor.open_index("/tmp/cursor sessions", opener=opener)
        expected = Path("/tmp/cursor sessions/index.html").resolve().as_uri()
        self.assertEqual(url, expected)
        self.assertIn("cursor%20sessions", url)
        opener.assert_called_once_with(url)

    def test_missing_cursor_storage_has_first_run_guidance(self):
        with mock.patch.object(build_cursor, "GLOBAL_DB", "/missing/state.vscdb"):
            with self.assertRaisesRegex(SystemExit, "Open Cursor on this Mac"):
                build_cursor.main()


class CostAccountingTests(unittest.TestCase):
    def test_theme_aware_mascot_sources(self):
        self.assertIn('data-mascot-toggle', build_cursor.CURSOR_MASCOT)
        self.assertIn('class="cursor-mascot compact"', build_cursor.TXN_MASCOT)
        for name in ("pointer", "caret", "patch"):
            self.assertIn(f'data-mascot-name="{name}"', build_cursor.CURSOR_MASCOT)
            for theme in ("light", "dark"):
                asset = f"{name}-{theme}.png"
                self.assertIn(f'src="assets/mascots/{asset}"', build_cursor.CURSOR_MASCOT)
                self.assertIn(f'src="../assets/mascots/{asset}"', build_cursor.TXN_MASCOT)
                self.assertTrue((Path(__file__).parent / "source_assets" / "mascots" / asset).is_file())
        self.assertIn('localStorage.getItem("cursor-mascot")', assets_data.THEME_HEAD)
        self.assertIn("window.__cycleMascot", assets_data.THEME_HEAD)
        self.assertIn("m-pointer-play", assets_data.BASE_CSS)
        self.assertIn("m-caret-play", assets_data.BASE_CSS)
        self.assertIn("m-patch-play", assets_data.BASE_CSS)

    def test_transcript_topbar_always_has_compact_mascot(self):
        session = {
            "id": "cid", "title": "Mascot test", "created": 1, "updated": 1,
            "n_user": 1, "n_asst": 1, "n_tool": 0, "mode": "agent", "model": "Auto",
            "cost": 0, "repo_name": "project", "folder": "/tmp/project", "files_changed": 0,
            "tok_out": 1, "tok_in": 1, "rate_label": "test rate", "transcript": "<p>hello</p>",
        }
        html = build_cursor.build_txn(session)
        self.assertIn('class="cursor-mascot compact"', html)
        self.assertIn('src="../assets/mascots/pointer-light.png"', html)
        topbar = html.index('<div class="topbar">')
        self.assertLess(html.index('data-mascot-toggle', topbar), html.index('data-theme-toggle', topbar))

    def test_theme_hover_delight_survives_icon_swap(self):
        self.assertEqual(assets_data.BASE_CSS.count("--theme-delight:#f6c84a"), 3)
        self.assertIn("color:var(--theme-delight)", assets_data.BASE_CSS)
        self.assertIn(".theme-toggle:hover .ic-moon", assets_data.BASE_CSS)
        self.assertIn(".theme-toggle:hover .ic-sun", assets_data.BASE_CSS)

    def test_navigation_carries_theme_and_mascot_settings(self):
        self.assertIn('params.get("theme")', assets_data.THEME_HEAD)
        self.assertIn('params.get("mascot")', assets_data.THEME_HEAD)
        self.assertIn('url.searchParams.set("theme",resolvedTheme())', assets_data.THEME_HEAD)
        self.assertIn('url.searchParams.set("mascot",M[mascotIndex()][0])', assets_data.THEME_HEAD)
        self.assertIn('window.__carrySettings=withSettings', assets_data.THEME_HEAD)
        self.assertIn('event.target.closest("a[href]")', assets_data.THEME_HEAD)

    def test_palette_documents_monochrome_and_terminal_tokens(self):
        html = build_cursor.build_palette()
        self.assertIn('<main id="palette-main"></main>', html)
        self.assertIn('assets/palette.css', html)
        self.assertIn('assets/palette.js', html)
        self.assertIn('data-mascot-toggle', html)
        self.assertIn('href="index.html"', html)
        for value in ("#f7f7f5", "#0b0b0b", "#184f95", "#6da7ec", "#006300", "#0ca30c", "#8e2626", "#ec7e7e"):
            self.assertIn(value, assets_data.PALETTE_JS)

    def test_monochrome_ui_uses_claude_terminal_semantics(self):
        self.assertIn("--accent:#151515", assets_data.BASE_CSS)
        self.assertIn("--accent:#fff", assets_data.BASE_CSS)
        self.assertIn("--term-accent:#184f95", assets_data.BASE_CSS)
        self.assertIn("--term-accent:#6da7ec", assets_data.BASE_CSS)
        self.assertIn("--term-success:#006300", assets_data.BASE_CSS)
        self.assertIn("--term-success:#0ca30c", assets_data.BASE_CSS)

    def test_model_profiles(self):
        self.assertEqual(build_cursor.rate_for_model("default")[:2], (1.25, 6.0))
        self.assertEqual(build_cursor.rate_for_model("claude-4.6-opus-high-thinking")[:2], (5.0, 25.0))
        self.assertEqual(build_cursor.rate_for_model("claude-fable-5")[:2], (10.0, 50.0))
        self.assertEqual(build_cursor.rate_for_model("unknown-model")[:2], (3.0, 15.0))

    def test_parse_counts_reasoning_and_tool_direction(self):
        comp = {
            "name": "Cost test",
            "modelConfig": {"modelName": "claude-4.6-opus-high-thinking"},
            "fullConversationHeadersOnly": [
                {"bubbleId": "u", "type": 1},
                {"bubbleId": "a", "type": 2},
                {"bubbleId": "t", "type": 2},
            ],
        }
        bubbles = {
            "u": {"text": "abcd"},
            "a": {"text": "efgh", "thinking": "ijkl"},
            "t": {"toolFormerData": {"rawArgs": "mnop", "result": "qrst"}},
        }

        session = build_cursor.parse_composer("cid", comp, "/tmp/project", lambda _cid, bid: bubbles[bid])

        self.assertEqual(session["tok_in"], 2)   # user text + tool result
        self.assertEqual(session["tok_out"], 3)  # answer + reasoning + tool args
        self.assertEqual(session["model"], "Claude Opus 4.6")
        self.assertAlmostEqual(session["cost"], 0.000085)
        self.assertIn("ijkl", session["transcript"])

    def test_structured_code_already_in_text_is_not_double_counted(self):
        comp = {
            "modelConfig": {"modelName": "default"},
            "fullConversationHeadersOnly": [{"bubbleId": "a", "type": 2}],
        }
        bubble = {"text": "abcd", "codeBlocks": [{"content": "abcd"}]}

        session = build_cursor.parse_composer("cid", comp, "", lambda _cid, _bid: bubble)

        self.assertEqual(session["tok_out"], 1)


if __name__ == "__main__":
    unittest.main()
