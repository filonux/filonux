#!/usr/bin/env python3
"""Genera README.md (EN) y README.es.md (ES) desde una sola tabla de datos.

    python3 scripts/build.py

Además de los dos README, rellena el bloque de contacto de JOIN.md y UNETE.md (entre las marcas <!-- contact:start --> y
<!-- contact:end -->), para que correo y Session salgan siempre iguales en las cuatro páginas.

Solo biblioteca estándar. Edita DATOS y vuelve a ejecutar; no edites los README a mano.
Imágenes (ya ligeras; este script no las genera): iconos de herramientas en assets/icons/<id>.png|svg
(64 px, se muestran a 28), iconos de estado y categoría en assets/icons/*.svg y el botón de correo assets/email.svg.
Los botones «Únete» / «Join» (assets/join-<idioma>.svg) y la tarjeta «pronto» (assets/soon-<idioma>.svg) sí los genera este
script, de la misma tabla de textos; las de estadísticas (assets/stats-<idioma>.svg), scripts/stats.py.
"""
import re
import struct
import sys
from html import escape
from pathlib import Path
from urllib.parse import quote

sys.dont_write_bytecode = True  # antes de importar donate: no se crea scripts/__pycache__/ y el repo no necesita .gitignore

import termcard  # scripts/termcard.py: carrocería de terminal y efecto de escritura de las tarjetas SVG

try:  # scripts/donate.py: sección «./donar.sh». Vacía mientras scripts/direcciones.ini esté vacío.
    import donate
except ImportError:  # sin donate.py, el perfil se genera igual, sin la sección
    donate = None

ROOT = Path(__file__).resolve().parent.parent
FILES = {"en": "README.md", "es": "README.es.md"}


def L(es, en):
    return {"es": es, "en": en}


def tool(repo, icon, es, en, name=None):
    return {"repo": repo, "icon": icon, "name": name or repo, "es": es, "en": en}


def cat(icon, title, tools):
    return {"icon": icon, "title": title, "tools": tools}


def esc(x):
    return escape(x, quote=False).replace('"', "&quot;")


def img(src, alt="", width=None, height=None, align=None):
    size = "".join(f' {k}="{v}"' for k, v in (("width", width), ("height", height), ("align", align)) if v)
    return f'<img src="{esc(src)}"{size} alt="{esc(alt)}">'


def center(imgs):
    return '<p align="center">\n' + "\n".join(f"  {i}" for i in imgs) + "\n</p>"


def tool_icon(name):
    """<img> del icono `name` (assets/icons/<name>.png|svg); con una tupla, varios seguidos."""
    if isinstance(name, (tuple, list)):
        return " ".join(tool_icon(n) for n in name)
    f = next(iter(sorted((ROOT / "assets/icons").glob(f"{name}.*"))), None)
    if f is None:
        raise SystemExit(f"falta assets/icons/{name}.png|svg")
    return img(f"./assets/icons/{f.name}", width=28, height=28, align="absmiddle")


def screen_width(fname):
    """Ancho que da SCREEN_HEIGHT de alto, leído de la cabecera del PNG."""
    path = ROOT / "assets/screens" / fname
    if not path.is_file():
        hint = " (está en assets/icons/: muévela a assets/screens/)" if (ROOT / "assets/icons" / fname).is_file() else ""
        raise SystemExit(f"falta assets/screens/{fname}{hint}")
    w, h = struct.unpack(">II", path.read_bytes()[16:24])
    return round(SCREEN_HEIGHT * w / h)


def inline(s):
    """**negrita**, *cursiva* y `código` → HTML, para texto dentro de bloques HTML (donde GitHub no interpreta Markdown)."""
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", esc(s))
    s = re.sub(r"\*(.+?)\*", r"<em>\1</em>", s)
    return re.sub(r"`(.+?)`", r"<code>\1</code>", s)


def centered(s, tag="p"):
    return f'<{tag} align="center">{inline(s)}</{tag}>'


def studies(lang):
    """Grado y máster en un solo párrafo, cada uno en su línea (<br>, que `inline()` escaparía: se une aquí)."""
    return f'<p align="center">{"<br>".join(inline(f"**{x[lang]}**") for x in (DEGREE, MASTER))}</p>'


def status(lang):
    """Línea de estado (disponible · remoto · reubicación · startup): icono SVG + texto; el icono va como HTML, así que
    no pasa por inline(). Una entrada con un tercer valor se enlaza a la página Únete/Join (PAGES)."""
    parts = []
    for icon, x, *link in STATUS:
        part = f"{img(f'./assets/icons/{icon}.svg', width=22, height=22, align='absmiddle')} {inline(x[lang])}"
        parts.append(f'<a href="./{PAGES[lang]}">{part}</a>' if link else part)
    return f'<p align="center">{" · ".join(parts)}</p>'


