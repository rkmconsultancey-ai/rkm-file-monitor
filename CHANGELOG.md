# Changelog — RKM File Monitor

## [v1.3.0] - 2026-12-08
### Added
- **Scalable Grid & Compact List Views:** Added a `⊞ Grid` / `☰ List` layout toggle (`localStorage` persisted) to compress project cards into high-density single-line rows for large project inventories.
- **Pagination Controls:** Added a page-size selector (`12 / page`, `25 / page`, `Show All`) and `← Prev` / `Next →` navigation footer below the project grid.
- **Category Filter Pills & Live Search:** Added instant filter pills (`All Projects`, `Applications`, `Extensions`) and a real-time project filter bar above the workspace grid.

## [v1.2.0] - 2026-12-08
### Added
- **Project Card Quick-Action Buttons:** Added `📋 Copy Path` (one-click clipboard copy) and `💻 Open Terminal` (`/api/open-terminal` endpoint to launch a Linux terminal directly inside the project directory) to every card.
- **Theme & Palette Settings Drawer:** Added a slide-out right-hand drawer (`⚙ Theme & Palette Settings`) with 4 preset themes (`Midnight Slate`, `RKM Deep Teal`, `Obsidian Gold`, `Clean Daylight`), live hex color pickers, and `localStorage` persistence.

## [v1.1.0] - 2026-12-08
### Added
- **Integrated Project Browser (`browser.html` & `browser.js`):** Search local Linux directories and GitHub repositories (`gh` CLI), then link or `git clone` projects directly into `~/Projects`.
- **Documentation & Licensing:** Added comprehensive `README.md` and MIT `LICENSE`.

## [v1.0.0] - 2026-12-08
### Added
- **CLI Scanner (`scanner.py`):** Scans Linux directories to classify Applications vs. Extensions and symlinks them into `_discovered_apps` and `_discovered_extensions`.
- **FHS Integration:** Linked `rkm-scan` into `/usr/local/bin/rkm-scan`.
- **WYSIWYG Control Center (`index.html` & `dashboard_server.py`):** Browser UI with inline editing, type toggling, CSV/HTML export, and persistent `projects_meta.json` storage.
