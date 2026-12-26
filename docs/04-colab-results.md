# Colab experiment results

Tested version [aabcb91](https://github.com/Mbaka11/Panoptes/commit/aabcb91). All four notebooks were run on CPU in Google Colab. The figures describe one run on synthetic data.

## Lighting

On a stationary texture, the mean absolute value of the temporal derivative is 0.02961. After dividing each image by its mean, it drops to 8.7 × 10⁻¹⁷. Here, the light varies by a global multiplicative factor. A local shadow violates this assumption.

## Convolutions

Both CNNs recognize all 160 test textures. In the block being compared, the dense convolution uses 4 608 weights and 4 718 592 multiply-accumulate operations per image. The separable block uses 656 and 671 744. The 14.2% ratio applies to this block alone. The texture dataset is simple enough for both models to reach 100% on this seed.

## Video

With the random mask, 67% of the masked portions remain visible at the same position at another instant. The tube mask brings this proportion down to zero by construction. The mean squared copy errors are 0.0377 and 0.0406 respectively. The demonstration compares two masking mechanisms on a synthetic clip. For pretraining objectives, see [the research note](03-vision.md).

## Compression

Each duration measurement covers a batch of 500 examples on CPU, with a single PyTorch thread. Storage includes the weights and biases according to the theoretical format described in the notebook.

| Variant | Accuracy | Theoretical bytes | Median duration per batch |
|---|---:|---:|---:|
| Baseline | 83.4% | 10 252 | 119.2 µs |
| Simulated INT8 | 83.6% | 2 964 | 118.2 µs |
| 70% pruning | 70.4% | 3 752 | 117.2 µs |
| Small network | 84.6% | 1 292 | 42.8 µs |
| Distilled small network | 83.4% | 1 292 | 42.9 µs |

The notebook dequantizes the weights before computation and keeps dense operations after pruning. These two variants evaluate model degradation and potential storage. The small network actually reduces the size of the matrices and here divides the duration by about 2.8. An on-chip comparison would require hardware-specific measurements.

## Webots checks

All six park videos were fully decoded. Each H.264 stream contains 160 frames of 640 × 360 at 20 frames per second, or 8 seconds. The check covers the files. To verify on-screen synchronization, freeze playback, change the ambience and compare the same instant in both views.
