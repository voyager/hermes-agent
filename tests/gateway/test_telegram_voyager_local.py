"""Tests for the local (voyager) Telegram patch: clarify buttons captioned with their
option text. (The cu: container-update button moved to ~/.hermes/plugins/container-updates.)"""

import sys
from pathlib import Path

_repo = str(Path(__file__).resolve().parents[2])
if _repo not in sys.path:
    sys.path.insert(0, _repo)

from plugins.platforms.telegram.adapter import _clarify_button_label


class TestClarifyButtonLabel:
    def test_short_label_kept(self):
        assert _clarify_button_label("Update all", 0) == "Update all"

    def test_long_label_truncated_to_30(self):
        label = _clarify_button_label("x" * 50, 3)
        assert len(label) == 30 and label.endswith("…")

    def test_blank_label_falls_back_to_number(self):
        assert _clarify_button_label("   ", 2) == "3"
