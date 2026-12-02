#!/usr/bin/env python3
"""Monta o site em _site/ e gera _site/capitulos/index.json.

- Arquivos .md / .markdown / .txt dentro de capitulos/ (e subpastas) entram como estão.
- Arquivos .zip (como o export do Notion) são descompactados, inclusive .zip dentro de .zip.
- README / LEIA-ME são ignorados.
O app lê o index.json, baixa só o que é novo ou mudou e ordena pelo número do título.
"""
import hashlib
import io
import json
import re
import shutil
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_site"
SRC = ROOT / "capitulos"
TEXT = re.compile(r"\.(md|markdown|txt)$", re.I)
SKIP = re.compile(r"^(readme|leia-?me)\.[a-z]+$", re.I)
SITE_FILES = ["index.html", "manifest.webmanifest", "icon-192.png", "icon-512.png", "apple-touch-icon.png"]


def clean_parts(name):
    """Divide o caminho e remove partes vazias, '.' e '..' (segurança)."""
    return [p for p in re.split(r"[\\/]+", name) if p not in ("", ".", "..")]


def zip_name(info):
    """Zips sem a flag UTF-8 têm o nome lido como cp437; tenta recuperar o UTF-8 original."""
    if info.flag_bits & 0x800:
        return info.filename
    try:
        return info.filename.encode("cp437").decode("utf-8")
    except (UnicodeEncodeError, UnicodeDecodeError):
        return info.filename


def from_zip(data, prefix, found):
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        for info in z.infolist():
            if info.is_dir():
                continue
            parts = clean_parts(zip_name(info))
            if not parts or "__MACOSX" in parts or parts[-1].startswith("."):
                continue
            name = parts[-1]
            if name.lower().endswith(".zip"):
                from_zip(z.read(info), prefix + parts[:-1] + [Path(name).stem], found)
            elif TEXT.search(name) and not SKIP.match(name):
                found.append((prefix + parts, z.read(info)))


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    for f in SITE_FILES:
        if (ROOT / f).exists():
            shutil.copy2(ROOT / f, OUT / f)
    (OUT / ".nojekyll").touch()

    found = []
    if SRC.exists():
        for p in sorted(SRC.rglob("*")):
            if not p.is_file():
                continue
            rel = p.relative_to(SRC).parts
            if any(x.startswith(".") for x in rel):
                continue
            if p.suffix.lower() == ".zip":
                from_zip(p.read_bytes(), list(rel[:-1]) + [p.stem], found)
            elif TEXT.search(p.name) and not SKIP.match(p.name):
                found.append((list(rel), p.read_bytes()))

    arquivos = []
    for parts, content in found:
        dest = OUT / "capitulos" / Path(*parts)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(content)
        arquivos.append({"path": "capitulos/" + "/".join(parts), "v": hashlib.sha1(content).hexdigest()[:12]})

    (OUT / "capitulos").mkdir(exist_ok=True)
    index = {"gerado": datetime.now(timezone.utc).isoformat(timespec="seconds"), "total": len(arquivos), "arquivos": arquivos}
    (OUT / "capitulos" / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(arquivos)} arquivo(s) de capítulo no índice")


if __name__ == "__main__":
    main()
