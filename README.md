<p align="right"><sub><a href="./README.es.md">ES</a> · <strong>EN</strong></sub></p>

<p align="center">
  <img src="./assets/banner2.svg" width="480" alt="FILONUX TOOLS">
</p>

<h3 align="center">Philosopher of Technology, Systems Architect &amp; Builder</h3>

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

<table>
<tr><td>
<a href="https://github.com/filonux/Autostart_Manager"><img src="./assets/icons/autostart-manager.png" width="28" height="28" align="absmiddle" alt=""> <strong>Autostart_Manager</strong></a><br>
One searchable panel to enable or disable, in batches, everything that starts on its own — apps, systemd services, and cron jobs. Critical items need a separate confirmation, system entries are never rewritten, and it runs on any Linux desktop, installed without root.
</td></tr>
<tr><td>
<a href="https://github.com/filonux/Mint-Doctor"><img src="./assets/icons/mint-doctor.png" width="28" height="28" align="absmiddle" alt=""> <strong>Mint-Doctor</strong></a><br>
Diagnoses and fixes the documented problems of Linux Mint 22.3 — GPG keys, NVIDIA driver, piled-up kernels, Timeshift with no real snapshots... By default it explains each finding and asks before acting; it also offers a dry-run mode that changes nothing and an unattended mode suited to scheduled tasks.
</td></tr>
</table>

### <img src="./assets/icons/customization.svg" width="22" height="22" align="absmiddle" alt=""> Customization & multimedia

<table>
<tr><td>
<a href="https://github.com/filonux/Color-Mint"><img src="./assets/icons/color-mint.png" width="28" height="28" align="absmiddle" alt=""> <strong>Color-Mint</strong></a><br>
Customizes Cinnamon — themes, panel, desktop, terminal, and fonts — from a single window, with an automatic backup before every Apply. Carries your accent color to any theme and to libadwaita apps, fetches themes from Cinnamon Spices, and shares presets as plain text.
</td></tr>
<tr><td>
<a href="https://github.com/filonux/PhoneCam"><img src="./assets/icons/phonecam.png" width="28" height="28" align="absmiddle" alt=""> <strong>PhoneCam</strong></a><br>
Use your Android phone's camera and mic as a webcam and microphone on Linux over USB: 100% local, nothing to install on the phone. It detects the phone on connect (with a tray icon), manages its screen over ADB, and downloads scrcpy verified with SHA-256.
</td></tr>
</table>

### <img src="./assets/icons/backups.svg" width="22" height="22" align="absmiddle" alt=""> Backups & configuration

<table>
<tr><td>
<a href="https://github.com/filonux/Mint-Setup"><img src="./assets/icons/mint-setup.png" width="28" height="28" align="absmiddle" alt=""> <strong>Mint-Setup</strong></a><br>
Saves your Cinnamon and app setup — panels, themes, Wi-Fi, Docker, LUKS headers... — in 20 modules you pick one by one, compares it with your system, and restores it on a fresh install, keeping a recovery copy for files and LUKS headers.
</td></tr>
<tr><td>
<a href="https://github.com/filonux/Simple-Backup"><img src="./assets/icons/simple-backup.png" width="28" height="28" align="absmiddle" alt=""> <strong>Simple-Backup</strong></a><br>
Incremental rsync backups of your folders to an external drive: real files you can open on any PC. Never deletes by accident, warns about typical mistakes, and adapts to FAT32, exFAT, and NTFS. Schedules backups with cron and adds Timeshift snapshots.
</td></tr>
</table>

### <img src="./assets/icons/security.svg" width="22" height="22" align="absmiddle" alt=""> Security & privacy

<table>
<tr><td>
<a href="https://github.com/filonux/Enkripta"><img src="./assets/icons/enkripta.svg" width="28" height="28" align="absmiddle" alt=""> <strong>Enkripta</strong></a><br>
Encrypts folders and files with AES-256, built into Nemo and the desktop (double-click, right-click). Each vault accepts several independent passwords you can add, change, or remove without re-encrypting the data, and tampered vaults are rejected.
</td></tr>
<tr><td>
<a href="https://github.com/filonux/Browser-Cleaner"><img src="./assets/icons/browser-cleaner.png" width="28" height="28" align="absmiddle" alt=""> <strong>Browser-Cleaner</strong></a><br>
Cleans 14 browsers (Flatpak and Snap too) with six cleaning types, from quick to deep. Always keeps your bookmarks, passwords, and extensions, and calculates the space it will free before asking you to confirm.
</td></tr>
<tr><td>
<a href="https://github.com/filonux/VPN-NetGuard"><img src="./assets/icons/vpn-netguard.svg" width="28" height="28" align="absmiddle" alt=""> <strong>VPN NetGuard</strong></a><br>
Kill switch that cuts traffic if the VPN fails, even at boot, and reconnects on its own (zombie WireGuard tunnels included). Randomizes your MAC on every network, coexists with other VPNs' kill switches, and runs from a panel, a terminal, or a headless server; set up in 1 click.
</td></tr>
</table>

### <img src="./assets/icons/software-files.svg" width="22" height="22" align="absmiddle" alt=""> Software & file management

