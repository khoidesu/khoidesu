#!/usr/bin/env python3
"""
One-command personalizer for your GitHub Profile README & custom SVG banners.

Example:
  python3 scripts/customize.py \
    --name "Minh Nguyen" \
    --username "minh-ng" \
    --university "HUST" \
    --email "minh@example.com" \
    --domain "minhng.dev"
"""

from __future__ import annotations

import argparse
import html
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote


def replace_in_file(path: Path, replacements: list[tuple[str, str]]) -> None:
    text = path.read_text(encoding="utf-8")
    for old, new in replacements:
        text = text.replace(old, new)
    path.write_text(text, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Personalize README.md and Hero SVGs in one step.")
    parser.add_argument("--name", required=True, help="Display name (e.g. 'Minh Nguyen')")
    parser.add_argument("--username", required=True, help="GitHub username (e.g. 'minh-ng')")
    parser.add_argument("--university", default=None, help="University name (e.g. 'UIT - VNUHCM')")
    parser.add_argument("--email", default=None, help="Contact email")
    parser.add_argument("--domain", default=None, help="Personal website/blog domain without https:// (e.g. 'minh.dev')")
    parser.add_argument("--skip-telemetry", action="store_true", help="Skip fetching live GitHub stats right now")
    args = parser.parse_args()

    root = Path(__file__).resolve().parent.parent

    svg_replacements = [
        ("Your Name", html.escape(args.name)),
        ("@your-username", f"@{html.escape(args.username)}"),
    ]
    for svg_rel in ("assets/hero-dark.svg", "assets/hero-light.svg"):
        svg_path = root / svg_rel
        if svg_path.exists():
            replace_in_file(svg_path, svg_replacements)
            print(f"[ok] Updated {svg_rel}")

    md_replacements = [
        ("Your Name", args.name),
        ("your-username", args.username),
    ]
    if args.university:
        md_replacements.append(("Your University", args.university))
    if args.email:
        md_replacements.append(("you@example.com", args.email))
        md_replacements.append(("you%40example.com", quote(args.email, safe="")))
    if args.domain:
        clean_domain = args.domain.replace("https://", "").replace("http://", "").strip("/")
        shield_domain = clean_domain.replace("-", "--")
        md_replacements.append(("your--domain.dev", shield_domain))
        md_replacements.append(("your-domain.dev", clean_domain))

    readme_path = root / "README.md"
    if readme_path.exists():
        replace_in_file(readme_path, md_replacements)
        print("[ok] Updated README.md")

    if not args.skip_telemetry:
        telemetry_script = root / "scripts" / "generate_telemetry.py"
        subprocess.run([sys.executable, str(telemetry_script), "--user", args.username], cwd=root, check=False)


if __name__ == "__main__":
    main()