# ── DATOS ─────────────────────────────────────────────────────────────────────
# Cada texto es L(es=..., en=...): ES y EN juntos para no desincronizarlos.

BANNER = "./assets/banner2.svg"
BANNER_WIDTH = 480

# Presentación en tres niveles: rol (h3) → estudios (negrita: grado y máster, cada uno en su línea) → frase (normal)
ROLE = L(es="Filósofo de la tecnología, arquitecto de sistemas & Builder",
         en="Philosopher of Technology, Systems Architect & Builder")

DEGREE = L(es="Graduado en Filosofía", en="BA in Philosophy")

MASTER = L(es="Máster Universitario en Filosofía Teórica y Práctica: Lógica, Historia y Filosofía de la Ciencia",
           en="MA in Theoretical and Practical Philosophy: Logic, History and Philosophy of Science")

TAGLINE = L(es="Convierto ideas y problemas complejos en herramientas funcionales, guiado por la filosofía KISS — LLMs, IA, interacción humano-IA, privacidad y open source.",
            en="I turn complex ideas and problems into functional tools, guided by the KISS philosophy — LLMs, AI, human-AI interaction, privacy, and open source.")

# (icono en assets/icons/<id>.svg, texto[, True]): se pintan en una sola línea, separados por « · ». Con True, la
# entrada enlaza a Únete/Join, donde está la explicación.
STATUS = [
    ("open-to-work", L(es="**Disponible para trabajar**", en="**Open to work**")),
    ("remote", L(es="**Remoto**: para cualquier empresa del mundo", en="**Remote**: for any company in the world")),
    ("relocation", L(es="**Reubicación**: a cualquier país", en="**Relocation**: any country")),
    ("startup", L(es="**Preparando futura startup**", en="**Preparing a future startup**"), True),
]

QUOTE = L(es="Quiero usar la tecnología, no que la tecnología me use a mí.",
      en="I want to use technology, not have technology use me.")

CMD = {
    "about": L(es="cat sobre-mi.md", en="cat about-me.md"),
    "tools": L(es="ls herramientas/", en="ls tools/"),
    "stack": L(es="cat stack.txt", en="cat stack.txt"),
    "stats": L(es="./estadisticas.sh", en="./stats.sh"),
    "contact": L(es="./contacto.sh", en="./contact.sh"),
}

# «Sobre mí»: un párrafo por elemento; la **negrita** marca las frases clave (es Markdown normal, fuera de bloques HTML).
ABOUT = [
    L(es="Siempre me han interesado la tecnología, los medios de comunicación y la privacidad. Gran parte de mi carrera ha estado dedicada a investigar los avances tecnológicos que la humanidad ha ido incorporando en sus sociedades, y cómo estos la han ido transformando, para bien y para mal. Con el paso de los años y los sucesivos cambios, he aprendido a **usar la tecnología desde ángulos que no estaban previstos**, es decir, usar ese artefacto tecnológico de una nueva forma que sirva como solución ante una dificultad, problema o automatización. Porque las piezas para la solución estaban ahí, pero faltaba montar el puzzle completo para que la solución se hiciese realidad.",
      en="I've always been drawn to technology, media, and privacy. A large part of my career has been spent researching the technological advances humanity keeps weaving into its societies, and how they've reshaped it, for better and for worse. Over the years, through one change after another, I've learned to **look at technology from angles it wasn't originally built for**: taking a piece of tech and repurposing it to solve a difficulty, a problem, or something that needed automating. The pieces for the solution were already there, what was missing was putting the whole puzzle together to make it real."),
    L(es="Esta idea es una de mis líneas de pensamiento: **se pueden construir soluciones increíbles con pocos recursos** si se sabe utilizarlos correctamente. Al mismo tiempo, esa misma filosofía KISS se traduce en **permitir que el usuario elija lo que quiera**, sin que esa elección le perjudique después. Estas ideas han repercutido en cómo están diseñadas las herramientas que te comparto. Lo hago de este modo porque es exactamente lo que hubiese necesitado cuando era un niño, ya que recuerdo lo que era abrir un programa en un idioma extraño, con una jerga técnica, plagado de opciones y menús, y sentirme abrumado por no saber qué hacer pese a saber que se pueden hacer innumerables cosas.",
      en="That's one of my core lines of thinking: **incredible solutions can be built with very few resources**, if you know how to use them right. At the same time, that same KISS philosophy translates into **letting the user choose what they want** without that choice working against them later. These ideas are what have shaped how the tools I share here are designed. I build them this way because it's exactly what I would have needed as a kid, I remember opening a program in an unfamiliar language, full of technical jargon, menus, and options, and feeling completely overwhelmed, unsure what to do despite knowing countless things were possible."),
    L(es="Ese tipo de impedimentos son los que trato de solventar cuando diseño una solución; el proceso para llegar a ella es lo que más me motiva, pues **disfruto aprendiendo, explorando todo lo que desconozco** y me encanta mejorar lo que ya sé. Eso es justo lo que me guía en la vida. La programación, la IA y la automatización son otro modo que he encontrado para trasladar mis ideas a la realidad; al mismo tiempo, me han dado una actividad placentera en la que puedo pasar muchas horas concentrado.",
      en="Those kinds of obstacles are exactly what I try to solve when I design something; the process of getting there is what motivates me most, since **I love learning, exploring what I don't yet know**, and getting better at what I already know. That's what guides me in life. Programming, AI, and automation are another way I've found to turn my ideas into reality, and at the same time, they've given me an activity I genuinely enjoy, one I can lose many focused hours in."),
]

