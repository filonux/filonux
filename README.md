<p align="right"><sub><a href="./README.es.md">ES</a> · <strong>EN</strong></sub></p>

<p align="center">
  <img src="./assets/banner2.svg" width="480" alt="FILONUX TOOLS">
</p>

<h3 align="center">Philosopher of Technology &amp; Builder</h3>

<p align="center"><strong>BA in Philosophy</strong><br><strong>MA in Theoretical and Practical Philosophy: Logic, History and Philosophy of Science</strong></p>

<p align="center">I turn complex ideas and problems into functional tools, guided by the KISS philosophy — LLMs, AI, human-AI interaction, privacy, and open source.</p>

<p align="center"><img src="./assets/icons/open-to-work.svg" width="22" height="22" align="absmiddle" alt=""> <strong>Open to work</strong> · <img src="./assets/icons/remote.svg" width="22" height="22" align="absmiddle" alt=""> <strong>Remote</strong>: for any company in the world · <img src="./assets/icons/relocation.svg" width="22" height="22" align="absmiddle" alt=""> <strong>Relocation</strong>: any country · <a href="./JOIN.md"><img src="./assets/icons/startup.svg" width="22" height="22" align="absmiddle" alt=""> <strong>Preparing a future startup</strong></a></p>

<p align="center"><em>I want to use technology, not have technology use me.</em></p>

## `$ cat about-me.md`

I've always been drawn to technology, media, and privacy. A large part of my career has been spent researching the technological advances humanity keeps weaving into its societies, and how they've reshaped it, for better and for worse. Over the years, through one change after another, I've learned to **look at technology from angles it wasn't originally built for**: taking a piece of tech and repurposing it to solve a difficulty, a problem, or something that needed automating. The pieces for the solution were already there, what was missing was putting the whole puzzle together to make it real.

That's one of my core lines of thinking: **incredible solutions can be built with very few resources**, if you know how to use them right. At the same time, that same KISS philosophy translates into **letting the user choose what they want** without that choice working against them later. These ideas are what have shaped how the tools I share here are designed. I build them this way because it's exactly what I would have needed as a kid, I remember opening a program in an unfamiliar language, full of technical jargon, menus, and options, and feeling completely overwhelmed, unsure what to do despite knowing countless things were possible.

Those kinds of obstacles are exactly what I try to solve when I design something; the process of getting there is what motivates me most, since **I love learning, exploring what I don't yet know**, and getting better at what I already know. That's what guides me in life. Programming, AI, and automation are another way I've found to turn my ideas into reality, and at the same time, they've given me an activity I genuinely enjoy, one I can lose many focused hours in.

## `$ ls tools/`

### <img src="./assets/icons/maintenance.svg" width="22" height="22" align="absmiddle" alt=""> System maintenance

| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Tool&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | What it does |
|:---:|:---|
| [<img src="./assets/icons/autostart-manager.png" width="28" height="28" alt=""><br>**Autostart_Manager**](https://github.com/filonux/Autostart_Manager) | One searchable panel to enable or disable, in batches, everything that starts on its own — apps, systemd services, and cron jobs. Critical items need a separate confir&shy;mation, system entries are never rewritten, and it runs on any Linux desktop, installed without root. |
| [<img src="./assets/icons/mint-doctor.png" width="28" height="28" alt=""><br>**Mint-Doctor**](https://github.com/filonux/Mint-Doctor) | Diagnoses and fixes the docu&shy;mented problems of Linux Mint 22.3 — GPG keys, NVIDIA driver, piled-up kernels, Timeshift with no real snap&shy;shots... By default it explains each finding and asks before acting; it also offers a dry-run mode that changes nothing and an unattended mode suited to scheduled tasks. |

### <img src="./assets/icons/customization.svg" width="22" height="22" align="absmiddle" alt=""> Customization & multimedia

| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Tool&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | What it does |
|:---:|:---|
| [<img src="./assets/icons/color-mint.png" width="28" height="28" alt=""><br>**Color-Mint**](https://github.com/filonux/Color-Mint) | Customizes Cinnamon — themes, panel, desktop, terminal, and fonts — from a single window, with an automatic backup before every Apply. Carries your accent color to any theme and to libadwaita apps, fetches themes from Cinnamon Spices, and shares presets as plain text. |
| [<img src="./assets/icons/phonecam.png" width="28" height="28" alt=""><br>**PhoneCam**](https://github.com/filonux/PhoneCam) | Use your Android phone's camera and mic as a webcam and micro&shy;phone on Linux over USB: 100% local, nothing to install on the phone. It detects the phone on connect (with a tray icon), manages its screen over ADB, and downloads scrcpy verified with SHA-256. |

### <img src="./assets/icons/backups.svg" width="22" height="22" align="absmiddle" alt=""> Backups & configuration

| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Tool&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | What it does |
|:---:|:---|
| [<img src="./assets/icons/mint-setup.png" width="28" height="28" alt=""><br>**Mint-Setup**](https://github.com/filonux/Mint-Setup) | Saves your Cinnamon and app setup — panels, themes, Wi-Fi, Docker, LUKS headers... — in 20 modules you pick one by one, compares it with your system, and restores it on a fresh install, keeping a recovery copy for files and LUKS headers. |
| [<img src="./assets/icons/simple-backup.png" width="28" height="28" alt=""><br>**Simple-Backup**](https://github.com/filonux/Simple-Backup) | Incremental rsync backups of your folders to an external drive: real files you can open on any PC. Never deletes by accident, warns about typical mistakes, and adapts to FAT32, exFAT, and NTFS. Schedules backups with cron and adds Timeshift snap&shy;shots. |

### <img src="./assets/icons/security.svg" width="22" height="22" align="absmiddle" alt=""> Security & privacy

| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Tool&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | What it does |
|:---:|:---|
| [<img src="./assets/icons/enkripta.svg" width="28" height="28" alt=""><br>**Enkripta**](https://github.com/filonux/Enkripta) | Encrypts folders and files with AES-256, built into Nemo and the desktop (double-click, right-click). Each vault accepts several indepen&shy;dent passwords you can add, change, or remove without re-encrypting the data, and tampered vaults are rejected. |
| [<img src="./assets/icons/browser-cleaner.png" width="28" height="28" alt=""><br>**Browser-Cleaner**](https://github.com/filonux/Browser-Cleaner) | Cleans 14 browsers (Flatpak and Snap too) with six cleaning types, from quick to deep. Always keeps your bookmarks, passwords, and extensions, and calculates the space it will free before asking you to confirm. |
| [<img src="./assets/icons/vpn-netguard.svg" width="28" height="28" alt=""><br>**VPN NetGuard**](https://github.com/filonux/VPN-NetGuard) | Kill switch that cuts traffic if the VPN fails, even at boot, and reconnects on its own (zombie Wire&shy;Guard tunnels included). Random&shy;izes your MAC on every network, coexists with other VPNs' kill switches, and runs from a panel, a terminal, or a headless server; set up in 1 click. |

### <img src="./assets/icons/software-files.svg" width="22" height="22" align="absmiddle" alt=""> Software & file management

| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Tool&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | What it does |
|:---:|:---|
| [<img src="./assets/icons/mintapp-remover.png" width="28" height="28" alt=""><br>**MintApp_Remover**](https://github.com/filonux/MintApp_Remover) | Uninstalls programs — pre&shy;installed, Flatpak, and Snap included — after showing the package manager's real plan and warning if it would drag along meta-packages. Also cleans orphaned depen&shy;dencies, caches, logs, and traces of use. Works with apt, dnf, pacman, and zypper. |
| [<img src="./assets/icons/renombrador.png" width="28" height="28" alt=""><br>**Renombrador**](https://github.com/filonux/Renombrador) | Batch-renames files and folders from the terminal or Nemo's right-click menu. Chains methods with a preview, uses templates (16 ready to import, with each file's own date and time), and undoes any of the last 20 batches; never overwrites unless you ask. |

### <img src="./assets/icons/development.svg" width="22" height="22" align="absmiddle" alt=""> Development

| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Tool&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | What it does |
|:---:|:---|
| [<img src="./assets/icons/linuxmint-scripter.png" width="28" height="28" alt=""> <img src="./assets/icons/linux-scripter.png" width="28" height="28" alt=""><br>**LinuxMint-Scripter**](https://github.com/filonux/LinuxMint-Scripter) | Single-file web app to generate and audit Bash or Python scripts with AI — your own API key, no middleman server. |
| [<img src="./assets/icons/devlog.svg" width="28" height="28" alt=""><br>**Dev Log**](https://github.com/filonux/Bitacora-Dev) | Records the why behind every change — versions, decisions, notes, pending tasks, and reverts that keep history — in a single local HTML file, nothing to install. An optional AI, local or cloud, analyzes the history and operates the whole app; an agent can control it through its API. |

### <img src="./assets/icons/automation.svg" width="22" height="22" align="absmiddle" alt=""> Automation & integration

| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Tool&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | What it does |
|:---:|:---|
| [<img src="./assets/icons/scriptya.png" width="28" height="28" alt=""><br>**Scriptya**](https://github.com/filonux/Scriptya) | Turns any script into an app with its own icon and integration into the Cinnamon menu or desktop. |
| [<img src="./assets/icons/mi-lanzador.svg" width="28" height="28" alt=""><br>**Mi-Lanzador**](https://github.com/filonux/Mi-Lanzador) | Chains steps that open programs, web pages, or commands, arrange windows, and simulate clicks and keys — like an Auto&shy;Hotkey macro. Each action is a shortcut that runs it with one click, without opening the window. Lets you test each step before saving it and writes its data atomically. |

## `$ cat stack.txt`

<p align="center">
  <img src="https://img.shields.io/badge/-Bash-4EAA25?style=flat-square&amp;logo=gnubash&amp;logoColor=white" alt="Bash">
  <img src="https://img.shields.io/badge/-Python-3776AB?style=flat-square&amp;logo=python&amp;logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/-HTML5-E34F26?style=flat-square&amp;logo=html5&amp;logoColor=white" alt="HTML5">
  <img src="https://img.shields.io/badge/-CSS3-1572B6?style=flat-square&amp;logo=css&amp;logoColor=white" alt="CSS3">
  <img src="https://img.shields.io/badge/-JavaScript-F7DF1E?style=flat-square&amp;logo=javascript&amp;logoColor=black" alt="JavaScript">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/-Linux-FCC624?style=flat-square&amp;logo=linux&amp;logoColor=black" alt="Linux">
  <img src="https://img.shields.io/badge/-Linux%20Mint-87CF3E?style=flat-square&amp;logo=linuxmint&amp;logoColor=white" alt="Linux Mint">
  <img src="https://img.shields.io/badge/-GTK%20%2F%20Zenity-4A86CF?style=flat-square&amp;logo=gnome&amp;logoColor=white" alt="GTK/Zenity">
  <img src="https://img.shields.io/badge/-Git-F05032?style=flat-square&amp;logo=git&amp;logoColor=white" alt="Git">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/-LLMs-7C3AED?style=flat-square" alt="LLMs">
  <img src="https://img.shields.io/badge/-AI%20Agents-7C3AED?style=flat-square" alt="AI Agents">
  <img src="https://img.shields.io/badge/-MCP-7C3AED?style=flat-square&amp;logo=modelcontextprotocol&amp;logoColor=white" alt="MCP">
  <img src="https://img.shields.io/badge/-Local%20AI-7C3AED?style=flat-square" alt="Local AI">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/-Automation-E3B341?style=flat-square" alt="Automation">
  <img src="https://img.shields.io/badge/-Architecture%20Design-7EE787?style=flat-square" alt="Architecture Design">
</p>

## `$ ./stats.sh`

<p align="center">
  <img src="https://github-stats-extended.vercel.app/api?username=filonux&amp;show_icons=true&amp;hide_border=true&amp;bg_color=0D1117&amp;title_color=7EE787&amp;icon_color=E3B341&amp;text_color=C9D1D9" alt="filonux's GitHub stats">
  <img src="https://github-stats-extended.vercel.app/api/top-langs/?username=filonux&amp;layout=compact&amp;hide_border=true&amp;bg_color=0D1117&amp;title_color=7EE787&amp;text_color=C9D1D9" alt="filonux's most used languages">
</p>

<!-- donate:start -->
## `$ ./donate.sh`

<p align="center"><img src="./assets/donate-card-en.svg" width="480" alt="My tools are free. If they save you time, you can support them — it&#x27;s voluntary and nothing is expected in return. Support the projects in 4 ways: 1. By giving a star on GitHub. 2. By sharing the tool. 3. By teaching 1 person how to use Linux. 4. By donating directly to a project you like, or simply to support my work."></p>

<div align="center">

<details>
<summary><h2><code>&ensp;<strong>Support my work</strong>&ensp;</code>&ensp;<code>[BTC]</code> <code>[USDT]</code></h2><br><sub>Click to show the addresses and QR codes</sub></summary>

<br>

<!-- donate:btc -->
`[BTC]` **Bitcoin** · Bitcoin network<br><sub>Send only BTC on the Bitcoin network.</sub>

```
bc1qz8ryn3ag46hjg2yl7np57n2eqvk90ftv0smfue
```

<p align="center"><img src="./assets/qr/btc.svg" alt="Bitcoin QR code"></p>

<br>

<!-- donate:usdt -->
`[USDT]` **Tether** · Ethereum network (ERC-20)<br><sub>Send only USDT on the Ethereum network (ERC-20); other networks could lose the funds.</sub>

```
0x7fc5FB3e9Bcd0775317CD140bB50ad5CDBedA1D0
```

<p align="center"><img src="./assets/qr/usdt.svg" alt="Tether QR code"></p>

<br>

<sub>Donations are voluntary and non-refundable.<br>Want it to go to a specific project? Email `filonux@proton.me` with the project name and the transaction hash (optional).</sub>

</details>

</div>
<!-- donate:end -->

## `$ ./contact.sh`

Open to roles like `AI Product Engineer`, `Founding AI Engineer`, and similar — tech's social impact, product building, or human-AI interaction — plus collabs.

Beyond these titles, I'm open to **any role that involves solving problems with technology**.

**I'm looking for allies for my future startup** in privacy, security, AI, automation, and tools. If you understand my work and the ideas behind my projects, write to me by email or Session: one-on-one, no CVs, no forms, we just talk.

`AI Tools` · `Local AI` · `MCP` · `Automation`

<a href="mailto:filonux@proton.me"><img src="./assets/email.svg" width="222" height="44" alt="filonux@proton.me"></a>&ensp;&ensp;<a href="./JOIN.md"><img src="./assets/join-en.svg" width="170" height="44" alt="Join: the why"></a>

**Session** — end-to-end encrypted messenger, no phone number:

```
05a6d7103c5f6214527ca7538c4b5d3f878651112afac165a992775c360fcbf353
```

```
filonux@nix:~$ _
```
