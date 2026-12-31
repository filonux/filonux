#!/usr/bin/env python3
"""Genera assets/stats-es.svg y stats-en.svg: la tarjeta «./estadisticas.sh» con datos de la API de GitHub.

    python3 scripts/stats.py      # GITHUB_TOKEN es opcional: sin él, 60 peticiones/hora (gasta 2 + 2 por repo)

Lo ejecuta a diario .github/workflows/stats.yml. Si la API falla, sale con error y no toca las tarjetas.
Solo biblioteca estándar.
"""
import json
import os
import re
import sys
from urllib.error import HTTPError
from urllib.request import Request, urlopen

sys.dont_write_bytecode = True  # antes de importar build y termcard: no se crea scripts/__pycache__/

import build     # CMD["stats"] (el mismo comando que el título del README) y write_svg()
import termcard

USER = "filonux"
API = os.environ.get("GITHUB_API_URL", "https://api.github.com")   # Actions la define
TOP = 5          # lenguajes con fila propia; el resto suma en «Otros»
CYCLE = 20       # segundos por vuelta: unos 8 escribiendo y el resto a la vista

TEXT = {
    "es": {"repos": "Repos", "stars": "Estrellas", "commits": "Commits", "followers": "Seguidores", "since": "Desde",
           "langs": "# lenguajes", "other": "Otros", "title": "Estadísticas de GitHub de filonux"},
    "en": {"repos": "Repos", "stars": "Stars", "commits": "Commits", "followers": "Followers", "since": "Since",
           "langs": "# languages", "other": "Other", "title": "filonux's GitHub stats"},
}
ROWS = ("repos", "stars", "commits", "followers", "since")

# Φ de banner2.svg (ocupa de 180,67 a 260,167): la firma.
PHI = ("M200 67h40v5h-40zM215 72h10v10h-10zM205 82h30v5h-30zM195 87h50v5h-50zM190 92h15v5h-15zM215 92h10v50h-10z"
       "M235 92h15v5h-15zM185 97h15v5h-15zM240 97h15v5h-15zM185 102h10v5h-10zM245 102h10v5h-10zM180 107h10v20h-10z"
       "M250 107h10v20h-10zM185 127h10v5h-10zM245 127h10v5h-10zM185 132h15v5h-15zM240 132h15v5h-15zM190 137h15v5h-15z"
       "M235 137h15v5h-15zM195 142h50v5h-50zM205 147h30v5h-30zM215 152h10v10h-10zM200 162h40v5h-40z")


# ── DATOS ─────────────────────────────────────────────────────────────────────

