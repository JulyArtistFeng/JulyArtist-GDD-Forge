# GDD Forge v7.1.0 · Focused design checks

## Scope

Small diagnostic runs with gpt-6.3-astra at medium effort in separate contexts. The Chinese action brief asked for overhead 2.5D pixel combat and a minimap revealed only by traversal. The output target was a complete small game in 1,800–2,400 Chinese characters, including development handoff. The second brief requested a noncombat orbital greenhouse in 450 characters with manual-only registration, automatic watering, growth arithmetic and reload checks. The references were unchanged from v7.0.0. The candidate was revised during the exercise. These are selected observations, not a blind ranking or a frozen benchmark.

## Observations

- Earlier v7.0 action run: crossed cells only, with separate elevations and no teleport trail. It specified a first slice but lacked a complete enemy posture example. Four reference files were reported, with unknown actual read volume.
- First development draft: valid foot contact, separate floors, preserved discovery and an explicit negative case at a broken bridge. Three consecutive parries added 30 each to a 90-point guard, followed by a two-second execution window and 45 on timeout. The ferry setting repeated and no clear first slice was given. No specialist reads were reported. We then refined the open-setting and handoff instructions.
- Greenhouse before that refinement: both v7.0 and the draft distinguished manual watering from spray and supplied valid growth traces. The draft explicitly excluded hand watering at capacity. From water 20 and growth 40, adding 50 and checking growth before evaporation yielded (60,60), (50,80), (40,100). The v7.0 run gave more precise per-plant persistence detail. Neither reported reference reads.

## Reproduction and limits

Run `python evals/replay_design.py` from the root. It checks all six section hints against actual Markdown boundaries and replays illustrative arithmetic from the first draft. It does not invoke a model, validate prose or simulate real play. For a fresh comparison, keep prompts, tools and inference settings fixed, retain each run and test multiple unrelated settings. Include prompts that require specialist material. Verify source ranges from logs before reporting usage changes. No claim about billing, token counts or general quality gains follows from these examples.
