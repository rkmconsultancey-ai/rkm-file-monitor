# RKM File Monitor & Project Consolidator

A lightweight Linux CLI utility and web-based **WYSIWYG Control Center** that scans local directories to distinguish standalone **Applications** from browser/editor **Extensions**, consolidating them into a unified workspace (`~/Projects`) with scalable Grid/List views, pagination, local/GitHub browsing, live theme customization, and instant terminal launching.

---

## Features

### 1. Automatic Project Classification (`scanner.py`)
- **Extension Detection:** Automatically identifies Chrome/Browser (`manifest.json`), VS Code (`package.json` with `engines.vscode`), and GNOME (`metadata.json`) extensions.
- **Application Detection:** Classifies Python, Node.js, Go, Rust, Docker, and standalone web/shell projects separately from extensions.
- **Non-Destructive Consolidation:** Uses symbolic links inside `~/Projects/_discovered_apps` and `~/Projects/_discovered_extensions` without moving files or breaking existing Git histories.
- **Linux FHS Ready:** Integrates directly into standard Filesystem Hierarchy Standard paths (`/usr/local/bin/rkm-scan`).

### 2. Scalable WYSIWYG Control Center (`index.html` & `dashboard_server.py`)
- **Grid & Compact List Views:** Switch between **`⊞ Grid`** cards and a high-density **`☰ List`** table view with one click (`localStorage` persisted) to manage dozens of projects without screen congestion.
- **Pagination & Live Filtering:** Filter by **All Projects**, **Applications**, or **Extensions**, search visible items in real time, and paginate results (`12 / page`, `25 / page`, or `Show All`).
- **Live Inline Editing:** Click any dashboard header, project title, or description note on screen to edit directly with real-time saving to `projects_meta.json`.
- **Card Quick-Action Buttons:** Every project item features **`📋 Copy Path`** to copy its directory path to the clipboard and **`💻 Open Terminal`** to spawn a Linux terminal directly inside that folder.
- **Theme & Palette Settings Drawer:** Slide out **`⚙ Theme & Palette Settings`** from the sidebar to switch between 4 preset palettes (*Midnight Slate*, *RKM Deep Teal*, *Obsidian Gold*, *Clean Daylight*) or customize individual hex colors live.
- **One-Click Classification Toggle & Export:** Click any `APPLICATION` or `EXTENSION` badge to reclassify it, export your inventory to **CSV**, or download a standalone **HTML Snapshot**.

### 3. Integrated Project Browser (`browser.html` & `browser.js`)
- **Local Linux Filesystem Search:** Search local folders by keyword and link them as an **Application** (`+ App`) or **Extension** (`+ Ext`) in one click.
- **GitHub Repository Search & Clone:** Powered by the GitHub CLI (`gh`), browse your public and private repositories and click **`⬇ Clone & Add`** to clone them straight into `~/Projects/` and register them on your dashboard.

---

## Project Structure

```text
~/Projects/rkm-file-monitor/
├── scanner.py             # Core CLI directory scanner & symlink consolidator
├── dashboard_server.py    # Local Python HTTP server, terminal launcher & REST API (port 8080)
├── index.html             # WYSIWYG Control Center, Grid/List views, pagination & Theme Settings
├── browser.html           # Local & GitHub Project Browser UI
├── browser.js             # Search, symlink, and GitHub clone logic
├── CHANGELOG.md           # Version history (v1.0.0 – v1.3.0)
├── LICENSE                # MIT License
└── README.md              # Project documentation
```

---

## Quick Start

### Launch the WYSIWYG Dashboard & Project Browser
```bash
python3 ~/Projects/rkm-file-monitor/dashboard_server.py
```
- **Main Dashboard:** `http://localhost:8080`
- **Project Browser:** `http://localhost:8080/browser.html`

*(Tip: Launch the server and open your browser in one step with `python3 ~/Projects/rkm-file-monitor/dashboard_server.py & xdg-open http://localhost:8080`.)*

### Run the CLI Scanner Directly
```bash
chmod +x ~/Projects/rkm-file-monitor/scanner.py
~/Projects/rkm-file-monitor/scanner.py
```

---

## Requirements
- **Python 3.10+** (uses standard library only—no external `pip` dependencies required)
- **Git & GitHub CLI (`gh`)** authenticated via SSH or HTTPS for cloning repositories in the Project Browser
