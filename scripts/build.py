#!/usr/bin/env python3
"""Genera la web de estudio: index.html con un botón por tema y temas/tema-NN.html.

Uso: python3 scripts/build.py   (necesita pandoc). Los PDF los genera scripts/pdf.sh.
"""
import html, pathlib, re, subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEMAS = ROOT / "temas"
BLOQUES = [
    ("Programación", [11, 12, 23, 24, 25, 26, 27, 29, 30]),
    ("Sistemas operativos y ordenador", [1, 15, 16, 17, 20]),
    ("Redes", [61, 62, 63, 64, 65, 66, 67, 68, 69, 72]),
    ("Ingeniería del software", [48, 50, 52, 56, 57, 59]),
]

def titulo(md):
    first = md.read_text(encoding="utf-8").splitlines()[0]
    m = re.match(r"# Tema (\d+)\. (.*)", first)
    return int(m.group(1)), m.group(2)

def pagina_tema(md, n, t):
    lines = md.read_text(encoding="utf-8").splitlines()
    body = "\n".join(l for l in lines if not l.startswith("[← ") and not l.startswith("*Índice y estructura"))
    out = subprocess.run(["pandoc", "-f", "gfm", "-t", "html5"], input=body, capture_output=True, text=True, check=True).stdout
    nav = (f'<nav class="site-nav"><a class="btn btn-sec" href="../index.html">← Todos los temas</a>'
           f'<a class="btn btn-main" href="pdf/tema-{n}.pdf">Descargar PDF</a></nav>')
    doc = (f'<!doctype html>\n<html lang="es"><head><meta charset="utf-8">'
           f'<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#0f1719">'
           f'<title>Tema {n} · {html.escape(t)}</title><link rel="stylesheet" href="../assets/tema.css"></head>'
           f'<body>{nav}{out}</body></html>\n')
    (TEMAS / f"tema-{n}.html").write_text(doc, encoding="utf-8")

def main():
    temas = {}
    for md in sorted(TEMAS.glob("tema-*.md")):
        n, t = titulo(md)
        temas[n] = t
        pagina_tema(md, n, t)
    secciones = []
    for nombre, nums in BLOQUES:
        cards = []
        for n in nums:
            if n not in temas:
                continue
            t = html.escape(temas[n])
            cards.append(
                f'<article class="card"><p class="level">Tema {n}</p>'
                f'<h3><a href="temas/tema-{n}.html">{t}</a></h3>'
                f'<p class="actions"><a class="btn btn-main" href="temas/tema-{n}.html">Estudiar →</a>'
                f'<a class="btn btn-sec" href="temas/pdf/tema-{n}.pdf">PDF</a></p></article>')
        if cards:
            secciones.append(f'<section aria-label="{nombre}"><h2>{nombre}</h2><div class="grid">{"".join(cards)}</div></section>')
    index = ('<!doctype html>\n<html lang="es"><head><meta charset="utf-8">'
             '<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#0f1719">'
             '<title>Temas · Informática (254)</title><link rel="stylesheet" href="assets/site.css"></head>'
             '<body><header><div class="brand">Oposiciones 2027<span>Informática (254)</span></div></header>'
             '<main><div class="intro"><p class="eyebrow">Temario</p><h1>Temas para estudiar</h1></div>'
             + "".join(secciones) +
             '</main><footer>Informática (254) · Oposiciones 2027</footer></body></html>\n')
    (ROOT / "index.html").write_text(index, encoding="utf-8")
    print(f"{len(temas)} temas")

if __name__ == "__main__":
    main()
