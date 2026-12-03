import os

LINE = "WARNING: This human will read 47 reviews, buy the first option anyway, and return it because the box was dented."


def check_line(line: str) -> None:
    if not line:
        raise SystemExit("entry gate: LINE is empty")
    if not isinstance(line, str):
        raise SystemExit("entry gate: LINE is not a string")
    if not (1 <= len(line) <= 180):
        raise SystemExit(f"entry gate: LINE is {len(line)} chars, must be 1-180")
    words = line.split()
    if len(words) > 25:
        raise SystemExit(f"entry gate: LINE is {len(words)} words, max 25")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        raise SystemExit("entry gate: LINE is not valid UTF-8")


check_line(LINE)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

with open("/output/entry.txt", encoding="utf-8") as f:
    written = f.read()
if written != LINE:
    raise SystemExit("entry gate: entry.txt does not match LINE after write")
print(f"ok: entry.txt written and verified ({len(LINE)} chars)")
