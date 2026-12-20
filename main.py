"""Write mom's first-ever text message to entry.txt.

Voice choice: accidental all-caps plus the classic mom paradox — the
text exists only to demand a phone call announcing the text. The caps
button discovery gives it a specific image instead of a generic
"moms are bad at phones" line, and the last clause is the twist.
"""

import os

LINE = (
    "HI SWEETIE IT'S MOM. I FOUND THE CAPS BUTTON. WHY IS THE PHONE "
    "YELLING. CALL ME SO I CAN TELL YOU I TEXTED YOU"
)


def main():
    # Guard the gate: one line, 1-120 characters, not only white space.
    assert 0 < len(LINE) <= 120 and "\n" not in LINE and LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
