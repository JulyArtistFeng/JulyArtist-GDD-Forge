# Scene and actor review

Apply the sections that fit the game. Preserve the user's latest direction when a document describes an older visual target. Record which constraints still hold. Keep private files and extracted code out of published examples.

## Study a moment in motion

Pick a short clip with a player decision. Sample the approach, change of direction or elevation, contact, consequence and return to control. Record timestamps, approximate actor height as a fraction of frame height, foot position, lead distance, significant foreground coverage, camera delay and where attention moves. Read prompts at normal playback. Listen for contact and silence where audio is available. Mark guesses about engine, lens, frame counts or authorship. A fixed view may come from several different rendering techniques.

For each provided project, identify a relevant event and follow it to state, visible or audible response, interruption and reset. Separate editable logic, data, generated listings and inferred names. A file inventory cannot establish behavior. Keep licenses and provenance separate from technical accessibility. Transfer a mechanic through a small original implementation and a negative case. Do not run unknown builds to inspect assets.

## Protect the route and the character

Start with the intended route at play scale. Compare a sparse and a dressed view at the same camera stop. Keep markers of use, access, scale and local life. Cluster related tools by a plausible work area. Remove competing repetition before removing clues. Empty space should explain where to move or leave room for an action. Check stairs in both directions, walls, foreground intersections, restricted ledges and landings. If the eye expects a way through, offer an action or a legible limit. Inspect thin edges during motion for shimmer, stretching and bands.

Derive depth from navigable height, occlusion and lighting where useful. Decide whether a painted layer, height mesh, individual geometry or a mix suits the camera range. Identify which surfaces are actually navigable. Use a separate anchor for each follower. Drive stride and contact from successful displacement, synchronize material sounds, test abrupt stops, reversal, corners, blocked input, focus loss, reduced motion and transition to another map. Keep support feet fixed during idle. Test on real rendered frames even when a pathfinding test passes.

Check pointer and keyboard access to the same object from above and below. Compare the displayed surface against a separately measured foot or pointer position after viewport scaling, not two exports of the same formula. A correct inverse of the wrong projection still round-trips. Inspect a small view and the target view with the HUD, long text and focus changes. Keep scene labels readable with restrained contrast, reserving strong framing for actionable or selected controls. Click through apparent gaps to catch invisible hit regions.

## Keep identity through state changes

In party or combat scenes, check idle and action against the target vector for both sides, including mirrored frames, asymmetric silhouettes and return to idle. Anchor effects at the hand or muzzle. Trace anticipation, launch, impact, visible HP, reaction and recovery. If HP reaches zero, review the final hit, weight transfer, grounded pose, action eligibility, cancellation of queued effects, persistence through the next selection and reset or revival. An invulnerable tutorial unit may legitimately never reach zero. Test minimum HP separately. A defeated unit must not display stale damage, charge again or silently give a turn to the wrong actor.

Where appearances vary, separate an instance key and saved choices from a species default. Verify silhouettes, protected details, palette grouping and actor identity on the map, portraits, menus, actions and reload. Check repeated rolls, old saves, malformed slots and reduced effects. Confirm cosmetic choices do not change battle results unless the design requires it.

## Evidence

For each reproduction keep the build and asset revision, route, input, viewport, visual evidence and the outcome of the neighboring case. Report untested situations. On a failure, fix the source, rerun the original action, then repeat with another angle, resolution or route. A passing scripted route provides no guarantee about perceptual quality.

Optional numeric comparison uses [projection_check.py](../scripts/projection_check.py). Supply an array of observations in physical pixels. Set tolerance from the scene's contact area. Each required landmark must occur once per supplied view. Give distinct names to separate samples. Run the following command from the skill root.

```sh
python scripts/projection_check.py trace.json --point landing --view 1280x720 --view 768x432 --tolerance 3
```

```json
[
  {"point":"landing","view":[1280,720],"surface":[400,510],"actor":[400,511]},
  {"point":"landing","view":[768,432],"surface":[240,306],"actor":[240,307]}
]
```

The tool compares supplied coordinates only. Keep the screenshots. It cannot measure image content, verify that measurements are independent, or assess style.
