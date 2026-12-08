#!/usr/bin/env python3
import json
from http.server import SimpleHTTPRequestHandler, HTTPServer
from pathlib import Path
from scanner import scan_and_consolidate, HOME

class DashboardHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/api/scan":
            results = scan_and_consolidate([HOME], mode="symlink")
            payload = {
                "application": [str(p) for p in results["application"]],
                "extension": [str(p) for p in results["extension"]],
            }
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(payload).encode())
        else:
            super().do_GET()

if __name__ == "__main__":
    port = 8080
    print(f"WYSIWYG Dashboard live at http://localhost:{port}")
    HTTPServer(("127.0.0.1", port), DashboardHandler).serve_forever()
