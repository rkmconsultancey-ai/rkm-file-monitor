#!/usr/bin/env python3
import os
import json
import shutil
import subprocess
from urllib.parse import urlparse, parse_qs
from http.server import SimpleHTTPRequestHandler, HTTPServer
from pathlib import Path
from scanner import scan_and_consolidate, classify_project, HOME, TARGET_BASE, APPS_DIR, EXTS_DIR, IGNORE_DIRS

BASE_DIR = Path(__file__).parent.resolve()
META_FILE = BASE_DIR / "projects_meta.json"

class DashboardHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(BASE_DIR), **kwargs)

    def do_GET(self):
        parsed = urlparse(self.path)
        qs = parse_qs(parsed.query)

        if parsed.path == "/browser":
            self.path = "/browser.html"
            return super().do_GET()

        if parsed.path == "/api/scan":
            results = scan_and_consolidate([HOME], mode="symlink")
            self.send_json({
                "application": [str(p) for p in results["application"]],
                "extension": [str(p) for p in results["extension"]],
            })

        elif parsed.path == "/api/meta":
            if META_FILE.exists():
                self.send_json(json.loads(META_FILE.read_text()))
            else:
                self.send_json({"header": {}, "items": {}})

        elif parsed.path == "/api/search/local":
            query = qs.get("q", [""])[0].strip().lower()
            matches = []
            for current_root, dirs, _ in os.walk(HOME):
                dirs[:] = [d for d in dirs if d not in IGNORE_DIRS and not d.startswith(".")]
                p = Path(current_root)
                if p in {HOME, TARGET_BASE}:
                    continue
                if not query or query in p.name.lower() or query in str(p).lower():
                    matches.append({"name": p.name, "path": str(p), "type": classify_project(p) or "folder"})
                    if len(matches) >= 50:
                        break
            self.send_json({"results": matches})

        elif parsed.path == "/api/search/github":
            query = qs.get("q", [""])[0].strip().lower()
            try:
                cmd = ["gh", "repo", "list", "--limit", "50", "--json", "name,description,url,sshUrl,isPrivate"]
                repos = json.loads(subprocess.check_output(cmd, text=True, stderr=subprocess.STDOUT))
                if query:
                    repos = [r for r in repos if query in r["name"].lower() or query in (r.get("description") or "").lower()]
                self.send_json({"results": repos})
            except Exception as e:
                self.send_json({"results": [], "error": str(e)})
        else:
            super().do_GET()

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(length).decode("utf-8") or "{}")

        if self.path == "/api/meta":
            META_FILE.write_text(json.dumps(body, indent=2))
            self.send_json({"status": "saved"})

        elif self.path == "/api/open-terminal":
            target = Path(body.get("path", "")).resolve()
            if not target.exists():
                self.send_json({"status": "error", "message": "Directory not found"})
                return
            launched = False
            for term, args in [
                ("x-terminal-emulator", []),
                ("gnome-terminal", ["--working-directory", str(target)]),
                ("xfce4-terminal", ["--working-directory", str(target)]),
                ("konsole", ["--workdir", str(target)]),
                ("xterm", []),
            ]:
                if shutil.which(term):
                    subprocess.Popen([term, *args], cwd=str(target), start_new_session=True)
                    launched = True
                    break
            if launched:
                self.send_json({"status": "opened", "path": str(target)})
            else:
                self.send_json({"status": "error", "message": "No Linux terminal emulator found"})

        elif self.path == "/api/add/local":
            src = Path(body.get("path", ""))
            kind = body.get("type", "application")
            if src.exists():
                dest_dir = EXTS_DIR if kind == "extension" else APPS_DIR
                dest_dir.mkdir(parents=True, exist_ok=True)
                dest = dest_dir / src.name
                if not dest.exists() and not dest.is_symlink():
                    dest.symlink_to(src)
            self.send_json({"status": "added"})

        elif self.path == "/api/add/github":
            clone_url = body.get("sshUrl") or body.get("url")
            name = body.get("name", "").strip()
            dest = TARGET_BASE / name
            if dest.exists():
                self.send_json({"status": "exists", "message": f"{name} already exists in ~/Mjunior/Projects"})
                return
            try:
                subprocess.check_output(["git", "clone", clone_url, str(dest)], stderr=subprocess.STDOUT, text=True)
                kind = classify_project(dest) or "application"
                link_parent = EXTS_DIR if kind == "extension" else APPS_DIR
                link_parent.mkdir(parents=True, exist_ok=True)
                link_path = link_parent / name
                if not link_path.exists() and not link_path.is_symlink():
                    link_path.symlink_to(dest)
                self.send_json({"status": "cloned", "message": f"Cloned & added {name} ({kind})"})
            except subprocess.CalledProcessError as e:
                self.send_json({"status": "error", "message": e.output})
        else:
            self.send_response(404)
            self.end_headers()

    def send_json(self, data):
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data, indent=2).encode())

if __name__ == "__main__":
    print("Dashboard: http://localhost:8080 | Browser: http://localhost:8080/browser.html")
    HTTPServer(("127.0.0.1", 8080), DashboardHandler).serve_forever()
