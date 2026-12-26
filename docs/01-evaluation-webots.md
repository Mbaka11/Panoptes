# Experiment 01 — Webots camera frame rate

A fixed camera observes a ball on two ramps. The sensor is configured for 25 frames/s in simulated time. The experiment measures the frame rate received in real time, without ML inference.

## Results

| Trial | Camera | Simulated / real time | Frames received | Real frames/s | p95 interval |
|---|---|---:|---:|---:|---:|
| 1 | Disabled | 0.9942 | — | — | — |
| 1 | 640 × 480 | 0.9992 | 1499 | 24.98 | 45.18 ms |
| 2 | Disabled | 0.9908 | — | — | — |
| 2 | 640 × 480 | 0.9501 | 1425 | 23.75 | 50.09 ms |
| 3 | Disabled | 0.9998 | — | — | — |
| 3 | 640 × 480 | 0.9965 | 1494 | 24.90 | 45.24 ms |
| Additional | 320 × 240 | 0.9225 | 1384 | 23.06 | 61.10 ms |

Each of the three camera trials had to reach at least 24 frames/s, a simulated/real ratio between 0.95 and 1.05, and a p95 interval of at most 60 ms. The p95 is the duration below which 95% of the intervals between received frames fall.

**The frame rate criterion fails in the second trial.** The scene remains usable for prototyping. A single run at reduced resolution is not enough to isolate the effect of resolution. Repeat the series without competing graphics workloads before making any hardware decision.

![Sensor capture after warm-up](camera.png)

## Conditions and limitations

- Webots R2027a, Windows 10 Pro, Python 3.11.17, Ryzen 5 5600X, 32 GB of RAM, RTX 3060 Ti 8 GB, driver 616.92.
- 3D rendering active, real-time mode. The control run keeps scene rendering on with the sensor disabled.
- The NVIDIA probe reports a median overall load of 98% across the series. It includes all applications. The first sample at launch is already at 96%.
- Across 83 Windows readings of the Webots process during part of trials 2 and 3, median dedicated video memory is 771 MiB. These partial readings do not give the system's peak memory usage.
- This experiment measures neither maximum GPU throughput nor end-to-end latency. It does not predict the performance of a Jetson.

## Reproduction steps

Follow the [project commands](../README.md). The full mode alternates between the control and the camera three times. The low mode performs a single run with the camera at 320 × 240.

1. Return the ball to its initial pose and reset its physics. Allow a 10-second warm-up in real time.
2. Measure for 60 real seconds with a monotonic clock. The physics step is 10 ms. Read one BGRA image every four steps with the [Webots camera](https://www.cyberbotics.com/doc/guide/sensors).
3. Divide the number of frames received by the real elapsed time. For the p95, sort the intervals and take the first rank greater than or equal to 95% of their count.
4. Check the local traces with tests/check_run.py. The CSV files contain the simulated time, the time elapsed on the PC and the position of the ball.
