# u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0
# One line: your cat's name and why it's called that.
# Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1-280 chars, not only whitespace.
import os

LINE = "His name is Kernel, because he panics at every boot, sleeps through every update, and crashes the moment you need him most."

assert LINE.strip(), "entry must not be blank"
assert 1 <= len(LINE) <= 280, f"entry must be 1-280 chars, got {len(LINE)}"

output_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
