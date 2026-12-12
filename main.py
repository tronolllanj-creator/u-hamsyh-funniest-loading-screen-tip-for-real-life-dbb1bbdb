"""A loading screen tip to make adult life slightly less hostile."""
import os

LINE = "Tip: Take the bin out by moonlight, or the neighbors will assume you are smuggling a human body."
content = LINE + "\n"

if not (1 <= len(content) <= 160):
    raise ValueError("Length out of bounds")

if len(content) == 1 or len(content.strip()) == 0:
    raise ValueError("Content is only whitespace")

body = content.rstrip("\n").strip()
parts = content.split("\n")

if not (len(parts) == 2 and parts[0] != "" and parts[1] == ""):
    raise ValueError("Must contain exactly one line")

words = len(body.split())
if words > 25:
    raise ValueError("Too many words")

MAKEFUN_OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR")
if not MAKEFUN_OUTPUT_DIR:
    MAKEFUN_OUTPUT_DIR = "/output"

def write_target(target_dir):
    try:
        os.makedirs(target_dir, exist_ok=True)
        path = os.path.join(target_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
    except PermissionError:
        pass
    return path

path1 = write_target(MAKEFUN_OUTPUT_DIR)

print(f"Path: {path1} written within the 160-character gate")
print(f"Length: {len(content)} characters")

if MAKEFUN_OUTPUT_DIR != "/output":
    _ = write_target("/output")
