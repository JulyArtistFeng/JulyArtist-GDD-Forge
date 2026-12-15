# Scene and actor review

Apply the sections that fit the game. Preserve the user's latest direction when a document describes an older visual target. Record which constraints still hold. Keep private files and extracted code out of published examples.

## Study a moment in motion

Pick a short clip with a player decision. Sample the approach, change of direction or elevation, contact, consequence and return to control. Record timestamps, approximate actor height as a fraction of frame height, foot position, lead distance, significant foreground coverage, camera delay and where attention moves. Read prompts at normal playback. Listen for contact and silence where audio is available. Mark guesses about engine, lens, frame counts or authorship. A fixed view may come from several different rendering techniques.

For each provided project, identify a relevant event and follow it to state, visible or audible response, interruption and reset. Separate editable logic, data, generated listings and inferred names. A file inventory cannot establish behavior. Keep licenses and provenance separate from technical accessibility. Transfer a mechanic through a small original implementation and a negative case. Do not run unknown builds to inspect assets.

## Protect the route and the character

Start with the intended route at play scale. Compare a sparse and a dressed view at the same camera stop. Keep markers of use, access, scale and local life. Cluster related tools by a plausible work area. Remove competing repetition before removing clues. Empty space should explain where to move or leave room for an action. Check stairs in both directions, walls, foreground intersections, restricted ledges and landings. If the eye expects a way through, offer an action or a legible limit. Inspect thin edges during motion for shimmer, stretching and bands.

Derive depth from navigable height, occlusion and lighting where useful. Decide whether a painted layer, height mesh, individual geometry or a mix suits the camera range. Identify which surfaces are actually navigable. Use a separate anchor for each follower. Drive stride and contact from successful displacement, synchronize material sounds, test abrupt stops, reversal, corners, blocked input, focus loss, reduced motion and transition to another map. Keep support feet fixed during idle. Test on real rendered frames even when a pathfinding test passes.

Check pointer and keyboard access to the same object from above and below. Compare the displayed surface against a separately measured foot or pointer position after viewport scaling, not two exports of the same formula. A correct inverse of the wrong projection still round-trips. Inspect a small view and the target view with the HUD, long text and focus changes. Keep scene labels readable with restrained contrast, reserving strong framing for actionable or selected controls. Click through apparent gaps to catch invisible hit regions.

## Review environmental motion without losing the route

Separate the jobs of the references. One may set the amount of detail, another the edge quality or weather. Keep story conditions explicit. First identify the crossing, decision and destination at actual play scale. Add a small cluster where it explains use. Retain a quiet path. Compare views from the approach and the return with the same lighting before changing time of day.

Plan what stays still beside each motion. Contrast a moving crown against its trunk, a cascade against a ledge, steam against a rim and loose fabric against a support foot. Check roots, contact shadows and collision after replacing the art. Watch for effects leaking across similar colors. Vary speed and phase where the cause differs. Watch the scene at normal speed, then cross it, reverse, pause and repeat with reduced motion. Separate movement caused by the player from idle wind. Record what changes after the player leaves.

For an optional regression test, pick two lossless frames at a fixed camera, scale, exposure and HUD state. Select regions inside a moving feature and a nearby rigid control. Choose ranges using a reviewed reference and allow for lighting. Repeat at several offsets to avoid matching a loop. Keep the original frames. In the following **illustrative** plan coordinates are physical pixels measured from the top left. Each rectangle is x, y, width, height. A pixel counts once if any absolute RGB channel difference reaches delta. Min and max are inclusive fractions. Set a positive minimum for motion and a zero minimum with a bounded maximum for the control.

```json
{
  "view": [320, 180], "delta": 12,
  "zones": [
    {"name": "leaves", "rect": [24, 25, 20, 16], "min": 0.05, "max": 0.8},
    {"name": "trunk", "rect": [32, 66, 8, 10], "min": 0, "max": 0.04}
  ]
}
```

Pass tightly packed top-down RGB24 bytes without headers, padding or alpha. The caller verifies orientation, dimensions and matching cameras. Use an engine capture buffer or a lossless decoder. For example, with FFmpeg available, run the first command for each input image, changing both filenames. No image decoder is bundled.

