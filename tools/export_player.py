"""Extract the player from index.html without executing JavaScript or loading the catalog."""

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MARKER = "<!--hoa-pho-player-->"


def player_files():
    html = (ROOT / "index.html").read_text(encoding="utf-8")

    def script(name):
        matches = re.findall(rf'<script\b[^>]*\bid="{name}"[^>]*>(.*?)</script>', html, re.DOTALL)
        if len(matches) != 1:
            raise ValueError(f"Expected one script#{name} in index.html")
        return matches[0].strip() + "\n"

    source = script("hoa-pho-player")
    shell = script("hoa-pho-shell")
    if shell.count(MARKER) != 1:
        raise ValueError("Missing or duplicate player insertion point")
    notice = (ROOT / "LICENSE").read_text(encoding="utf-8").strip()
    if not notice or notice not in source:
        raise ValueError("Player notice and LICENSE differ")
    return {
        "hoa-pho-player.js": source,
        "hoa-pho-player.html": shell.replace(MARKER, f"<script>\n{source}</script>"),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="where to write the two code-only files")
    args = parser.parse_args()
    files = player_files()
    args.directory.mkdir(parents=True, exist_ok=True)
    for name in files:
        if (args.directory / name).exists():
            parser.error(f"{name} already exists. Use a fresh directory.")
    for name, content in files.items():
        path = args.directory / name
        with path.open("x", encoding="utf-8", newline="\n") as stream:
            stream.write(content)
    print("Exported " + " and ".join(files))


if __name__ == "__main__":
    main()
