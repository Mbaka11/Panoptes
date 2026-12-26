# Panoptes

## V0.4 · Static inspection in Webots

[Engineering specification and results (PDF)](docs/specification/system.pdf) · [LaTeX](docs/specification/system.tex) · [Qualification evidence](docs/specification/evidence/qualification.csv) · [Initial failed batch](docs/specification/evidence/baseline.csv)

The simulator renders one stationary solid at a time. A CPU classifier reads only RGB pixels. An independent evaluator compares predictions with the scene record after the simulator closes. On the reference workstation the final run scored **294/300**, and a second pass reproduced every prediction and RGB hash. This evidence covers the synthetic studio only.

![Sphere](docs/specification/figures/000.png) ![Cylinder](docs/specification/figures/001.png) ![Cube](docs/specification/figures/002.png)

On Windows with Webots R2027a and uv installed, start in the repository root. Skip the first line if the Python 3.11 environment already exists.

~~~powershell
uv venv --python 3.11 .venv
uv pip install --python .venv/Scripts/python.exe -r requirements-park.txt
.venv/Scripts/python.exe run.py inspect
~~~

Open the printed file URL to review the 300 original images. The HTML page works offline with the images next to it. Filter by actual class, light preset or errors. Each run creates a unique temp/inspection-* directory. To rebuild its report, pass the directory to tools/studio_report.py. Run the offline tests with the following command.

~~~powershell
.venv/Scripts/python.exe -m unittest discover -s tests -p "test_*.py"
~~~

### Design package

- [Assembly BOM](hardware/assembly/bom.csv) · [Parametric CAD source](hardware/mechanical/source/studio.py) · [Stage STEP](hardware/mechanical/step/ST00-A.step) · [Individual solids](hardware/mechanical/step/) · [STL meshes](hardware/mechanical/stl/)
- Run .venv-cad/Scripts/python.exe hardware/mechanical/source/studio.py in the optional CadQuery environment described below. The 1:12 stage and three specimens are digital reference geometry. See pages 6–7 of the specification for dimensions, assembly order and outstanding hardware decisions.
- The optional USB comparison uses the host computer directly. No PCB or purchase is required for the virtual test.


## V0.3 · The park

The [offline player](dashboard/park/index.html) opens the six videos in the media folder. Both views show the same crossing under three lighting conditions. See the [note on video understanding](docs/03-vision.md) for the observation questions.

From the project root, install the dependencies, then start the Webots live view.

~~~powershell
uv pip install --python .venv/Scripts/python.exe -r requirements-park.txt
.\.venv\Scripts\python.exe run.py park
~~~

