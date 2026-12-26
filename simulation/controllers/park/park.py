"""Two fixed sensors, identical passes in three weather presets."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import base64
import io
import json
import os
from pathlib import Path
import threading
import time
import traceback

from controller import Supervisor
from PIL import Image, ImageStat

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "temp" / "park"
PAGE = ROOT / "dashboard" / "park" / "index.html"
FPS = 20
FRAMES = 8 * FPS
WEATHER = {
    "day": ([0.46, 0.75, 0.96], [1, 0.96, 0.87], 2.4, [0.45, 0.4, -1], 0),
    "gold": ([0.98, 0.57, 0.37], [1, 0.53, 0.22], 2.1, [-1, 0.35, -0.45], 0),
    "fog": ([0.75, 0.81, 0.84], [0.78, 0.89, 1], 1.2, [0.4, 0.6, -1], 32),
}
snapshot = {}
requested = "day"


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        route = self.path.split("?")[0]
        if route == "/":
            mime, data = "text/html; charset=utf-8", PAGE.read_bytes()
        elif route == "/pair" and snapshot:
            pair = snapshot
            status = json.loads(pair["/status"][1])
            for name in ("camera", "overview"):
                status[name] = base64.b64encode(pair["/" + name][1]).decode("ascii")
            mime, data = "application/json", json.dumps(status).encode()
        elif route in snapshot:
            mime, data = snapshot[route]
        else:
            return self.send_error(404)
        self.send_response(200)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self):
        global requested
        if self.headers.get("Origin") != "http://127.0.0.1:8765" or self.path[1:] not in WEATHER:
            return self.send_error(403)
        requested = self.path[1:]
        self.send_response(204)
        self.end_headers()

    def log_message(self, *args):
        pass


def weather(robot, name):
    sky, color, intensity, direction, visibility = WEATHER[name]
    sun = robot.getFromDef("SUN")
    sun.getField("intensity").setSFFloat(intensity)
    sun.getField("color").setSFColor(color)
    sun.getField("direction").setSFVec3f(direction)
    robot.getFromDef("SKY").getField("skyColor").setMFColor(0, sky)
    fog = robot.getFromDef("HAZE")
    fog.getField("color").setSFColor(sky)
    fog.getField("visibilityRange").setSFFloat(float(visibility))


def simulate(robot, record):
    global snapshot
    period = 1000 // FPS
    assert period % int(robot.getBasicTimeStep()) == 0
    cams = {k: robot.getDevice(k) for k in ("camera", "overview")}
    for cam in cams.values():
        cam.enable(period)
    bus, car = [robot.getFromDef(k).getField("translation") for k in ("BUS", "CAR")]
    current = None
    n = 0
    stop = OUT / "stop"
    if not record:
        OUT.mkdir(parents=True, exist_ok=True)
        stop.unlink(missing_ok=True)
    start = time.monotonic()
    while not record or n < FRAMES * len(WEATHER):
        if not record and n % FPS == 0 and stop.exists():
            stop.unlink()
            server.shutdown()
            robot.simulationQuit(0)
            return
        preset = list(WEATHER)[n // FRAMES] if record else requested
        if current != preset:
            weather(robot, preset)
            current = preset
            if record:
                (OUT / current).mkdir(parents=True, exist_ok=True)
            print("Park", preset, flush=True)
        frame = n % FRAMES
        phase = frame / FRAMES
        bus.setSFVec3f([-6.5 + 13 * phase, 0, 0])
        car.setSFVec3f([-11 + 22 * phase, 1.5, 0])
        if robot.step(period) == -1:
            return
        packet = {}
        for name, cam in cams.items():
            image = Image.frombytes("RGB", (640, 360), cam.getImage(), "raw", "BGRX")
            if record:
                image.save(OUT / current / f"{name}-{frame:03}.jpg", quality=94)
            else:
                if name == "camera":
                    brightness = ImageStat.Stat(image.convert("L")).mean[0]
                buf = io.BytesIO()
                image.save(buf, "JPEG", quality=85)
                packet["/" + name] = ("image/jpeg", buf.getvalue())
        n += 1
        if not record:
            status = dict(
                weather=current, frame=frame, sequence=n - 1,
                simulation_ms=round(robot.getTime() * 1000),
                brightness=round(brightness, 2),
                fps=round(n / (time.monotonic() - start), 1),
            )
            packet["/status"] = ("application/json", json.dumps(status).encode())
            snapshot = packet


if __name__ == "__main__":
    robot = Supervisor()
    record = os.environ.get("PANOPTES_RUN") == "record"
    try:
        if not record:
            server = ThreadingHTTPServer(("127.0.0.1", 8765), Handler)
            threading.Thread(target=server.serve_forever, daemon=True).start()
            print("Panoptes http://127.0.0.1:8765/", flush=True)
        simulate(robot, record)
    except Exception:
        traceback.print_exc()
        robot.simulationQuit(1)
    else:
        if record:
            robot.simulationQuit(0)
