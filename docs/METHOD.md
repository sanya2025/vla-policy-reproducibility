# Method

The server command is `droid_jointpos`. The config name is `pi05_droid_jointpos`.

The checkpoint is `gs://openpi-assets-simeval/pi05_droid_jointpos`. The model predicts 15 joint steps. The served commands are absolute joint positions. The gripper command is binarized. The rate is 15 Hz.

An empty policy query leaves the execution horizon empty. The client then keeps the 15 commands. That horizon is 1.0 s.

The cameras are the wrist image and the exterior image. The server resizes them to 224.

The image entrypoint is:

`positronic.vendors.openpi.server droid_jointpos`

The source commit is `6dd1b5b50f51fd304596469072c096f5fe87f178`.

The runtime base is `positro/openpi-base@sha256:ee99a0fe40c91570e87cd3e0b00321be7d480d470a49469fb8e6687deeacbb29`.

That base contains OpenPI commit `00f1f4e6f26ce041972864b505e5dd2dafc19246`.

## Score of this image

Submission `4a70bf933c0392ad` finished 210 of 210 episodes. The leaderboard primary is 0.3372698417731694. The Molmo pool is 0.2761904761904762. The RoboLab pool is 0.39834920735586254.

| Part | Episodes | Primary |
| --- | ---: | ---: |
| `molmo.stage_2` | 50/50 | 0.04 |
| `molmo.lab_v5` | 55/55 | 0.4909090909090909 |
| `robolab.stage_2` | 50/50 | 0.3765333354473114 |
| `robolab.lab_v5` | 55/55 | 0.41818181818181815 |

`outcome` is null. This eval is a simulator composite. The leaderboard primary matches the mean of the two episode-weighted pools.

## Other no-query runs

Three earlier runs used `positro/pi05-droid@sha256:3102f94e34914f1477689ad12d72fe727690733edd5f8c6885d48f81fda5c3e8` and an empty query. Their catalog totals are computed from part primaries. The platform left the top-level Total null on those runs.

| Date | Submission | Catalog Total |
| --- | --- | ---: |
| 2026-12-01 | `18d99ba9086d6570` | 0.3289682542993909 |
| 2026-12-04 | `6b85fb54410dc064` | 0.37777777810891466 |
| 2026-12-07 | `271447be2afd1153` | 0.3575396828708195 |

The 4 December run is the highest of these totals. It is one draw. A later run of the same digest scored lower.

One shorter-horizon run used the same digest and the query `horizon_sec=0.5333333333333333`. Submission `4f1adce23a382fa4` has catalog Total 0.2888888894092469.

## Acknowledgement

The scientific report is `docs/WRITEUP.md`.

The robot evaluations in this work ran on the Positronic Robotics platform (https://positronic.ro).