# cat(icono de categoría, título, [herramientas]);  tool(repo, icono, es=, en=, name=); `icono` puede ser una tupla
CATEGORIES = [
    cat("maintenance", L(es="Mantenimiento del sistema", en="System maintenance"), [
        tool("Autostart_Manager", "autostart-manager",
             es="Un solo panel con buscador para activar o desactivar por lotes todo lo que arranca solo —apps, servicios systemd y tareas cron—. Lo crítico exige una confirmación aparte, las entradas del sistema nunca se reescriben y funciona en cualquier escritorio Linux, con instalación sin root.",
             en="One searchable panel to enable or disable, in batches, everything that starts on its own — apps, systemd services, and cron jobs. Critical items need a separate confirmation, system entries are never rewritten, and it runs on any Linux desktop, installed without root."),
        tool("Mint-Doctor", "mint-doctor",
             es="Diagnostica y repara los fallos documentados de Linux Mint 22.3 —claves GPG, driver NVIDIA, kernels acumulados, Timeshift sin copias reales...—. Por defecto explica cada hallazgo y pregunta antes de actuar; admite modo simulación, que no cambia nada, y modo automático, apto para tareas programadas.",
             en="Diagnoses and fixes the documented problems of Linux Mint 22.3 — GPG keys, NVIDIA driver, piled-up kernels, Timeshift with no real snapshots... By default it explains each finding and asks before acting; it also offers a dry-run mode that changes nothing and an unattended mode suited to scheduled tasks."),
    ]),
    cat("customization", L(es="Personalización y multimedia", en="Customization & multimedia"), [
        tool("Color-Mint", "color-mint",
             es="Personaliza Cinnamon —temas, panel, escritorio, terminal y fuentes— desde una sola ventana, con copia automática antes de cada «Aplicar». Lleva tu color de acento a cualquier tema y a las apps libadwaita, descarga temas de Cinnamon Spices y comparte presets como texto plano.",
             en="Customizes Cinnamon — themes, panel, desktop, terminal, and fonts — from a single window, with an automatic backup before every Apply. Carries your accent color to any theme and to libadwaita apps, fetches themes from Cinnamon Spices, and shares presets as plain text."),
        tool("PhoneCam", "phonecam",
             es="Usa la cámara y el micrófono de tu Android como webcam y micrófono de Linux por USB: 100% local y sin instalar nada en el móvil. Detecta el teléfono al conectarlo (con icono en la bandeja), gestiona su pantalla por ADB y descarga scrcpy verificado con SHA-256.",
             en="Use your Android phone's camera and mic as a webcam and microphone on Linux over USB: 100% local, nothing to install on the phone. It detects the phone on connect (with a tray icon), manages its screen over ADB, and downloads scrcpy verified with SHA-256."),
    ]),
    cat("backups", L(es="Copias de seguridad y configuración", en="Backups & configuration"), [
        tool("Mint-Setup", "mint-setup",
             es="Guarda la configuración de Cinnamon y de tus apps —paneles, temas, Wi-Fi, Docker, cabeceras LUKS...— en 20 módulos que eliges uno a uno, la compara con tu sistema y la restaura en una instalación nueva, con copia de recuperación para archivos y cabeceras LUKS.",
             en="Saves your Cinnamon and app setup — panels, themes, Wi-Fi, Docker, LUKS headers... — in 20 modules you pick one by one, compares it with your system, and restores it on a fresh install, keeping a recovery copy for files and LUKS headers."),
        tool("Simple-Backup", "simple-backup",
             es="Copias incrementales con rsync de tus carpetas a un disco externo: archivos reales, que abres desde cualquier PC. No borra nada por error, avisa de los fallos típicos y se adapta a FAT32, exFAT y NTFS. Programa copias con cron y añade snapshots de Timeshift.",
             en="Incremental rsync backups of your folders to an external drive: real files you can open on any PC. Never deletes by accident, warns about typical mistakes, and adapts to FAT32, exFAT, and NTFS. Schedules backups with cron and adds Timeshift snapshots."),
    ]),
    cat("security", L(es="Seguridad y privacidad", en="Security & privacy"), [
        tool("Enkripta", "enkripta",
             es="Cifra carpetas y archivos con AES-256, integrado en Nemo y el escritorio (doble clic, botón derecho). Cada vault admite varias contraseñas independientes que puedes añadir, cambiar o quitar sin volver a cifrar los datos, y rechaza vaults manipulados.",
             en="Encrypts folders and files with AES-256, built into Nemo and the desktop (double-click, right-click). Each vault accepts several independent passwords you can add, change, or remove without re-encrypting the data, and tampered vaults are rejected."),
        tool("Browser-Cleaner", "browser-cleaner",
             es="Limpia 14 navegadores (también Flatpak y Snap) con seis tipos de limpieza, de la rápida a la profunda. Conserva siempre tus marcadores, contraseñas y extensiones, y calcula el espacio que liberará antes de pedirte confirmación.",
             en="Cleans 14 browsers (Flatpak and Snap too) with six cleaning types, from quick to deep. Always keeps your bookmarks, passwords, and extensions, and calculates the space it will free before asking you to confirm."),
        tool("VPN-NetGuard", "vpn-netguard",
             es="Kill switch que corta el tráfico si la VPN falla, incluso al arrancar, y reconecta solo (también ante túneles zombi en WireGuard). Aleatoriza tu MAC en cada red, convive con los kill switch de otras VPN y funciona con panel, terminal o en servidores sin pantalla; se configura en 1 clic.",
             en="Kill switch that cuts traffic if the VPN fails, even at boot, and reconnects on its own (zombie WireGuard tunnels included). Randomizes your MAC on every network, coexists with other VPNs' kill switches, and runs from a panel, a terminal, or a headless server; set up in 1 click.",
         name="VPN NetGuard"),
    ]),
    cat("software-files", L(es="Gestión de software y archivos", en="Software & file management"), [
        tool("MintApp_Remover", "mintapp-remover",
             es="Desinstala programas —preinstalados, Flatpak y Snap incluidos— mostrando antes el plan real del gestor de paquetes y avisando si arrastraría metapaquetes. Limpia también dependencias huérfanas, cachés, registros y rastros de uso. Funciona con apt, dnf, pacman y zypper.",
             en="Uninstalls programs — preinstalled, Flatpak, and Snap included — after showing the package manager's real plan and warning if it would drag along meta-packages. Also cleans orphaned dependencies, caches, logs, and traces of use. Works with apt, dnf, pacman, and zypper."),
        tool("Renombrador", "renombrador",
             es="Renombra archivos y carpetas por lotes desde la terminal o el botón derecho de Nemo. Encadena métodos con vista previa, usa plantillas (16 listas para importar, con la fecha y hora de cada archivo) y deshace cualquiera de los últimos 20 lotes; nunca sobrescribe sin que lo pidas.",
             en="Batch-renames files and folders from the terminal or Nemo's right-click menu. Chains methods with a preview, uses templates (16 ready to import, with each file's own date and time), and undoes any of the last 20 batches; never overwrites unless you ask."),
    ]),
    cat("development", L(es="Desarrollo", en="Development"), [
        tool("LinuxMint-Scripter", ("linuxmint-scripter", "linux-scripter"),
             es="Taller de scripts con IA en un solo archivo HTML, para Linux Mint y otras distros: escribe, audita, explica y despliega en 13 lenguajes y HTML, con un modelo local o tu clave de API, y nunca ejecuta tus scripts. Trae plan agéntico, skills, workflows y control por agentes. Forma equipo con Bitácora Dev, que guarda la memoria de cada proyecto, y con Scriptya, que instala y lanza lo que escribes.",
             en="AI script workshop in a single HTML file, for Linux Mint and other distros: write, audit, explain, and deploy in 13 languages plus HTML, with a local model or your own API key, and never runs your scripts. Comes with an agentic plan, skills, workflows, and agent control. Teams up with Dev Log, which holds each project's memory, and with Scriptya, which installs and launches what you write."),
        tool("Bitacora-Dev", "devlog",
             es="Registra el porqué de cada cambio —versiones, decisiones, notas, pendientes y reversiones que conservan el historial— en un único archivo HTML, local y sin instalar. Una IA opcional, local o en la nube, analiza el historial y maneja todo el programa; un agente puede controlarlo por API.",
             en="Records the why behind every change — versions, decisions, notes, pending tasks, and reverts that keep history — in a single local HTML file, nothing to install. An optional AI, local or cloud, analyzes the history and operates the whole app; an agent can control it through its API.",
         name=L(es="Bitácora Dev", en="Dev Log")),
    ]),
    cat("automation", L(es="Automatización e integración", en="Automation & integration"), [
        tool("Scriptya", "scriptya",
             es="Menú y lanzador para tus scripts: respeta tus carpetas, los busca y ejecuta, y convierte cualquiera en una app con icono propio en el menú de Cinnamon o el escritorio. Compatible con 21 lenguajes, de Bash y Python a Rust, C++ o Java; se integra con Nemo y está preparado para agentes de IA. Recibe los scripts de LinuxMint Scripter y convierte en apps tanto a este como a Bitácora Dev.",
             en="Menu and launcher for your scripts: keeps your folder structure, finds and runs them, and turns any of them into an app with its own icon in the Cinnamon menu or on the desktop. Supports 21 languages, from Bash and Python to Rust, C++, and Java; integrates with Nemo and is ready for AI agents. Receives your scripts from LinuxMint Scripter and turns both it and Dev Log into apps."),
        tool("Mi-Lanzador", "mi-lanzador",
             es="Encadena pasos que abren programas, webs o comandos, colocan ventanas y simulan clics y teclas —como una macro de AutoHotkey—. Cada acción es un acceso directo que la ejecuta con un clic, sin abrir la ventana. Permite probar cada paso antes de guardarlo y escribe sus datos de forma atómica.",
             en="Chains steps that open programs, web pages, or commands, arrange windows, and simulate clicks and keys — like an AutoHotkey macro. Each action is a shortcut that runs it with one click, without opening the window. Lets you test each step before saving it and writes its data atomically."),
    ]),
]

