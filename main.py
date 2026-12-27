"""Monday Ate My Alarm: Your Funniest One-Line Excuse.

Angles drafted:
1. Monday ate my alarm, my snooze button and my dignity; I woke up at 9:40 to a calendar invite titled 'quick sync?' and chose violence: decaf.
2. My alarm rang, Monday swallowed it whole, and I surfaced at noon still wearing yesterday's confidence and one sock.
3. Monday didn't eat my alarm — it licked the plate, hid my keys, and left me negotiating with a bus driver like a hostage.

Winner: Angle 3. Licking the plate extends the eating metaphor, and the bus-driver hostage negotiation is the morning everyone has had.
"""

import os
from pathlib import Path

ENTRY = "Monday didn't eat my alarm — it licked the plate, hid my keys, and left me negotiating with a bus driver like a hostage."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must be 1 to 160 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "licked the plate" in ENTRY and "bus driver" in ENTRY, "line must keep the plate and the hostage negotiation"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()

# Final note: Monday did not just eat the alarm, it licked the plate
# and left a hostage negotiation with the bus driver.
