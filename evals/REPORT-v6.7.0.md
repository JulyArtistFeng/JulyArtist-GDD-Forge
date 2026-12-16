# Visual targets before implementation

Run `python -m unittest scripts.tests.test_visual_targets` from the repository root. Thirteen deterministic tests cover stage separation, stale or repeated captures, malformed images, scope omissions, geometry drift, limits and pagination boundaries. The paired GameDev Forge release uses the same validator and fixtures. The historical 6.6.3 manifest preserves file digests for replay.

The PNG containers in tests are synthetic. They carry no gameplay evidence. The checks do not evaluate composition, input feel, perceived quality, animation, hardware or model compliance. Verify the real screens and route separately.
