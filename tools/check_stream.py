"""Sample the local Webots camera pair and export a transport health report."""
import argparse
import base64
import io
import json
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen

from PIL import Image

from stream_stats import StreamStats

OUT = Path(__file__).resolve().parents[1] / "temp" / "park" / "stream.json"


def read_pair():
    with urlopen("http://127.0.0.1:8765/pair", timeout=1) as response:
        data = json.load(response)
    for name in ("camera", "overview"):
        with Image.open(io.BytesIO(base64.b64decode(data[name], validate=True))) as image:
            if image.format != "JPEG" or image.size != (640, 360):
                raise ValueError("Unexpected camera format")
            image.load()
    return int(data["sequence"]), int(data["simulation_ms"])


def sample(seconds):
    stats = StreamStats()
    start = time.monotonic()
    previous = None
    stalled = False
    errors = stalls = timing_errors = 0
    while time.monotonic() - start < seconds:
        try:
            seq, sim_ms = read_pair()
        except (OSError, ValueError, KeyError, TypeError) as exc:
            errors += 1
            if errors == 1:
                print("Read failed:", exc)
            time.sleep(0.1)
        else:
            if previous and seq >= previous[0] and sim_ms - previous[1] != 50 * (seq - previous[0]):
                timing_errors += 1
            previous = seq, sim_ms
            stats.add(seq, time.monotonic())
            time.sleep(0.012)
        now = time.monotonic()
        report = stats.report(now)
        stale = report["stalled"] and now - start >= 1
        if stale != stalled:
            print("Stream stalled" if stale else "Stream recovered", flush=True)
            stalls += int(stale)
            stalled = stale
    report.update(ended_utc=datetime.now(timezone.utc).isoformat(),
                  elapsed_s=round(now - start, 3), read_errors=errors,
                  stalls=stalls, timing_errors=timing_errors)
    report["ok"] = (report["frames"] >= 2 and not report["stalled"]
                    and not (stalls or timing_errors or errors or report["resets"]))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=int, default=10)
    args = parser.parse_args()
    if not 1 <= args.seconds <= 3600:
        parser.error("Choose a duration from 1 to 3600 seconds.")
    result = sample(args.seconds)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf8")
    print(OUT.read_text(encoding="utf8"))
    raise SystemExit(0 if result["ok"] else 1)
