# Environment, effects and sound in play

Consult only for relevant art, sound, feedback, readability or asset decisions. Deliver the requested artifact. No genre, engine, render style, tool, permanent schema or additional feature is implied.

## Decide what the player must notice

Start at the intended camera size with the next decision. Separate **what is true**, **what the player can infer** and **what gives the place character**. An ambient layer may be worth keeping purely for delight. It must not impersonate an invitation to act. If the game deliberately deceives, design the evidence by which the player can tell.

For one contested moment, write or show the smallest sequence that explains it.

- Name the authoritative event, its unit of time, the object or position it belongs to and the last useful instant for responding. Keep a warning distinguishable from a confirmation. For turn-based play use decision boundaries, not a stopwatch.
- Stage anticipation, change, contact and recovery only where they exist. State what moves first, what remains fixed, what reacts and when the player has control. Bind a sound or intentional silence to the event. Count one contact once across camera cuts, repeats and resumed animation. Preserve genuinely separate contacts. Stop delayed effects on cancellation or scene change. Presentation callbacks never decide whether a move succeeded.
- Pick the leading cue. Lower detail, luminance or movement behind it where cues compete. If timing matters, give an anticipatory signal early enough to use, then keep the current state legible. Preserve a non-color distinction. Check muted sound, reduced motion, lower quality and their supported combinations. For an audio-led design agree on an equivalent information path with the project. Do not turn decorative ambience into mandatory HUD or narration.
- Decide what can be silent before choosing a sample. Repeating glows, backgrounds and idle pickups need no individual voice by default. Use material, gesture and distance to distinguish a small number of important sounds. Under repetition, merge decorative tails, cap concurrent voices by family and protect the next actionable cue. Establish budgets by listening on target hardware. Music does not restart for each impact.

## Make a place react

Use a **shared cause** to coordinate layers. Different materials respond at different times and intensities. When a cue actually guides play, its direction, origin and availability must agree with gameplay state. Decorative variation must not consume simulation randomness.

| If relevant | Build the impression | Protect the rule |
|---|---|---|
| Wind | Anchor trunks and roots. Group loose leaves and cloth. Delay clusters along a world-space direction and vary exposure, with pauses between gusts. Snap displacement to the art grid only when the style needs it. Check seams, hidden gaps and camera drift. | A breeze may move leaves without changing physics. If the player steers by wind, read the same vector as simulation and retain a stable direction indicator when motion is reduced. |
| Water | Start with the still composition. Separate shore distance, visible depth, reflection anchors, walkable areas, foreground occlusion and contact. Reuse one shore field for shallow bands and foam. Move the waterline along the actor as it enters. Emit disturbance at actual contact, then let it decay. | Shallow color cannot grant passage. Test a rock below the surface, a bridge above it and a shore corner. No ripples from walking across a bridge. Restore shore readability at night. Keep actor and terrain masks aligned between variants. |
| Other materials | A rolling shutter sets down a moving stripe of light. Dust follows late and distant signage stays still. Remove the dust if it attracts people to a closed route. | Never infer traversability from light, particles or a disabled renderer. Preserve the open contour or another reliable cue. |

Before animating generated or painted scenery, identify static reflections, figures, shadows and ripples already baked in. Remove or separate only the layers that need live control. Validate alignment at the same camera pose. Calibrate reusable values separately from scene anchors. Retain a resettable baseline and a named override. A working demo does not justify exposing every parameter in a new project.

## Choose a production path by evidence

Hold the camera, palette, frame of contact and density fixed. Reuse an existing effect first. Compare only plausible alternatives.

- Repeated fixed moments can use a baked flipbook or precomputed motion. Measure cold start, texture memory, scale and repetition.
- Use particles, animated shapes or a shader when a moving emitter, collision, geometry or variation changes the result. Measure overlapping instances, transparent overdraw and per-instance render targets. Live effects are not always cheaper. Try a baked core and a small reactive edge if both matter.
- For scanned or generated 3D inputs, try one representative object beside an existing one. Verify the unseen side, silhouette at actual size, perspective, pivot, scale, seams, texture, material, collision proxy and performance. For fixed-angle work consider a lit render reduced to the target palette. Reject the detour when a silhouette edit does the job. A generated mesh is not a rigged, optimized game asset.
- Keep a compact source record for a real asset decision. Record exact asset, source revision or acquisition date, intended use, specific terms and exceptions, input rights, required attribution, processing, export format and fallback. Separate code, weights, scans, images, fonts, music and outputs. Verify before importing or sharing. Free access does not establish redistribution rights. Do not acquire a catalog, run an extension or upload private references just to evaluate a suggestion.

## Prove one moment before multiplying it

Compare the unadorned version, the proposed version and the cheapest readable version in the same shot. Inspect poses in a contact sheet, then opening, contact, recovery and loop seam in continuous motion at game speed. Compare a quiet instance, a crowded repeat and interruption just before contact. Separate first use from warmed performance. Retain the simplest version that delivers the promise. Preserve a more expensive layer if removing it changes what people can anticipate, do or feel.

**Example.** A repair ferry can dock only while two painted halves of a ring line up. The current carries loose reeds. As the hull meets the mooring, a solid ring closes and a short rope creak confirms contact. Spray is silent. If spray hides the ring, move it behind the piling. On low settings keep the split/closed contour and drop refraction first. If the player steers away, cancel the creak. A wave on its own cannot close the ring. Test whether someone can choose the right approach twice without audio.

**Optional check.** Use [cue_check.py](../scripts/cue_check.py) with [the ferry fixture](../examples/probes/ferry-cues.json) for facts that must remain available throughout a response window. Use one integer clock per file. Windows are half-open, so a cue ending at tick 8 is gone at tick 8. Each alternative independently communicates the named fact. Labels in requires are capabilities it needs. A profile disables a set of capabilities. Include only supported profiles and exercise combinations, not just one switch at a time. Model one-off sounds for their actual duration. Do not treat a momentary chime as a persistent indicator.

Run `python scripts/cue_check.py examples/probes/ferry-cues.json`. Exit 0 means declared intervals cover the declared windows, 1 reports missing coverage, 2 reports invalid input. The check cannot infer omitted modes, depth, occlusion, contrast, perceived timing, player comprehension or frame cost. Inspect the actual game when available. Avoid claims about a build that was not observed.