```sh
ffmpeg -i before.png -frames:v 1 -pix_fmt rgb24 -f rawvideo before.rgb
python scripts/motion_check.py before.rgb after.rgb zones.json
```

[motion_check.py](../scripts/motion_check.py) exits 0 for in-range measurements, 1 for a changed expectation and 2 for invalid inputs. Check the failing region in playback before editing. Lighting, particles, jitter and camera drift also change pixels. This comparison cannot prove motion quality, direction or physical contact. Use a separate plan for intentional stillness or skip this paired diagnostic when no motion is expected.

## Diagnose a moving scene that still feels wrong

Record a prediction before looking at the measurements. Include a counterexample that changes pixels just as much but has the wrong behavior. Compare consecutive frames and play the clip at normal speed. A changed fraction alone says nothing about flow direction or anatomical integrity.

- Follow a feature across the lip, face and landing of a fall. Water should travel downstream, with foam forming at the impact. Watch for a pulsing sheet, sliding stone and repeated bright stripes. Check the neighboring pool separately.
- In an idle, lock a small region inside the face, torso and planted foot. Inspect joints where loose clothing meets skin. Contrast motion of a free end against the rigid area. Avoid a general displacement grid across the face. Check both extremes of movement, the transition into attack, and a return to rest. A visible seam, stretched jaw or moving sole requires another pass even if the rest of the frame looks good.
- Pair the same source in bright and dim conditions. Check the fixture, window, wall spill, floor, water reflection and nearby character tint. Inspect painted emission as well as actual light nodes. At noon check a work fire separately from a street lamp. Preserve the material and silhouette when removing glow. A dark halo or flat replacement patch is another defect.
- Review hue and contrast at play scale. Preserve the brightest accents for deliberate attention, then recheck route clarity, pickups and HUD text. A softer image must still read.

Optional [flow_check.py](../scripts/flow_check.py) estimates signed displacement in a small fixed strip. Supply a JSON array of at least five equally timed frames. Each row contains one 0–255 brightness sample per position along the same line, in increasing screen coordinate order. A narrow average across the line is fine. Use a radius larger than expected travel between frames and leave at least five interior samples. Example for descending motion in a vertical strip:

```sh
python scripts/flow_check.py profiles.json --radius 5 --sign 1
```

Exit 0 indicates alignment, 1 reversed or inconclusive, 2 invalid input. Inspect several lines and reverse time as a control. The heuristic removes the static mean and compares shifted correlations. Camera drift, aliasing, mixed directions, repeated patterns and small signals can mislead it. Keep the footage. Do not infer speed, realism, art quality or intent from this diagnostic.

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

## Follow a moving camera

Play the exported build at walking speed, stop, reverse and cross a camera limit. Repeat at a smaller window size. Compare rigid scenery with independently drawn props, a visible prompt and its actual click region. A world label may follow its subject. A fixed prompt must keep its screen anchor when the nearest action changes. Test hover and keyboard focus while moving. Save the worst frame and its neighbors, repair the responsible layer and replay the same route.

For a fixed-zoom orthographic pan, run `python scripts/pan_check.py frames.json --world post --world stone --tolerance 0.5`. Choose tolerance in output pixels for the project. Each of at least five consecutive frames needs a record like this.

```json
{"pan":[10.5,0],"post":[20,30],"stone":[80,70],"hud":[100,12],"hit":[100,13]}
```

Use camera displacement in output pixels, positive toward the right and down. Track visible landmarks independently in the rendered frames. Export the hit center from the input layer. The checker compensates world points for camera travel and compares each track with its first sample. It only detects drift. Click near both edges to check initial alignment. Exclude parallax, animated features and zoom changes from this model. Check frame pacing separately.

If details crawl, compare layer snapping, shader displacement, texture minification and camera update order. Compare native pose crops with their largest displayed size. Inspect alpha fringes on light and dark fields, especially after cutting out moving parts. Compare same-depth characters from sole to crown before masking them with a counter. Check selected, hovered, unavailable and unfocused inventory actions at the smallest supported size.
