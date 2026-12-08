# RKM File Monitor & Project Consolidator

A lightweight Linux CLI utility that scans local directories to distinguish standalone **Applications** from browser/editor **Extensions**, consolidating them into a unified workspace (`~/Mjunior/Projects`).

## Features
- **Automatic Classification:** Detects Chrome/Browser (`manifest.json`), VS Code (`package.json`), and GNOME (`metadata.json`) extensions separately from Python, Node.js, and web applications.
- **Non-Destructive Consolidation:** Uses symbolic links to organize scattered projects without breaking existing paths or Git histories.
- **FHS Ready:** Designed to integrate cleanly into custom Linux Filesystem Hierarchy Standard (`usr/local/bin`) setups.

## Usage
```bash
chmod +x scanner.py
./scanner.py
```