# Tarjeta al final de las herramientas: `tail -f` a la espera de la siguiente. La genera soon_svg().
SOON = L(es="Más herramientas pronto", en="More tools coming soon")
SOON_CMD = L(es="tail -f herramientas.log", en="tail -f tools.log")


def soon_svg(lang):
    """Hueco de icono vacío para la próxima herramienta, con el titular «pronto» escrito en la terminal."""
    head, amber, size, cw = SOON[lang], termcard.AMBER, 16, termcard.CW * 16 / 14
    x, y, bold = 70, 94, ' font-weight="700"'
    end = x + len(head) * cw   # donde acaba el titular y empiezan los puntos
    typing = termcard.Typing(cycle=14)
    body = [
        typing.command(56, "~", SOON_CMD[lang]),
        f'<rect x="20" y="70" width="36" height="36" rx="8" fill="none" stroke="{amber}" stroke-width="1.5" stroke-dasharray="5 4"/>',
        f'<path d="M38 80v16M30 88h16" stroke="{amber}" stroke-width="2" stroke-linecap="round"/>',
        termcard.text(x, y, head, amber, size, bold),
        *(termcard.text(end + i * cw, y, ".", amber, size, f'{bold} class="dot d{i}"') for i in range(3)),
        f'<g class="walk">{termcard.cursor(end + 3 * cw + 4, y, amber)}</g>',  # el cursor avanza con los puntos
    ]
    typing.show(18, 68, 40, 40)                                                    # hueco
    typing.show(x - 0.5, y - 16, end - x + 0.5, 22, len(head), len(head) * 0.045)  # titular
    typing.show(end, y - 16, 3 * cw + 16, 22)                                      # puntos y cursor
    css = ".dot { animation: 2.4s step-end infinite }\n    "
    css += "\n    ".join(f".d{i} {{ animation-name: d{i} }} @keyframes d{i} {{ 0% {{ opacity: 0 }} {25 * (i + 1)}% {{ opacity: 1 }} }}"
                        for i in range(3))
    walk = " ".join(f"{25 * i}% {{ transform: translateX({(i - 3) * cw:g}px) }}" for i in range(4))
    css += f"\n    .walk {{ animation: walk 2.4s step-end infinite }} @keyframes walk {{ {walk} }}"
    css += "\n    @media (prefers-reduced-motion: reduce) { .dot, .walk { animation: none } }"
    return termcard.svg(122, f"{head}...", f"{termcard.USER}: ~", "\n  ".join(body), typing, css)


