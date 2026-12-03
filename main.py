"""The Router's Alibi — one funny line, spoken by a WiFi router.

Writes the router's excuse for dropping the connection at the worst
possible moment to /output/entry.txt (max 140 characters, one line).
"""

import os

LINE = "I didn't drop the call — your boss said 'quick sync' and I took one for the team. I bill in bars, not favors."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
