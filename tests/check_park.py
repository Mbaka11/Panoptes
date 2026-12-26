"""Integration check against the local Webots studio server."""
import io
import json
import time
from urllib.request import Request, urlopen

from PIL import Image

base = "http://127.0.0.1:8765"
def get(route):
    with urlopen(base + route, timeout=4) as response:
        return response.read()

assert "Traversée du parc" in get("/").decode()
for name in ["gold", "fog", "day"]:
    with urlopen(Request(base + "/" + name, method="POST", headers={"Origin":base}), timeout=4) as r:
        assert r.status == 204
    for _ in range(50):
        current = json.loads(get("/status"))
        if current["weather"] == name:
            break
        time.sleep(0.1)
    assert current["weather"] == name
    for view in ("/camera", "/overview"):
        with Image.open(io.BytesIO(get(view))) as img:
            img.load()
            assert img.size == (640,360)
    print(current)
