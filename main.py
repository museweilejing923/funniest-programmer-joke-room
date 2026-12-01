"""Programmer one-liner: two hard problems, listed three ways."""
import os, sys
ENTRY = "Programming has only two hard problems: cache invalidation, naming things, and off-by-one errors."
MAX_LEN = 140
REQUIRED_TRIO = ("cache invalidation", "naming things", "errors")
OUT_PATH = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")

def has_text(line):
    return bool(line.strip())

def fits_limit(line):
    return len(line) <= MAX_LEN

def clean_chars(line):
    return "\n" not in line and all(ord(c) >= 32 for c in line)

def ends_stop(line):
    return line.endswith(".")

def count_gag_intact(line):
    return "two hard problems" in line and "off-by-one" in line

def trio_named(line):
    return all(w in line for w in REQUIRED_TRIO)

def even_spacing(line):
    return "  " not in line and line == line.strip()

RULES = [("empty", has_text), ("too_long", fits_limit), ("bad_chars", clean_chars), ("no_stop", ends_stop), ("gag_broken", count_gag_intact), ("trio_missing", trio_named), ("ragged_space", even_spacing)]

def check_entry(line):
    for name, guard in RULES:
        if not guard(line):
            print(f"rejected: {name}", file=sys.stderr); raise SystemExit(1)

def write_output():
    os.makedirs(os.path.dirname(OUT_PATH) or ".", exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as fh: fh.write(ENTRY + "\n")

def verify_output():
    with open(OUT_PATH, "rb") as fh: data = fh.read()
    if data != (ENTRY + "\n").encode("utf-8"): print("rejected: output_mismatch", file=sys.stderr); raise SystemExit(1)

def main(): check_entry(ENTRY); write_output(); verify_output()
if __name__ == "__main__": main()