# Capturas destacadas, en una fila bajo el título de herramientas: (repo, archivo en assets/screens/, alt).
# Todas con la misma altura; el ancho sale del PNG. La suma de anchos debe quedar por debajo de ~815 px (GitHub da
# 832 útiles, menos el hueco entre imágenes y algo de margen): si no, baja SCREEN_HEIGHT.
# Se omite `height` para que escalen sin deformarse en móvil (donde se apilan).
# Vacía a propósito: assets/screens/ no existe en el repo y el README publicado no lleva esta fila. Para activarla,
# crea assets/screens/ con los PNG y añade aquí las entradas, p. ej.:
#     ("PhoneCam", "phonecam-en.png", L(es="Menú de PhoneCam", en="PhoneCam menu")),
#     ("Renombrador", "renombrador-en.png", L(es="Menú de Renombrador", en="Renombrador menu")),
SCREEN_HEIGHT = 270
SCREENS = []

def badge(alt, text, color, logo=None, logo_color="white"):
    """Etiqueta de shields.io (alt, url). `text` se escapa solo; `logo` es un slug de Simple Icons (si shields no lo
    conoce, la etiqueta sale igual, sin logo). Colores del perfil: verde 7EE787, ámbar E3B341."""
    label = quote(text.replace("-", "--").replace("_", "__"), safe="")
    url = f"https://img.shields.io/badge/-{label}-{color}?style=flat-square"
    if logo:
        url += f"&logo={logo}&logoColor={logo_color}"
    return (alt, url)


