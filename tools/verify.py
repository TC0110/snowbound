"""Check the published release routes and screenshot navigation without network I/O."""

from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
DOWNLOAD = "https://tcc0110.itch.io/snowbound#download"
JAM_ENTRY = "https://itch.io/jam/2026-epic-ai-megajam/rate/5375731"
# The release page uses inline Markdown links, including linked images.
TARGET = re.compile(r"\]\(([^()\s]+)\)")
IMAGE = re.compile(r"!\[[^\]\n]+\]\(([^()\s]+)\)")


def main():
    page = (ROOT / "README.md").read_text(encoding="utf-8")
    page = re.sub(r"<!--.*?-->", "", page, flags=re.DOTALL)
    page = re.sub(r"^```[^\n]*\n.*?^```[^\n]*$", "", page, flags=re.MULTILINE | re.DOTALL)
    page = re.sub(r"`[^`\n]*`", "", page)
    targets = TARGET.findall(page)
    links = re.findall(r"\[[^\]\n]+\]\(([^()\s]+)\)", IMAGE.sub("image", page))
    errors = []
    for label, route in (("Windows download", DOWNLOAD), ("MegaJam entry", JAM_ENTRY)):
        if route not in links:
            errors.append(f"Missing {label} link to {route}")

    headings = re.findall(r"^#{1,6} (.+)$", page, re.MULTILINE)
    anchors = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
    for target in targets:
        url = urlsplit(target)
        if url.scheme or url.netloc:
            if url.scheme != "https" or not url.hostname:
                errors.append(f"Expected an HTTPS destination: {target}")
        elif url.path:
            path = (ROOT / unquote(url.path)).resolve()
            if not path.is_relative_to(ROOT) or not path.is_file():
                errors.append(f"Missing repository file: {target}")
        elif url.fragment not in anchors:
            errors.append(f"Missing README heading: {target}")

    gallery = re.search(r"^## Screenshots\s*\n(.*?)(?=^#{1,2} |\Z)", page, re.MULTILINE | re.DOTALL)
    if "#screenshots" not in links or not gallery or not IMAGE.search(gallery[1]):
        errors.append("The Screenshots link must lead to a section with a labelled image.")

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Release links and screenshot navigation passed ({len(targets)} inline destinations).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
