"""Local, read-only viewer for tasks started by tools/opus.ps1."""
import ctypes
import json
import os
import re
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNS = ROOT / "temp/opus"
HOST = "127.0.0.1"
PORT = 8766


def alive(pid):
    if os.name == "nt":
        api = ctypes.WinDLL("kernel32", use_last_error=True)
        api.OpenProcess.restype = ctypes.c_void_p
        handle = api.OpenProcess(0x100000, False, pid)
        if not handle:
            return ctypes.get_last_error() == 5
        try:
            return api.WaitForSingleObject(ctypes.c_void_p(handle), 0) == 258
        finally:
            api.CloseHandle(ctypes.c_void_p(handle))
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False


def tasks():
    rows = []
    for path in RUNS.glob("*/*/status.json"):
        try:
            if not path.resolve().is_relative_to(RUNS.resolve()):
                continue
            data = json.loads(path.read_text(encoding="utf-8-sig"))
            state = data["State"]
            if state == "Running" and not alive(int(data["Launcher"])):
                state = "Interrupted"
            end = data.get("Finished")
            if state == "Completed" and not end:
                end = datetime.fromtimestamp((path.parent / "result.txt").stat().st_mtime,
                                             timezone.utc).isoformat()
            rows.append(dict(id=path.parent.parent.name + "/" + path.parent.name,
                             task=data["Task"], effort=data["Effort"], state=state,
                             start=data["Started"], end=end))
        except (OSError, ValueError, KeyError, TypeError):
            continue
    return sorted(rows, key=lambda r: r["start"], reverse=True)


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.headers.get("Host") not in (f"{HOST}:{PORT}", f"localhost:{PORT}"):
            return self.send_error(403)
        if self.headers.get("Sec-Fetch-Site") == "cross-site" and self.path != "/":
            return self.send_error(403)
        mime = "application/json"
        if self.path == "/":
            mime = "text/html"
            body = (ROOT / "dashboard/agents/index.html").read_bytes()
        elif self.path == "/tasks":
            body = json.dumps(tasks()).encode()
        elif re.fullmatch(r"/details/[0-9a-f]{32}/[a-zA-Z0-9_-]+", self.path):
            key = self.path[len("/details/"):]
            if key not in {r["id"] for r in tasks()}:
                return self.send_error(404)
            previews = {}
            for label, name in (("brief", "prompt.txt"), ("result", "result.txt")):
                file = RUNS / key / name
                if file.is_file() and file.resolve().parent == file.parent:
                    with file.open(encoding="utf-8-sig", errors="replace") as stream:
                        previews[label] = stream.read(4000)
            body = json.dumps(previews).encode()
        else:
            return self.send_error(404)
        self.send_response(200)
        self.send_header("Content-Type", mime + "; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Security-Policy", "default-src 'self'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; frame-ancestors 'none'; base-uri 'none'")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    with ThreadingHTTPServer((HOST, PORT), Handler) as server:
        print(f"Agent monitor at http://{HOST}:{PORT}/", flush=True)
        server.serve_forever()
