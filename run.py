"""Launch from the project virtual environment on Windows."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("mode", choices=["demo", "smoke", "full", "low", "studio", "dataset", "park", "record", "inspect"], default="demo", nargs="?")
parser.add_argument("--gpu", action="store_true", help="Log system-wide NVIDIA usage")
options = parser.parse_args()
mode = options.mode
homes = [os.getenv("WEBOTS_HOME"), Path(os.environ["LOCALAPPDATA"]) / "Programs/Webots",
         Path(os.environ["ProgramFiles"]) / "Webots"]
exe = next((p for h in homes if h and
            (p := Path(h) / "msys64/ucrt64/bin/webots.exe").is_file()), None)
if not exe:
    sys.exit("Set WEBOTS_HOME to the Webots folder.")
env = dict(os.environ, PANOPTES_RUN=mode,
           PATH=str(Path(sys.executable).parent) + os.pathsep + os.environ["PATH"])
args = [str(exe), "--mode=realtime", "--stdout", "--stderr"]
if mode not in ("demo", "studio"):
    args += ["--batch"]
world = root / "simulation/worlds/panoptes.wbt"
if mode in ("studio", "dataset", "inspect"):
    world = world.with_name("studio.wbt")
if mode in ("park", "record"):
    world = world.with_name("park.wbt")
    args += ["--minimize", "--no-rendering"]
if mode == "inspect":
    args += ["--minimize", "--no-rendering"]
if mode in ("dataset", "record", "inspect"):
    args[1] = "--mode=fast"
if mode == "low":
    scene = world.read_text(encoding="utf8")
    world = world.with_name("panoptes-low.wbt")
    world.write_text(scene.replace("width 640", "width 320").replace("height 480", "height 240"),
                     encoding="utf8")
args.append(str(world))
out = root / "temp"
out.mkdir(exist_ok=True)
if mode == "inspect":
    import tempfile
    env["PANOPTES_BATCH"] = tempfile.mkdtemp(prefix="inspection-", dir=out)
monitor = None
if options.gpu:
    query = "timestamp,utilization.gpu,memory.used,power.draw,temperature.gpu"
    with (out / f"{mode}-gpu.csv").open("w") as log:
        monitor = subprocess.Popen(
            ["nvidia-smi", "--query-gpu=" + query, "--format=csv,nounits", "-l", "1"],
            stdout=log, creationflags=subprocess.CREATE_NO_WINDOW)
try:
    code = subprocess.call(args, cwd=exe.parent, env=env)
    if not code and mode == "inspect":
        code = subprocess.call([sys.executable, str(root / "tools/studio_report.py"), env["PANOPTES_BATCH"]])
    if not code and mode == "record":
        code = subprocess.call([sys.executable, str(root / "tools/encode_park.py")])
    sys.exit(code)
finally:
    if monitor is not None:
        monitor.terminate()
        monitor.wait()