Open [the local live view](http://127.0.0.1:8765/). The Monochrome button acts on the main camera. Freezing the view pauses the display while the simulation continues. The diagnostic measures the mean gray level before compression. See the [optional tabletop camera test](docs/observation-bench/optional-camera-test.pdf). In a second terminal, run the checks, then stop the scene.

~~~powershell
.\.venv\Scripts\python.exe tests/check_park.py
New-Item -ItemType File -Path temp/park/stop -Force
~~~

The command to regenerate the six MP4s is `.\.venv\Scripts\python.exe run.py record`. The vehicles follow predefined trajectories. The frame rate shown in the live view measures image production by the controller. The browser may display fewer.

## Live camera transport check

While the park is running, use a second terminal to check both JPEG views and the simulated clock.

~~~powershell
.venv/Scripts/python.exe tools/check_stream.py --seconds 10
.venv/Scripts/python.exe -m unittest discover -s tests -p test_stream_stats.py
~~~

The probe writes the latest result to temp/park/stream.json. It counts new sequence numbers after decoding both views. Polling faster than Webots produces duplicate reads. Sequence gaps indicate snapshots missed by this client, which do not necessarily imply a camera fault. The check fails on a read error, a simulated clock mismatch, a sequence reset, fewer than two frames or an observed stall of one second. This is a transport check, not an inference benchmark.

One ten-second daylight run delivered 187 unique pairs at 18.72 pairs/s with a 94 ms maximum interval, 361 duplicate polls and no sequence gaps. With Webots stopped, the probe reported zero frames and returned exit code 1.

## Optional learning materials

The following exercises are independent of the engineering checks.

## Lighting experiment

Run `.venv/Scripts/python.exe -m http.server 8767 --bind 127.0.0.1 --directory dashboard/park` from the project root. Open [Light or motion?](http://127.0.0.1:8767/lighting.html) to compare global dimming and a local shadow on a single frozen Webots frame.

## Colab experiments

Each notebook runs independently on CPU with synthetic data. [Results measured on Colab](docs/04-colab-results.md).

1. [Lighting and apparent motion](https://colab.research.google.com/github/Mbaka11/Panoptes/blob/main/notebooks/01_lighting.ipynb)
2. [Dense and separable convolutions](https://colab.research.google.com/github/Mbaka11/Panoptes/blob/main/notebooks/02_convolutions.ipynb)
3. [Video masking and self-supervision](https://colab.research.google.com/github/Mbaka11/Panoptes/blob/main/notebooks/03_video.ipynb)
4. [Compression and CPU measurements](https://colab.research.google.com/github/Mbaka11/Panoptes/blob/main/notebooks/04_compression.ipynb)

## Optional tabletop experiment

[Camera test guide](docs/observation-bench/optional-camera-test.pdf) · [Grey card holder drawing](hardware/mechanical/drawings/PM01-A.pdf) · [STEP](hardware/mechanical/step/PM01-A.step) · [STL](hardware/mechanical/stl/PM01-A.stl)

PM01-A is a digital prototype for a 2 mm rigid card. Measure the card before printing. Regenerate both exports from the repository root with **Python 3.11** and **uv**.

~~~powershell
uv venv --python 3.11 .venv-cad
uv pip install --python .venv-cad/Scripts/python.exe -r hardware/mechanical/requirements.txt
.venv-cad/Scripts/python.exe hardware/mechanical/source/card_holder.py
~~~

## Agent monitor

Run `.venv/Scripts/python.exe tools/agent_monitor.py` from the repository root, then open [Agent monitor](http://127.0.0.1:8766/). This read-only local view polls every two seconds. Inspired by the [Panoptes-Laplace cinematic explorer](https://github.com/Mbaka11/Panoptes-Laplace/tree/main/prototypes/explorer-cinematic), the observatory shows up to six assignments per page. Select a labeled core to inspect a brief or reply. Dust is decorative. Drag to rotate, switch to chronological order, or replay events in sequence at a fixed pace. The inspector shows the latest recorded task status. Live changes are queued during playback. The coordinator is a label. Only tasks recorded by the launcher below appear here. Keep the local previews private. Stop the server with Ctrl+C when running in a terminal.

## Delegation

From PowerShell 7.2 or later with Claude Code signed in, run for example `./tools/opus.ps1 -Tasks park,science -Parallelism 2`. The default effort is `medium`. Use `-Effort high` for more demanding work. In a second terminal using Windows PowerShell 5.1 or PowerShell 7, run `./tools/opus-status.ps1 -Watch` to monitor tasks launched by this script. Press Ctrl+C to stop watching. Each task uses the Claude quota and writes its draft to temp/opus. The launcher checks the reported model. The integration lead reviews the responses before adding them to the project.

## V0.1 · First experiment

Embedded vision laboratory. A fixed camera observes a ball rolling on two ramps in Webots. The first experiment measures the acquisition rate and checks that the simulator keeps up with real time.

![Webots camera image, 640 × 480](docs/camera.png)

[Scene and geometry](simulation/README.md) · [Protocol and results](docs/01-evaluation-webots.md) · [Hardware diagnostic in Colab](https://colab.research.google.com/github/Mbaka11/Panoptes/blob/main/notebooks/diagnostic.ipynb)

## Getting started on Windows

From the repository root, with [uv](https://docs.astral.sh/uv/) and WinGet available in PowerShell, install only the missing components.

~~~powershell
winget install --id Cyberbotics.Webots --exact
uv venv --python 3.11 .venv
.\.venv\Scripts\python.exe run.py demo
~~~

The launcher looks for Webots in user and system installations. For a custom installation, set WEBOTS_HOME to the Webots folder. Webots itself provides the Python controller module. The scene does not download any 3D models.

## Local measurements

Close the demo before running the trials. Keep the window in the same state throughout each series. The automated trials close their own Webots instance.

~~~powershell
.\.venv\Scripts\python.exe run.py smoke
.\.venv\Scripts\python.exe run.py full
.\.venv\Scripts\python.exe tests/check_run.py
.\.venv\Scripts\python.exe run.py low
~~~

The smoke mode checks startup. The full mode alternates three times between camera disabled and camera enabled. The tests check the PNG, the timestamps, the motion and the statistics calculations. The performance criteria are evaluated separately in the report.

The low mode serves as a comparison at 320 × 240. Outputs stay under temp/ and are replaced with each new series of the same type. To also record the overall NVIDIA GPU load, add the --gpu option when launching full. Other applications contribute to these measurements.

## Next steps for the experiment

Compare images of the same object in simulation and on a real camera. The [diagnostic notebook](notebooks/diagnostic.ipynb) checks the GPU assigned by Colab and the availability of CUDA in PyTorch. It is independent of Webots. A measurement on embedded hardware is still needed to evaluate a Jetson.
