# RKM File Monitor & Project Consolidator

A lightweight Linux CLI utility and web-based **WYSIWYG Control Center** that scans local directories to distinguish standalone **Applications** from browser/editor **Extensions**, consolidating them into a unified workspace (`~/Mjunior/Projects`) with built-in local and GitHub repository browsing.

---

## Features

### 1. Automatic Project Classification (`scanner.py`)
- **Extension Detection:** Automatically identifies Chrome/Browser (`manifest.json`), VS Code (`package.json` with `engines.vscode`), and GNOME (`metadata.json`) extensions.
- **Application Detection:** Classifies Python, Node.js, Go, Rust, Docker, and standalone web/shell projects separately from extensions.
- **Non-Destructive Consolidation:** Uses symbolic links inside `~/Mjunior/Projects/_discovered_apps` and `~/Mjunior/Projects/_discovered_extensions` without moving files or breaking existing Git histories.
- **Linux FHS Ready:** Integrates directly into custom Filesystem Hierarchy Standard paths (`~/fhs_master_root/usr/local/bin/rkm-scan`).

### 2. WYSIWYG Control Center (`index.html` & `dashboard_server.py`)
- **Live Inline Editing:** Click any dashboard header, project card title, or description note on screen to edit directly with real-time saving.
- **One-Click Classification Toggle:** Click any `APPLICATION` or `EXTENSION` badge on a card to reclassify it immediately.
- **Export & Snapshots:** Export your full project inventory to **CSV** (`rkm_projects_inventory.csv`) or save a standalone **HTML Snapshot** (`rkm_dashboard_snapshot.html`).

### 3. Integrated Project Browser (`browser.html` & `browser.js`)
- **Local Linux Filesystem Search:** Search folders across your home directory and virtual drives by keyword and link them as an **Application** (`+ App`) or **Extension** (`+ Ext`) in one click.
- **GitHub Repository Search & Clone:** Powered by the GitHub CLI (`gh`), browse your public and private repositories and click **`⬇ Clone & Add`** to clone them straight into `~/Mjunior/Projects/` and register them on your dashboard.

---

## Project Structure

```text
~/Mjunior/Projects/rkm-file-monitor/
├── scanner.py             # Core CLI directory scanner & symlink consolidator
├── dashboard_server.py    # Local Python HTTP server & REST API (port 8080)
├── index.html             # WYSIWYG Control Center frontend
├── browser.html           # Local & GitHub Project Browser UI
├── browser.js             # Search, symlink, and GitHub clone logic
├── CHANGELOG.md           # Version history (v1.0.0 – v1.1.0)
└── README.md              # Project documentation
```

---

## Quick Start

### Launch the WYSIWYG Dashboard & Project Browser
```bash
python3 ~/Mjunior/Projects/rkm-file-monitor/dashboard_server.py
```
- **Main Dashboard:** `http://localhost:8080`
- **Project Browser:** `http://localhost:8080/browser.html`

*(Tip: Launch the server and open your browser in one step with `python3 ~/Mjunior/Projects/rkm-file-monitor/dashboard_server.py & xdg-open http://localhost:8080`.)*

### Run the CLI Scanner Directly
```bash
chmod +x ~/Mjunior/Projects/rkm-file-monitor/scanner.py
~/Mjunior/Projects/rkm-file-monitor/scanner.py
```

---

## Requirements
- **Python 3.10+** (uses standard library only—no external `pip` dependencies required for the scanner or server)
- **Git & GitHub CLI (`gh`)** authenticated via SSH or HTTPS for cloning repositories in the Project Browser
