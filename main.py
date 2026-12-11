# SPDX-License-Identifier: MIT
from pathlib import Path

LINE = "My robot vacuum cleans only the middle of the kitchen, so I cook standing in the clean patch it left in the middle."
# ponytail: single hardcoded line shipped; add configurability only if gate changes.
# v1 draft (earlier write in this session): "I mop the kitchen the robot
# vacuum skipped, so I cook standing in the clean patch it left in the
# middle." — culled: the subject starts on me, not the robot taking
# over, and "skipped" explains the mechanism. v2 puts the robot first
# (takeover), names the exact patch it cleans, and ends on the concrete
# patch the owner now has to stand in. One real revision, before commit.


def main() -> None:
    assert 1 <= len(LINE) <= 240 and LINE.strip() and "\n" not in LINE and "\r" not in LINE
    assert LINE.startswith("My robot vacuum")
    assert LINE.endswith("in the middle.")
    assert "clean patch" in LINE and "robot vacuum" in LINE
    assert "weekends off" not in LINE and "under the sink" not in LINE
    assert "pays rent" not in LINE and "has opinions" not in LINE and "moved in" not in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