# Una fila (un <p align="center">) por grupo. Para añadir o quitar una etiqueta, toca solo su línea.
STACK = [
    [   # lenguajes (dos filas para que no se partan solas)
        badge("Bash", "Bash", "4EAA25", "gnubash"),
        badge("Python", "Python", "3776AB", "python"),
        badge("JavaScript", "JavaScript", "F7DF1E", "javascript", "black"),
        badge("TypeScript", "TypeScript", "3178C6", "typescript"),
        badge("HTML5", "HTML5", "E34F26", "html5"),
        badge("CSS3", "CSS3", "1572B6", "css"),
    ],
    [
        badge("Go", "Go", "00ADD8", "go"),
        badge("Rust", "Rust", "B7410E", "rust"),
        badge("C", "C", "A8B9CC", "c", "black"),
        badge("C++", "C++", "00599C", "cplusplus"),
        badge("Java", "Java", "ED8B00", "openjdk"),
        badge("PHP", "PHP", "777BB4", "php"),
        badge("Perl", "Perl", "0073A1", "perl"),
        badge("Ruby", "Ruby", "CC342D", "ruby"),
        badge("Lua", "Lua", "000080", "lua"),
    ],
    [   # Linux y escritorio
        badge("Linux", "Linux", "FCC624", "linux", "black"),
        badge("Linux Mint", "Linux Mint", "87CF3E", "linuxmint"),
        badge("GTK/Zenity", "GTK / Zenity", "4A86CF", "gnome"),
        badge("Git", "Git", "F05032", "git"),
    ],
    [   # IA y agentes
        badge("LLMs", "LLMs", "7C3AED"),
        badge("AI Agents", "AI Agents", "7C3AED"),
        badge("MCP", "MCP", "7C3AED", "modelcontextprotocol"),
        badge("Local AI", "Local AI", "7C3AED"),
    ],
    [   # automatización y arquitectura
        badge("Automation", "Automation", "E3B341", None, "black"),
        badge("Architecture Design", "Architecture Design", "7EE787", None, "black"),
    ],
]

# Tarjetas «./estadisticas.sh»: las genera scripts/stats.py y las renueva .github/workflows/stats.yml.
STATS_ALT = L(es="Estadísticas de GitHub de filonux", en="filonux's GitHub stats")

CONTACT = L(es="Abierto a roles como `AI Product Engineer`, `Founding AI Engineer` y afines — impacto social de la tecnología, construcción de producto o interacción humano-IA — además de colaboraciones.\n\nMás allá de estos cargos, estoy abierto a **cualquier rol que implique resolver problemas con tecnología**.\n\n**Busco aliados para mi futura startup** de privacidad, seguridad, IA, automatización y herramientas. Si entiendes mi trabajo y las ideas que hay detrás de mis proyectos, escríbeme por correo o por Session: de tú a tú, sin CV ni formularios, hablamos.",
      en="Open to roles like `AI Product Engineer`, `Founding AI Engineer`, and similar — tech's social impact, product building, or human-AI interaction — plus collabs.\n\nBeyond these titles, I'm open to **any role that involves solving problems with technology**.\n\n**I'm looking for allies for my future startup** in privacy, security, AI, automation, and tools. If you understand my work and the ideas behind my projects, write to me by email or Session: one-on-one, no CVs, no forms, we just talk.")

TAGS = "`AI Tools` · `Local AI` · `MCP` · `Automation`"

EMAIL_ADDR = "filonux@proton.me"
# Botón de 222×44 px (44 px de alto para pulsarlo bien en móvil); el alt es la dirección, para lectores de pantalla.
EMAIL = f'<a href="mailto:{EMAIL_ADDR}">{img("./assets/email.svg", EMAIL_ADDR, width=222, height=44)}</a>'

# Botón secundario «Únete» / «Join», junto al del correo (que sigue siendo el principal: solo este lleva el haz ámbar).
# Mismo alto (44 px) y misma construcción que email.svg, pero sin animación y con el borde más suave. Lo genera main().
JOIN_TEXT = L(es=("Únete", "el porqué"), en=("Join", "the why"))
JOIN_H = 44
_MONO = "ui-monospace, 'SFMono-Regular', Menlo, Consolas, 'Liberation Mono', monospace"


