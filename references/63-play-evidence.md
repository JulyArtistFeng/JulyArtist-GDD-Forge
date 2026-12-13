# Small experiments before large commitments

Use only the part that addresses the uncertainty. Keep the engine and platform open unless explicitly chosen. A micro-model is justified when a consequential decision can be checked more cheaply than building the feature. Never require a manifest just to propose a game.

## Reachability and resource decisions

For deterministic discrete decisions use `python scripts/play_probe.py --input examples/probes/key.json` or `examples/probes/orchard.json`. These are small original models. Copy the shape, replace the values and retain the input with its result. One action costs one step. Keep records explicit.

- `vars` maps each variable to inclusive [minimum, initial, maximum] integers. Model room, item possession, route or one-time rewards explicitly. Represent booleans as 0 and 1.
- `moves` maps each action to optional `when` (all named inclusive [low, high] ranges), required `add` (simultaneous signed changes), and optional `clamp` (names of changed variables to saturate). All guards read the same pre-state. Other overflows disable the entire move. Missing guards allow every value.
- `ends` maps each ending to required `when` and boolean `goal`. Include intentional losses. Endings are tested before actions and must not overlap. Every declared ending and move must be reachable. An optional `policies` object maps each strategy to a full move priority order. It takes the first legal move at every step.
- The explorer visits all reachable states, shows shortest action witnesses, finds dead ends and reachable regions with no path to any ending. Inspect strategy loops separately. A voluntary wait with an exit is different from a closed cycle. A PASS can include losing strategies. Check whether a shortcut beats the intended strategy, and whether a resource can be spent twice.
- `--limit` defaults to 10000 states, maximum 50000. Exit 0 means structural PASS, 1 means BLOCK or INCOMPLETE, 2 means invalid input. Split large models at explicit boundaries while retaining cross-boundary flags. Never infer global correctness from an incomplete search. No probabilities, real-time physics, natural-language inference, soundness of unmodeled transitions or runtime save verification are implied.

For a quest, compare inspect, skip and recovery. Remove the recovery move from key.json and the skip route becomes trapped. For an economy, compare immediate return, investment, hoarding and repetitive play, then perturb starting resources and costs. The orchard case gives 4 fruit versus 6 on the same four days. Changing the price can change reachability. Record source, sink, overflows, residual value and who loses agency. Use an instrumented build for timing and randomness.

## Visual production

Use `python scripts/sheet_probe.py --input sheets.json` only for regular, unpadded PNG grids. Resolve files below the manifest directory. Frame dimensions and zero-based anchor points in pixels belong to each project family. Different body types may have different families.

```json
{"families":{"walker":{"frame":[32,48],"anchor":[16,44]}},
 "sheets":[{"path":"walk.png","family":"walker","grid":[4,2],"anchor":[16,44]}]}
```

Exit 0 means the measured IHDR dimensions and declared anchors agree. Exit 1 covers missing or mismatched files, 2 invalid input. It cannot see the actual foot position, palette, padding, art style or corrupt pixel data. Compare a contact sheet in motion on light, dark and busy backgrounds. Check silhouette, foot sliding, scale, value contrast, focal hierarchy and recognition without color. Capture examples at the smallest approved viewport. Iterate a representative asset before a batch.

## Test experience and future edits

Freeze a base and one variation. Alternate order between players or give separate novices one build each. Avoid leading with the intended novelty or emotion. Observe first action, hesitation, route, workaround and failure, then ask what changed, why and what stayed with them. Check a repeat attempt and a no-audio or alternate-input path where relevant. Keep quotes and interpretations separate. Decide in advance what to keep, revise or cut. Report sample limitations, contradictory reactions and equipment. A model reviewer is not a player.

When implementation is authorized, reserve one test for a later change. Before each edit save a representative old state, expected next action and rule that must survive. Compare a fresh start, old save, repeat load, invalid action and terminal replay with the correct version's rules. Keep the simplest failing trace. Track first runnable result and total rework separately. An automated trial cannot establish whether the game feels good.
