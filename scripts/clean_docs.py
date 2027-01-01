import re
from pathlib import Path

RAW_DIR = Path("data/raw")
CLEAN_DIR = Path("data/clean")

FENCE = re.compile(r"^\s*(```|~~~)")
ADMONITION = re.compile(r'^(\s*)(?:!!!|\?\?\?\+?)\s+\w+(?:\s+"([^"]*)")?')
HTML_TAG = re.compile(r"</?(?:br|h[1-6]|div|span|sup|sub|p|a|img)\b[^>]*>")
REF_LINK = re.compile(r"(?<![\w\]])\[([^\[\]]+)\]\[[^\[\]]*\]")

def clean_text(text: str) -> str:
    cleaned = []
    in_code = False
    for line in text.splitlines():
        if FENCE.match(line) :
            in_code = not in_code
        elif not in_code :
            line = ADMONITION.sub(r"\1\2", line)
            line = HTML_TAG.sub("", line)
            line = REF_LINK.sub(r"\1", line)
        cleaned.append(line)
    return "\n".join(cleaned)

def clean_all() -> int:
    count = 0
    for file in RAW_DIR.rglob("*.md") :
        output = CLEAN_DIR / file.relative_to(RAW_DIR)
        output.parent.mkdir(parents=True, exist_ok=True)
        text = file.read_text(encoding="utf-8")
        output.write_text(clean_text(text), encoding="utf-8")
        count += 1
    return count

def main() -> None :
    count = clean_all()
    print(f"clean {count} files")

if __name__ == "__main__" :
    main()