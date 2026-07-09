import unittest
from pathlib import Path

import assets_data
import build_cursor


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