def join_size(lang):
    """(ancho, alto) del botón: 17 px de margen, texto monoespaciado a 14 px (8,4 px por carácter), 14 de hueco, flecha de 14 y 16 de margen."""
    verb, why = JOIN_TEXT[lang]
    return round(17 + (len(verb) + 2 + len(why)) * 8.4 + 14 + 14 + 16), JOIN_H


def join_svg(lang):
    verb, why = JOIN_TEXT[lang]
    w, h = join_size(lang)
    tw = (len(verb) + 2 + len(why)) * 8.4
    r, cy, ax = 10, h / 2, w - 16 - 14
    v, rest, alt = escape(verb, quote=True), escape(": " + why, quote=True), escape(f"{verb}: {why}", quote=True)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{_MONO}" role="img" aria-labelledby="title">
  <title id="title">{alt}</title>
  <!-- Botón secundario: mismo borde verde y tipografía que email.svg pero más suave y sin haz ámbar, para que el correo siga siendo
       el principal. El verbo va en verde y negrita; el resto, en gris; la flecha ámbar es la del sobre y la del corazón. -->
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{r}" ry="{r}" fill="#0d1117"/>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{r}" ry="{r}" fill="#7ee787" fill-opacity="0.06"/>
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{r}" ry="{r}" fill="none" stroke="#7ee787" stroke-opacity="0.45" stroke-width="1.5"/>
  <text x="17" y="{cy + 5:g}" font-size="14" textLength="{tw:g}" lengthAdjust="spacing"><tspan fill="#7ee787" font-weight="700">{v}</tspan><tspan fill="#8b949e">{rest}</tspan></text>
  <g transform="translate({ax:g} {cy:g})" fill="none" stroke="#e3b341" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
    <path d="M0 0H12M7.5 -4.5L12 0L7.5 4.5"/>
  </g>
