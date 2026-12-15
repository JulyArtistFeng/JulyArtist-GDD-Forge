# v6.6.1

Run `python -m unittest scripts.tests.test_motion_check` and `python evals/replay_handoff.py` from the repository root, followed by the complete suite. Fixtures cover a one-channel decrease exactly on threshold, a sub-threshold change, a frozen area, a global shift, missing controls, bad rectangles, invalid bounds and frame length. The active source hash is checked separately from redacted historical fingerprints.

The command checks fractions of changed RGB pixels against authored ranges. It does not decode images, estimate camera motion, evaluate animation quality or predict player preference. A quality judgment requires actual playback.
