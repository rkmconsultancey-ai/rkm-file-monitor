#!/usr/bin/env python3
import os
import json
import shutil
from pathlib import Path

HOME = Path.home()
TARGET_BASE = HOME / "Mjunior" / "Projects"
APPS_DIR = TARGET_BASE / "_discovered_apps"
EXTS_DIR = TARGET_BASE / "_discovered_extensions"

IGNORE_DIRS = {
    ".git", "node_modules", "venv", ".venv", "__pycache__",
    ".cache", ".local", ".config", ".npm", ".vscode",
    "_discovered_apps", "_discovered_extensions", "rkm-file-monitor",
    "fhs_master_root"
}

def classify_project(folder: Path) -> str | None:
    try:
        files = {f.name for f in folder.iterdir() if f.is_file()}
    except PermissionError:
        return None

    if not files:
        return None

    # 1. Extensions (Chrome/Browser, GNOME, VS Code)
    if "manifest.json" in files:
        try:
            data = json.loads((folder / "manifest.json").read_text(errors="ignore"))
            if "manifest_version" in data:
                return "extension"
        except Exception:
            pass

    if "metadata.json" in files:
        try:
            data = json.loads((folder / "metadata.json").read_text(errors="ignore"))
            if "uuid" in data:
                return "extension"
        except Exception:
            pass

    if "package.json" in files:
        try:
            data = json.loads((folder / "package.json").read_text(errors="ignore"))
            if "vscode" in data.get("engines", {}):
                return "extension"
            return "application"
        except Exception:
            pass

    # 2. Applications
    app_markers = {
        "requirements.txt", "pyproject.toml", "setup.py",
        "Cargo.toml", "go.mod", "Makefile", "docker-compose.yml",
        "index.html", "app.py", "main.py", "server.js", "index.js"
    }
    if files & app_markers or any(f.endswith((".py", ".sh")) for f in files):
        return "application"

    return None

def scan_and_consolidate(search_roots: list[Path], mode: str = "symlink"):
    APPS_DIR.mkdir(parents=True, exist_ok=True)
    EXTS_DIR.mkdir(parents=True, exist_ok=True)

    found = {"application": [], "extension": []}

    for root in search_roots:
        if not root.exists():
            continue
        for current_root, dirs, _ in os.walk(root):
            dirs[:] = [d for d in dirs if d not in IGNORE_DIRS and not d.startswith(".")]
            current_path = Path(current_root)

            if current_path in {HOME, TARGET_BASE}:
                continue

            kind = classify_project(current_path)
            if kind:
                found[kind].append(current_path)
                dest_parent = APPS_DIR if kind == "application" else EXTS_DIR
                dest = dest_parent / current_path.name

                if not dest.exists() and not dest.is_symlink():
                    if mode == "symlink":
                        dest.symlink_to(current_path)
                    elif mode == "copy":
                        shutil.copytree(current_path, dest)

                dirs[:] = []

    return found

if __name__ == "__main__":
    results = scan_and_consolidate([HOME], mode="symlink")

    print(f"Found {len(results['application'])} Applications -> {APPS_DIR}")
    for p in results["application"]:
        print(f"  [APP] {p}")

    print(f"\nFound {len(results['extension'])} Extensions -> {EXTS_DIR}")
    for p in results["extension"]:
        print(f"  [EXT] {p}")
