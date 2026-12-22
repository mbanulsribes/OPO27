# Scripts

Tras añadir o cambiar un tema en `temas/tema-NN.md`:

1. `python3 scripts/build.py` regenera la portada (`index.html`, un botón por tema) y las páginas `temas/tema-NN.html`. Para que un tema salga en la portada, su número debe estar en `BLOQUES`.
2. `./scripts/pdf.sh` regenera los PDF de `temas/pdf/`.

Necesitan pandoc y Google Chrome.
