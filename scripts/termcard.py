#!/usr/bin/env python3
"""Tarjetas SVG de terminal: la carrocería de banner2.svg y de la tarjeta de donaciones, con escritura en bucle.

Se «teclea» el comando, se imprime la salida, se mantiene a la vista y vuelve a empezar: así la animación se ve
aunque la imagen quede abajo en la página. La animación solo tapa lo que aún no se ha escrito; si el visor no anima
o el sistema pide menos movimiento, se ve directamente el resultado completo.

Solo biblioteca estándar. Lo usan build.py (bloque «pronto») y stats.py (estadísticas).
"""
from html import escape

MONO = "ui-monospace, 'SFMono-Regular', Menlo, Consolas, 'Liberation Mono', monospace"
BG, BAR, BORDER = "#0d1117", "#161b22", "#30363d"
GREEN, AMBER, GREY, FG = "#7ee787", "#e3b341", "#8b949e", "#c9d1d9"
WIDTH = 440
CW = 8.4   # avance de un carácter a 14 px (textLength lo fija con cualquier fuente)
USER = "filonux@nix"


def text(x, y, s, color=FG, size=14, extra=""):
    """<text> de ancho fijo: ocupa lo mismo con cualquier fuente monoespaciada."""
    attrs = f' font-size="{size:g}"' if size != 14 else ""
    return (f'<text x="{x:g}" y="{y:g}" fill="{color}"{attrs}{extra} xml:space="preserve" '
            f'textLength="{len(s) * CW * size / 14:g}" lengthAdjust="spacing">{escape(s, quote=False)}</text>')


def cursor(x, y, color=GREEN):
    """Bloque parpadeante sobre la línea base `y`."""
    return f'<rect class="blink" x="{x:g}" y="{y - 12.5:g}" width="9" height="15" fill="{color}"/>'


class Typing:
    """Guion de la animación: cada llamada destapa una zona a continuación de la anterior, en un ciclo de `cycle` s."""

    def __init__(self, cycle, start=0.4):
        self.cycle, self.t = cycle, start
        self.covers, self.css, self.typer = [], [], ""

    def _pct(self, t):
        if t > self.cycle:
            raise SystemExit(f"termcard: la animación dura más que su ciclo ({self.cycle} s)")
        return f"{100 * t / self.cycle:.2f}%"

    def show(self, x, y, width, height, steps=1, dur=0.01, gap=0.08):
        """Destapa el rectángulo (x, y, width, height) de izquierda a derecha en `steps` saltos."""
        n = len(self.covers)
        a, b = self._pct(self.t), self._pct(self.t + dur)
        self.covers.append(f'<rect class="cv c{n}" transform="scale(0 1)" x="{x:g}" y="{y:g}" '
                           f'width="{width:g}" height="{height:g}" fill="{BG}"/>')
        self.css.append(f".c{n} {{ animation-name: k{n} }} @keyframes k{n} {{ 0%, {a} {{ transform: scaleX(1); "
                        f"animation-timing-function: steps({steps}, end) }} {b}, 100% {{ transform: scaleX(0) }} }}")
        self.t += dur + gap

    def line(self, x, y, chars, per_char=0.012, gap=0.05):
        """Destapa una línea de `chars` columnas que empieza en x, con línea base y."""
        self.show(x - 0.5, y - 14, chars * CW + 1, 19, chars, max(0.02, chars * per_char), gap)

    def command(self, y, path, cmd, x=20):
        """Prompt y comando tecleado con el cursor acompañando. Devuelve los elementos visibles."""
        prompt = f"{USER}:{path}$"
        cx = x + (len(prompt) + 1) * CW
        dur, width = len(cmd) * 0.07, len(cmd) * CW
        a, b = self._pct(self.t), self._pct(self.t + dur)
        end = self._pct(self.t + dur + 0.25)
        self.css.append(f".typer {{ animation: typer {self.cycle}s linear infinite }} @keyframes typer {{ "
                        f"0%, {a} {{ transform: translateX(0); opacity: 1; animation-timing-function: steps({len(cmd)}, end) }} "
                        f"{b} {{ transform: translateX({width:g}px); opacity: 1 }} "
                        f"{end}, 100% {{ transform: translateX({width:g}px); opacity: 0 }} }}")
        self.show(cx - 0.5, y - 14, width + 1, 19, len(cmd), dur, gap=0.35)
        # cursor de tecleo: se pinta encima de las tapas (lo coloca svg())
        self.typer = f'<g class="typer" opacity="0"><rect x="{cx:g}" y="{y - 12.5:g}" width="9" height="15" fill="{GREEN}"/></g>'
        return text(x, y, prompt, GREEN) + text(cx, y, cmd)


def svg(height, label, title, body, typing, css=""):
    """SVG completo: ventana con barra de tres puntos y `title`, el contenido `body` y, encima, las tapas de `typing`
    y su cursor de tecleo."""
    covers = "\n  ".join(typing.covers)
    anim = "\n    ".join(typing.css)
    extra = f"\n    {css}" if css else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" viewBox="0 0 {WIDTH} {height}" font-family="{MONO}" role="img" aria-labelledby="title">
  <title id="title">{escape(label, quote=False)}</title>
  <style>
    .blink {{ animation: blink 1.1s step-end infinite }}
    @keyframes blink {{ 50% {{ opacity: 0 }} }}
    .cv {{ transform-box: fill-box; transform-origin: 100% 50%; animation: {typing.cycle}s linear infinite }}
    {anim}{extra}
    @media (prefers-reduced-motion: reduce) {{ .blink {{ animation: none }} .cv, .typer {{ display: none }} }}
  </style>
  <defs>
    <clipPath id="card">
      <rect x="1" y="1" width="{WIDTH - 2}" height="{height - 2}" rx="14" ry="14"/>
    </clipPath>
  </defs>
  <rect x="1" y="1" width="{WIDTH - 2}" height="{height - 2}" rx="14" ry="14" fill="{BG}" stroke="{BORDER}" stroke-width="1"/>
  <g clip-path="url(#card)">
    <rect x="0" y="0" width="{WIDTH}" height="32" fill="{BAR}"/>
    <line x1="0" y1="32" x2="{WIDTH}" y2="32" stroke="{BORDER}" stroke-width="1"/>
    <circle cx="20" cy="16" r="5" fill="#ff5f56"/>
    <circle cx="38" cy="16" r="5" fill="#ffbd2e"/>
    <circle cx="56" cy="16" r="5" fill="#27c93f"/>
  </g>
  {text(WIDTH / 2, 20, title, GREY, 12, ' text-anchor="middle"')}
  {body}
  {covers}
  {typing.typer}
</svg>
'''
