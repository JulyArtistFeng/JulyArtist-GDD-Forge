# Moving camera review

The pan fixtures cover fractional two-axis motion, reversal, an isolated world jump, HUD drift and independent input drift. Invalid traces include a stationary camera, missing samples and non-finite coordinates. Run `python -m unittest scripts.tests.test_pan_check` from the repository root.

The check consumes supplied measurements. It cannot establish visual quality, detect a constant offset or infer whether a layer intentionally uses parallax. No user study or device performance claim is made.