</svg>
'''


def join_button(lang):
    w, h = join_size(lang)
    verb, why = JOIN_TEXT[lang]
    return f'<a href="./{PAGES[lang]}">{img(f"./assets/join-{lang}.svg", f"{verb}: {why}", width=w, height=h)}</a>'

# Session ID: 66 caracteres hexadecimales, empieza por 05. Vacío = no se publica Session en ninguna página.
SESSION_ID = "05a6d7103c5f6214527ca7538c4b5d3f878651112afac165a992775c360fcbf353"
SESSION_NOTE = L(es="mensajería cifrada de extremo a extremo, sin número de teléfono", en="end-to-end encrypted messenger, no phone number")


def session_id():
    """El Session ID validado, o \"\" si está vacío. Se valida el formato para no publicar una errata."""
    if SESSION_ID and not re.fullmatch(r"05[0-9a-f]{64}", SESSION_ID):
        raise SystemExit("SESSION_ID no tiene el formato de un Session ID (66 caracteres hexadecimales que empiezan por 05)")
    return SESSION_ID


def session_block(lang):
    """README: «**Session** — nota:» y el ID en un bloque de código (botón de copiar; sin desbordar en móvil). \"\" si no hay."""
    sid = session_id()
    return f"**Session** — {SESSION_NOTE[lang]}:\n\n```\n{sid}\n```" if sid else ""


# Bloque de contacto de JOIN.md y UNETE.md: lo rellena main() entre las marcas <!-- contact:start/end -->.
PAGES = {"en": "JOIN.md", "es": "UNETE.md"}
PAGE_HEAD = L(es=("Escríbeme por correo o por Session, la que prefieras:", "Escríbeme por correo:"),
              en=("Write to me by email or Session, whichever you prefer:", "Write to me by email:"))
PAGE_EMAIL = L(es="Correo", en="Email")
PAGE_TAIL = L(es="Cuéntame qué te trae, qué sabes hacer o qué te gustaría aprender y cómo prefieres que hablemos. No te contestará una máquina: te contestaré personalmente, tomándome el tiempo de estudiar tu trabajo en GitHub o lo que me quieras enseñar.",
              en="Tell me what brings you here, what you can do or what you'd like to learn, and how you'd prefer to talk. No machine will answer you: I'll reply personally, taking the time to study your work on GitHub or whatever you'd like to show me.")


def page_contact(lang):
    sid = session_id()
    items = [f"- **{PAGE_EMAIL[lang]}:** [`{EMAIL_ADDR}`](mailto:{EMAIL_ADDR})"]
    if sid:
        items.append(f"- **Session** ({SESSION_NOTE[lang]}):\n  ```\n  {sid}\n  ```")
    return f"{PAGE_HEAD[lang][0 if sid else 1]}\n\n" + "\n".join(items) + f"\n\n{PAGE_TAIL[lang]}"


PROMPT = "```\nfilonux@nix:~$ _\n```"


def tool_table(tools, lang):
    """Una ficha por fila: icono y nombre arriba, descripción debajo. Con una sola columna el texto usa todo el ancho
    también en el móvil (con dos quedaba en ~80 px a 360 px). Sin líneas en blanco: cortarían el bloque HTML."""
    rows = []
    for x in tools:
        name = x["name"][lang] if isinstance(x["name"], dict) else x["name"]
        rows.append(f'<tr><td>\n<a href="https://github.com/filonux/{x["repo"]}">{tool_icon(x["icon"])} '
                    f'<strong>{esc(name)}</strong></a><br>\n{inline(x[lang])}\n</td></tr>')
    return "<table>\n" + "\n".join(rows) + "\n</table>"


# ── RENDER ────────────────────────────────────────────────────────────────────

def render(lang):
    t = lambda v: v[lang] if isinstance(v, dict) else v
    h2 = lambda key: f"## `$ {t(CMD[key])}`"

    switch = " · ".join(
        f"<strong>{code}</strong>" if code.lower() == lang else f'<a href="./{FILES[code.lower()]}">{code}</a>'
        for code in ("ES", "EN"))
    b = [f'<p align="right"><sub>{switch}</sub></p>',
         center([img(BANNER, "FILONUX TOOLS", width=BANNER_WIDTH)]),
         centered(t(ROLE), "h3"), studies(lang), centered(t(TAGLINE)),
         status(lang), centered(f"*{t(QUOTE)}*"),
         h2("about"), *map(t, ABOUT), h2("tools")]

    if SCREENS:
        b.append(center(f'<a href="https://github.com/filonux/{repo}">{img(f"./assets/screens/{f}", t(alt), width=screen_width(f))}</a>'
                        for repo, f, alt in SCREENS))

    for c in CATEGORIES:
        icon = img(f"./assets/icons/{c['icon']}.svg", width=22, height=22, align="absmiddle")
        b.append(f"### {icon} {t(c['title'])}")
        b.append(tool_table(c["tools"], lang))

    b.append(center([img(f"./assets/soon-{lang}.svg", f"{SOON[lang]}...", width=BANNER_WIDTH)]))

    b += [h2("stack"), *(center(img(u, a) for a, u in row) for row in STACK),
          h2("stats"), center([img(f"./assets/stats-{lang}.svg", t(STATS_ALT), width=BANNER_WIDTH)])]
    if donate:  # «./donar.sh», entre «stats» y «contact»; "" mientras direcciones.ini esté vacío
        d = donate.render(lang, marked=True, width=BANNER_WIDTH)
        if d:
            b.append(d)
    # Correo (principal) y Únete/Join (secundario) en la misma línea; en un móvil estrecho el segundo baja debajo. El hueco es un
    # espacio en N (&ensp;) y no &nbsp;: este último impediría que los dos botones se separaran en dos líneas y desbordaría.
    b += [h2("contact"), t(CONTACT), TAGS, f"{EMAIL}&ensp;&ensp;{join_button(lang)}"]
    if session_block(lang):
        b.append(session_block(lang))
    b.append(PROMPT)
    return "\n\n".join(b) + "\n"


PAGE_BLOCK = re.compile(r"(<!-- contact:start -->).*?(<!-- contact:end -->)", re.S)


def fill_page(lang):
    """Rellena el bloque de contacto de JOIN.md / UNETE.md. Si la página o las marcas no existen, no hace nada."""
    path = ROOT / PAGES[lang]
    if not path.is_file():
        return
    text = path.read_text(encoding="utf-8")
    new, n = PAGE_BLOCK.subn(lambda m: f"{m.group(1)}\n{page_contact(lang)}\n{m.group(2)}", text)
    if n and new != text:
        path.write_text(new, encoding="utf-8")
        print("actualizado", PAGES[lang])


def write_svg(name, svg):
    """Escribe assets/<name> solo si la imagen cambia: así no se borran las credenciales C2PA que añaden las
    herramientas de IA (ver donate.same_svg) ni aparecen archivos «modificados» sin estarlo."""
    path = ROOT / "assets" / name
    if donate and path.is_file() and donate.same_svg(path.read_text(encoding="utf-8"), svg):
        return
    path.write_text(svg, encoding="utf-8")
    print("escrito", f"assets/{name}")


def main():
    for lang, name in FILES.items():
        (ROOT / name).write_text(render(lang), encoding="utf-8")
        print("escrito", name)
        for asset, svg in (("join", join_svg), ("soon", soon_svg)):
            write_svg(f"{asset}-{lang}.svg", svg(lang))
        fill_page(lang)


if __name__ == "__main__":
    main()
