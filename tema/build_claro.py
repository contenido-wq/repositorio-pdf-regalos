#!/usr/bin/env python3
"""Genera un PDF regalo con el tema claro, usando el script de la skill jhei-pdf-regalo.

Uso: python3 tema/build_claro.py <spec.json> <salida.pdf> [--preview]
La skill se busca en $JHEI_PDF_SKILL o en ~/.claude/plugins/**/jhei-pdf-regalo.
"""
import importlib.util, os, shutil, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def find_skill():
    env = os.environ.get("JHEI_PDF_SKILL")
    if env:
        return Path(env)
    for p in (Path.home() / ".claude" / "plugins").rglob("skills/jhei-pdf-regalo/scripts/build_pdf.py"):
        return p.parent.parent
    raise SystemExit("No encontré la skill jhei-pdf-regalo. Define JHEI_PDF_SKILL.")


def main():
    skill = find_skill()
    spec = importlib.util.spec_from_file_location("build_pdf", skill / "scripts" / "build_pdf.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    with tempfile.TemporaryDirectory() as tmp:
        assets = Path(tmp) / "assets"
        shutil.copytree(skill / "assets", assets)
        css = assets / "jhei.css"
        css.write_text(css.read_text(encoding="utf-8") + "\n" + (HERE / "tema-claro.css").read_text(encoding="utf-8")
                       + "\n" + (HERE / "compat-pdf.css").read_text(encoding="utf-8"), encoding="utf-8")
        mod.ASSETS = assets
        mod.main()


if __name__ == "__main__":
    main()
