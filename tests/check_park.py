"""Integration check against the local Webots studio server."""
import base64
import io
import json
import time
from urllib.request import Request, urlopen

from PIL import Image

base = "http://127.0.0.1:8765"
def get(route):
    with urlopen(base + route, timeout=4) as response:
        return response.read()

assert "Crossing the park" in get("/").decode()
for name in ["gold", "fog", "day"]:
    with urlopen(Request(base + "/" + name, method="POST", headers={"Origin":base}), timeout=4) as r:
        assert r.status == 204
    for _ in range(50):
        current = json.loads(get("/pair"))
        if current["weather"] == name:
            break
        time.sleep(0.1)
    assert current["weather"] == name
    assert current["sequence"] % 160 == current["frame"]
    assert 0 <= current["brightness"] <= 255
    for view in ("camera", "overview"):
        with Image.open(io.BytesIO(base64.b64decode(current.pop(view)))) as img:
            img.load()
            assert img.size == (640, 360)
            if view == "camera":
                gray = img.convert("L").resize((1, 1), Image.Resampling.BOX)
                assert abs(gray.getpixel((0, 0)) - current["brightness"]) <= 2
    print(current)

time.sleep(0.25)
later = json.loads(get("/status"))
delta = later["sequence"] - current["sequence"]
assert delta > 0
assert later["simulation_ms"] - current["simulation_ms"] == 50 * delta
