# What question should we ask of a video?

In the park, pause the camera on a frame where the bus is visible. Can you prove from this single image that it is moving? Then look at a few consecutive frames, followed by the second view at the same instant. This experiment separates several tasks.

## Four questions

| Question | What is evaluated | Example of a limitation |
|---|---|---|
| What does this image show? | Recognition of a category [1] | A stationary bus and a moving bus can look the same. |
| What is changing in the image? | Apparent motion [2] | A moving shadow also changes the pixels. |
| What event has just occurred? | Understanding of a sequence [3] | A vehicle hidden by a tree has not necessarily left the scene. |
| Which action should be chosen to obtain a reward? | Reinforcement learning, or RL [4] | Actions, their consequences and a reward must be defined. |

In v0.3, the cameras are fixed. The vehicles follow a pre-written scenario. The viewer can change the lighting and replay the sequences. No agent has a decision to make. RL therefore adds nothing to the first observation experiment. A model can, moreover, be used in RL as well as in supervised learning.

## Two research directions for video

[VideoMAE (2022)](https://arxiv.org/abs/2203.12602) learns to reconstruct hidden portions of videos. [V-JEPA 2 (2025)](https://arxiv.org/abs/2506.09985) studies the prediction of internal representations from video context. These two examples of self-supervised learning use information drawn from the video itself. They illustrate avenues of research without establishing a universal ranking.

A published score depends on the task, the dataset and the protocol. The park's three ambiences repeat the same animation. Randomly splitting their frames between training and test would produce nearly identical examples. Let's keep these clips for observing phenomena, without inferring accuracy on real videos from them.

## First viewing session

1. Pause the video and describe only what you see.
2. Step forward five frames. Note what the sequence now allows you to assert.
3. Compare the views before, during and after an occlusion.
4. Change the ambience on a frozen frame. Which visual changes are independent of motion?

## Foundational references

1. Krizhevsky, Sutskever and Hinton (2012), [ImageNet Classification with Deep Convolutional Neural Networks](https://papers.neurips.cc/paper_files/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html).
2. Horn and Schunck (1981), [Determining Optical Flow](https://doi.org/10.1016/0004-3702(81)90024-2).
3. Simonyan and Zisserman (2014), [Two-Stream Convolutional Networks for Action Recognition in Videos](https://arxiv.org/abs/1406.2199).
4. Mnih et al. (2015), [Human-level control through deep reinforcement learning](https://doi.org/10.1038/nature14236).
