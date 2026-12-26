"""Encode the six fixed-camera passes and verify their frame counts."""
from pathlib import Path
import subprocess

import imageio_ffmpeg as ff
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
dest = ROOT / "dashboard/park/media"
dest.mkdir(exist_ok=True, parents=True)
for sky in ("day", "gold", "fog"):
    for camera in ("camera", "overview"):
        src = ROOT / "temp/park" / sky
        target = dest / f"{sky}-{camera}.mp4"
        assert len({(src / f"{camera}-{i:03}.jpg").read_bytes() for i in (10, 60, 120)}) == 3
        subprocess.run([ff.get_ffmpeg_exe(), "-loglevel", "error", "-y", "-framerate", "20",
                        "-i", str(src / f"{camera}-%03d.jpg"), "-frames:v", "160",
                        "-c:v", "libx264", "-crf", "17", "-threads", "3", "-pix_fmt", "yuv420p",
                        "-movflags", "+faststart", str(target)], check=True)
        assert ff.count_frames_and_secs(str(target))[0] == 160
        print(target.name, target.stat().st_size)
        if sky == "day":
            with Image.open(src / f"{camera}-047.jpg") as im:
                im.save(dest / f"{camera}.jpg", quality=95)