def get(path):
    """GET a la API → (JSON, cabecera Link)."""
    headers = {"Accept": "application/vnd.github+json", "User-Agent": USER, "X-GitHub-Api-Version": "2022-11-28"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    with urlopen(Request(API + path, headers=headers), timeout=30) as r:
        return json.load(r), r.headers.get("Link") or ""


def own_repos():
    """Repositorios públicos propios (sin forks)."""
    repos, page = [], 1
    while True:
        batch, link = get(f"/users/{USER}/repos?type=owner&per_page=100&page={page}")
        repos += batch
        if 'rel="next"' not in link:
            return [r for r in repos if not r["fork"]]
        page += 1


def count_commits(repo):
    """Commits de USER en la rama principal: con per_page=1, el número de la última página es el total."""
    try:
        data, link = get(f"/repos/{USER}/{repo}/commits?author={USER}&per_page=1")
    except HTTPError as e:
        if e.code == 409:  # repositorio vacío
            return 0
        raise
    last = re.search(r'[?&]page=(\d+)>; rel="last"', link)
    return int(last.group(1)) if last else len(data)


def fetch():
    user, _ = get(f"/users/{USER}")
    repos = own_repos()
    langs = {}
    for r in repos:
        for name, size in get(f"/repos/{USER}/{r['name']}/languages")[0].items():
            langs[name] = langs.get(name, 0) + size
    return {
        "repos": len(repos),
        "stars": sum(r["stargazers_count"] for r in repos),
        "commits": sum(count_commits(r["name"]) for r in repos),
        "followers": user["followers"],
        "since": int(user["created_at"][:4]),
        "langs": langs,
    }


# ── TARJETA ───────────────────────────────────────────────────────────────────

def shares(langs, other):
    """[(lenguaje, % del total)]: los TOP mayores y, si queda algo que no redondee a 0, una fila `other`."""
    total = sum(langs.values()) or 1
    ranked = sorted(langs.items(), key=lambda kv: (-kv[1], kv[0]))
    rows = [(name, 100 * size / total) for name, size in ranked[:TOP]]
    rest = 100 * sum(size for _, size in ranked[TOP:]) / total
    return rows + ([(other, rest)] if rest >= 0.05 else [])


def number(value, lang, decimals=0):
    """1234.5 → «1.234,5» (es) / «1,234.5» (en)."""
    s = f"{value:,.{decimals}f}"
    return s.translate(str.maketrans(",.", ".,")) if lang == "es" else s


def symbol(x, y, p=8):
    """Prompt «>_» en píxeles, con el mismo halo que la Φ; el guion bajo parpadea como un cursor."""
    chevron = "".join(f"M{x + col * p} {y + row * p}h{2 * p}v{p}h-{2 * p}z"
                      for row, col in enumerate((0, 1, 2, 3, 4, 3, 2, 1, 0)))
    under = f"M{x + 7 * p} {y + 8 * p}h{5 * p}v{p}h-{5 * p}z"
    return (f'<defs><filter id="bloom" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3.5"/>'
            f'</filter></defs>\n  <path d="{chevron}" fill="{termcard.GREEN}" opacity="0.5" filter="url(#bloom)"/>'
            f'<path d="{chevron}" fill="{termcard.GREEN}" shape-rendering="crispEdges"/>\n  '
            f'<g class="blink"><path d="{under}" fill="{termcard.AMBER}" opacity="0.5" filter="url(#bloom)"/>'
            f'<path d="{under}" fill="{termcard.AMBER}" shape-rendering="crispEdges"/></g>')


def card(data, lang):
    t, cw = TEXT[lang], termcard.CW
    green, amber, grey, fg, bold = termcard.GREEN, termcard.AMBER, termcard.GREY, termcard.FG, ' font-weight="700"'
    typing = termcard.Typing(cycle=CYCLE)
    body = [typing.command(56, "~", build.CMD["stats"][lang]), symbol(28, 108)]
    typing.show(16, 96, 120, 96, steps=12, dur=0.45)                          # símbolo (con su halo)

    # Bloque tipo neofetch: usuario@host, subrayado y «clave: valor»
    x, value_x = 156, 156 + 12 * cw
    host = f"{USER}@github"
    body += [termcard.text(x, 88, host, green, extra=bold), termcard.text(x, 104, "-" * len(host), grey)]
    typing.line(x, 88, len(host))
    typing.line(x, 104, len(host))
    for i, key in enumerate(ROWS):
        y = 126 + i * 21
        value = str(data[key]) if key == "since" else number(data[key], lang)
        body += [termcard.text(x, y, f"{t[key]}:", amber), termcard.text(value_x, y, value, fg)]
        typing.line(x, y, 12 + len(value), per_char=0.02)

    # Lenguajes: cada fila se destapa de izquierda a derecha, así la barra «crece»
    y = 246
    body.append(termcard.text(20, y, t["langs"], grey))
    typing.line(20, y, len(t["langs"]))
    rows = shares(data["langs"], t["other"])
    top = max((pct for _, pct in rows), default=0) or 1
    for name, pct in rows:
        y += 22
        name = name if len(name) <= 11 else name[:10] + "…"
        label = number(pct, lang, 1) + (" %" if lang == "es" else "%")
        body += [termcard.text(20, y, name, fg),
                 f'<rect x="124" y="{y - 10}" width="228" height="9" rx="2" fill="{termcard.BAR}"/>',
                 f'<rect x="124" y="{y - 10}" width="{max(2, 228 * pct / top):.1f}" height="9" rx="2" fill="{green}"/>',
                 termcard.text(420 - len(label) * cw, y, label, grey)]
        typing.show(19.5, y - 14, 401.5, 19, steps=32, dur=0.3, gap=0.05)

    # Firma (separador de firma de Unix «-- ») y prompt a la espera
    y += 38
    sign = "Filonux"
    sx = 420 - len(sign) * cw
    body += [termcard.text(sx - 26 - 3 * cw, y, "--", grey),
             f'<path transform="translate({sx - 22:g} {y - 15}) scale(0.19) translate(-180 -67)" d="{PHI}" fill="{amber}"/>',
             termcard.text(sx, y, sign, amber, extra=bold)]
    typing.show(sx - 27 - 3 * cw, y - 16, 2 * cw + 2, 21)                    # «--»
    typing.show(sx - 23, y - 17, 18, 23)                                     # Φ
    typing.show(sx - 0.5, y - 14, len(sign) * cw + 1, 19, len(sign), 0.6)    # el nombre, tecleado despacio
    y += 28
    prompt = f"{termcard.USER}:~$"
    body += [termcard.text(20, y, prompt, green), termcard.cursor(20 + (len(prompt) + 1) * cw, y)]
    typing.show(19.5, y - 14, (len(prompt) + 1) * cw + 11, 19)

    summary = ", ".join(f"{t[k]}: {data[k]}" for k in ROWS)
    summary += ". " + ", ".join(f"{name} {number(pct, lang, 1)}%" for name, pct in rows)
    return termcard.svg(y + 20, f"{t['title']}. {summary}", f"{termcard.USER}: ~", "\n  ".join(body), typing)


def main():
    try:
        data = fetch()
    except HTTPError as e:
        hint = " (límite de la API: define GITHUB_TOKEN o espera una hora)" if e.code in (403, 429) else ""
        sys.exit(f"stats.py: GitHub respondió {e.code}{hint}. No se ha cambiado nada.")
    except OSError as e:  # sin red, tiempo agotado o conexión cortada
        sys.exit(f"stats.py: sin conexión con la API ({e}). No se ha cambiado nada.")
    for lang in TEXT:
        build.write_svg(f"stats-{lang}.svg", card(data, lang))


if __name__ == "__main__":
    main()
