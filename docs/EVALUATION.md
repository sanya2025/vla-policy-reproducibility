# Evaluation

## Scored run

Submission `4a70bf933c0392ad` used this image and an empty policy query:

`docker.io/sanya2025/pi05-droid-e17@sha256:0a961dba3054a8280934c70e541502441598ac1cf3c5ae11109610be1e181b4b`

Eval: `competition.sim_stage_2_v5`

Transaction key: `e17-source-rebuild-v1`

The command had no policy query. All 210 episodes finished. The platform Total is 0.3372698417731694.

Do not send that transaction key again.

## Local session

`recipe/probe_session.py` opens `ws://127.0.0.1:8000/api/v1/session`. The default bearer token is the local word `test`. The observation is a zero image, zero joints, grip 0, and the text `pick up the object`.

Run it against a server you started from the local image. It is not an official episode.

## A later official run

A new official run needs a new transaction key. It uses a submission slot. The final-entry window closed at 23:59 UTC on 13 December 2026.

This repository does not start an official evaluation.

The robot evaluations in this work ran on the Positronic Robotics platform (https://positronic.ro).