<table>
<tr><td>
<a href="https://github.com/filonux/MintApp_Remover"><img src="./assets/icons/mintapp-remover.png" width="28" height="28" align="absmiddle" alt=""> <strong>MintApp_Remover</strong></a><br>
Uninstalls programs — preinstalled, Flatpak, and Snap included — after showing the package manager's real plan and warning if it would drag along meta-packages. Also cleans orphaned dependencies, caches, logs, and traces of use. Works with apt, dnf, pacman, and zypper.
</td></tr>
<tr><td>
<a href="https://github.com/filonux/Renombrador"><img src="./assets/icons/renombrador.png" width="28" height="28" align="absmiddle" alt=""> <strong>Renombrador</strong></a><br>
Batch-renames files and folders from the terminal or Nemo's right-click menu. Chains methods with a preview, uses templates (16 ready to import, with each file's own date and time), and undoes any of the last 20 batches; never overwrites unless you ask.
</td></tr>
</table>

### <img src="./assets/icons/development.svg" width="22" height="22" align="absmiddle" alt=""> Development

<table>
<tr><td>
<a href="https://github.com/filonux/LinuxMint-Scripter"><img src="./assets/icons/linuxmint-scripter.png" width="28" height="28" align="absmiddle" alt=""> <img src="./assets/icons/linux-scripter.png" width="28" height="28" align="absmiddle" alt=""> <strong>LinuxMint-Scripter</strong></a><br>
AI script workshop in a single HTML file, for Linux Mint and other distros: write, audit, explain, and deploy in 13 languages plus HTML, with a local model or your own API key, and never runs your scripts. Comes with an agentic plan, skills, workflows, and agent control. Teams up with Dev Log, which holds each project's memory, and with Scriptya, which installs and launches what you write.
</td></tr>
<tr><td>
<a href="https://github.com/filonux/Bitacora-Dev"><img src="./assets/icons/devlog.svg" width="28" height="28" align="absmiddle" alt=""> <strong>Dev Log</strong></a><br>
Records the why behind every change — versions, decisions, notes, pending tasks, and reverts that keep history — in a single local HTML file, nothing to install. An optional AI, local or cloud, analyzes the history and operates the whole app; an agent can control it through its API.
</td></tr>
</table>

### <img src="./assets/icons/automation.svg" width="22" height="22" align="absmiddle" alt=""> Automation & integration

<table>
<tr><td>
<a href="https://github.com/filonux/Scriptya"><img src="./assets/icons/scriptya.png" width="28" height="28" align="absmiddle" alt=""> <strong>Scriptya</strong></a><br>
Menu and launcher for your scripts: keeps your folder structure, finds and runs them, and turns any of them into an app with its own icon in the Cinnamon menu or on the desktop. Supports 21 languages, from Bash and Python to Rust, C++, and Java; integrates with Nemo and is ready for AI agents. Receives your scripts from LinuxMint Scripter and turns both it and Dev Log into apps.
</td></tr>
<tr><td>
<a href="https://github.com/filonux/Mi-Lanzador"><img src="./assets/icons/mi-lanzador.svg" width="28" height="28" align="absmiddle" alt=""> <strong>Mi-Lanzador</strong></a><br>
Chains steps that open programs, web pages, or commands, arrange windows, and simulate clicks and keys — like an AutoHotkey macro. Each action is a shortcut that runs it with one click, without opening the window. Lets you test each step before saving it and writes its data atomically.
</td></tr>
</table>

<p align="center">
  <img src="./assets/soon-en.svg" width="480" alt="More tools coming soon...">
</p>

## `$ cat stack.txt`

<p align="center">
  <img src="https://img.shields.io/badge/-Bash-4EAA25?style=flat-square&amp;logo=gnubash&amp;logoColor=white" alt="Bash">
  <img src="https://img.shields.io/badge/-Python-3776AB?style=flat-square&amp;logo=python&amp;logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/-JavaScript-F7DF1E?style=flat-square&amp;logo=javascript&amp;logoColor=black" alt="JavaScript">
  <img src="https://img.shields.io/badge/-TypeScript-3178C6?style=flat-square&amp;logo=typescript&amp;logoColor=white" alt="TypeScript">
  <img src="https://img.shields.io/badge/-HTML5-E34F26?style=flat-square&amp;logo=html5&amp;logoColor=white" alt="HTML5">
  <img src="https://img.shields.io/badge/-CSS3-1572B6?style=flat-square&amp;logo=css&amp;logoColor=white" alt="CSS3">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/-Go-00ADD8?style=flat-square&amp;logo=go&amp;logoColor=white" alt="Go">
  <img src="https://img.shields.io/badge/-Rust-B7410E?style=flat-square&amp;logo=rust&amp;logoColor=white" alt="Rust">
  <img src="https://img.shields.io/badge/-C-A8B9CC?style=flat-square&amp;logo=c&amp;logoColor=black" alt="C">
  <img src="https://img.shields.io/badge/-C%2B%2B-00599C?style=flat-square&amp;logo=cplusplus&amp;logoColor=white" alt="C++">
  <img src="https://img.shields.io/badge/-Java-ED8B00?style=flat-square&amp;logo=openjdk&amp;logoColor=white" alt="Java">
  <img src="https://img.shields.io/badge/-PHP-777BB4?style=flat-square&amp;logo=php&amp;logoColor=white" alt="PHP">
  <img src="https://img.shields.io/badge/-Perl-0073A1?style=flat-square&amp;logo=perl&amp;logoColor=white" alt="Perl">
  <img src="https://img.shields.io/badge/-Ruby-CC342D?style=flat-square&amp;logo=ruby&amp;logoColor=white" alt="Ruby">
  <img src="https://img.shields.io/badge/-Lua-000080?style=flat-square&amp;logo=lua&amp;logoColor=white" alt="Lua">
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
  <img src="./assets/stats-en.svg" width="480" alt="filonux's GitHub stats">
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
