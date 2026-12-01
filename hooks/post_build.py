"""Copy favicon.ico to the site root and write a multilingual 404 page.

GitHub Pages only serves the root 404.html, and mkdocs-static-i18n overwrites
that file with the last language built (Spanish). This hook runs after the
build so both artifacts stay language-aware and stable.
"""

from __future__ import annotations

import shutil
from pathlib import Path


def on_post_build(config) -> None:
    site_dir = Path(config["site_dir"])
    site_dir.mkdir(parents=True, exist_ok=True)

    favicon_src = site_dir / "assets" / "images" / "favicon.ico"
    if favicon_src.is_file():
        shutil.copyfile(favicon_src, site_dir / "favicon.ico")

    standalone = Path(config["docs_dir"]).parent / "overrides" / "404-standalone.html"
    if standalone.is_file():
        shutil.copyfile(standalone, site_dir / "404.html")
