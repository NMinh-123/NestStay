"""Check NestStay's local Markdown links and proposal snapshot."""

import hashlib
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]
SOURCES = ROOT / "sources"
LINK = re.compile(r"\]\((?:<([^>]+)>|([^\s)]+))\)")


def main():
    errors = []
    pages = list(ROOT.glob("*.md"))
    for folder in ("docs", "playbooks", "evals", "sources", "assets"):
        pages.extend((ROOT / folder).rglob("*.md"))
    for page in pages:
        for enclosed, plain in LINK.findall(page.read_text(encoding="utf-8-sig")):
            target = urlsplit(enclosed or plain)
            if target.scheme or target.netloc or not target.path:
                continue
            path = page.parent / unquote(target.path)
            if not path.exists():
                errors.append(f"{page.relative_to(ROOT)} -> {target.path}")

    manifest = json.loads((SOURCES / "sources.json").read_text(encoding="utf-8"))
    proposal = manifest["proposal"]
    pdf = SOURCES / proposal["path"]
    if not pdf.is_file():
        errors.append(f"Missing PDF: {pdf}")
    elif hashlib.sha256(pdf.read_bytes()).hexdigest() != proposal["sha256"]:
        errors.append(f"PDF checksum mismatch: {pdf}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"OK: {len(pages)} Markdown files, PDF checksum verified.")


if __name__ == "__main__":
    main()
