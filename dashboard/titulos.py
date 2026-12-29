"""Títulos en Intro Black Alt como trazos SVG. La fuente es comercial (Fontfabric): no se sube al repositorio.
Uso: pip install fonttools && python3 titulos.py ruta/a/intro-black-alt.otf   (al añadir o cambiar un título)"""
import sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

TITULOS = {
    'cabecera': 'Seguimiento de gestión municipal',
    'programa': 'Programa electoral',
    'presupuesto24': 'Presupuesto 2024',
    'presupuesto25': 'Presupuesto 2025',
    'presupuesto26': 'Presupuesto 2026',
    'comparativa': 'Comparativa por años',
    'concejal': 'Ficha de concejal',
    'area': 'Detalle por área',
    'esnecesario': '#ESNECESARIO',
}
font = TTFont(sys.argv[1])
glyphs, cmap, upm = font.getGlyphSet(), font.getBestCmap(), font['head'].unitsPerEm
top, height = round(upm * .98), round(upm * 1.22)
for name, text in TITULOS.items():
    x, pen = 0, SVGPathPen(glyphs, ntos=lambda v: str(round(v)))
    for ch in text:
        g = glyphs[cmap[ord(ch)]]  # KeyError: la fuente no tiene ese carácter
        g.draw(TransformPen(pen, (1, 0, 0, -1, x, top)))
        x += g.width
    Path(__file__).with_name('img').joinpath(f'titulo-{name}.svg').write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {round(x)} {height}" fill="#1d1d1b"><path d="{pen.getCommands()}"/></svg>\n')
