# Changelog — RKM File Monitor

## [v1.0.0] - 2026-12-08
### Added
- **CLI Scanner (`scanner.py`):** Scans Linux directories to separate standalone Applications from browser/editor Extensions and links them into `~/Mjunior/Projects/_discovered_apps` and `_discovered_extensions`.
- **FHS Integration:** Linked `rkm-scan` into `~/fhs_master_root/usr/local/bin/rkm-scan`.
- **WYSIWYG Control Center (`index.html` & `dashboard_server.py`):** Live browser UI on `http://localhost:8080` with inline editing, type toggling, CSV/HTML export, and persistent `projects_meta.json` storage.
- **GitHub Sync:** Initialized repository at `rkmconsultancey-ai/rkm-file-monitor` with SSH authentication.
