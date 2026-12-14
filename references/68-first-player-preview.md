# The first invitation to play

Apply when a plan, brief or implementation will produce a player-facing build. Use the user's language. Preserve explicit requests for rough experiments. A request to develop in stages, deliver a demo or show progress does not imply consent to a placeholder playtest. Reviewing progress never requires playing it.

## Put the rule where the next developer will see it

Write the following decision in the project entry, the first user-facing milestone, the developer's first prompt and its acceptance checklist. Make it self-contained even when the developer lacks this skill. For a short brief one paragraph suffices. Update outdated stop instructions when revising an existing plan.

> Keep engineering checkpoints internal. Before inviting the user to play, deliver one small, complete experience at the intended visual, musical, sonic and interaction quality. Reduce the area or number of systems first. Run and inspect the packaged route. If visible or audible placeholders remain, continue authorized work, fix them and retest. If a concrete dependency prevents completion, report the blocker and the exact unfinished experience without asking the user to test it. Preserve any explicit user stop boundary.

Separate four decisions. A working prototype can support engineering. An explicitly requested rough study can answer one design question. A representative build can invite its first player. A public demo additionally needs store, packaging, rights and distribution checks. None implies the next. For a design-only request supply a plan and unfilled evidence requirements. Never claim a build exists from a GDD. For internal progress use the label INTERNAL and state what works and what still prevents an invitation.

## Direct the smallest complete experience

1. Before expanding systems, describe the first controllable frame at the actual target size. Name the focal point, readable path, silhouette, palette and light, texture scale, motion hierarchy and what remains quiet. Define how the first sound and musical phrase establish place. Choose a signature moment that can only belong to this game. A concept image can guide production. Compare it against the running scene.
2. Start with a tiny playable space. Author a start, one consequential action, a visible and audible response, a resolved ending, and a clean retry or return. Allow a few seconds to take in the world without forced menus or an unskippable cinematic. Teach through action. Match the core game's controls. Finished assets must be integrated into interaction, including transition frames, failure and restart.
3. Specify the distinctive music or intentional sound design, instrumentation or sonic material, entry, transition, cadence, loop or end, mix and mute behavior. Listen on the target output. Silence can be deliberate when central to the brief. Missing music, temporary loops and unlicensed tracks cannot be relabeled as intentional silence. Keep essential cues legible when muted. An audio-first or text game earns its quality through its chosen medium.
4. Match typography, icons, framing, focus, input hints and feedback to the world. Inspect the smallest supported view. Remove persistent diagnostic panels, coordinate labels, debug buttons, unintended flat fills, mismatched icons and unexplained markers. A designed dashboard or minimalist style can be the game. Judge by its purpose, consistency and craft.
5. If time is short, keep one finished screen, one companion, one action and one musical idea. Cut extra levels, optional shops, secondary enemies and repeated dialogue from the preview only. Preserve the full scope in the production plan. If the slice is still too expensive, adjust the art direction deliberately and get approval for a change to locked style. Never quietly lower the agreed quality.

## Review the build before requesting the player's time

Record build identity, target, input and route. Compare the running first frame and action frame with the art direction. Watch uninterrupted play at normal speed from launch through consequence, transition and retry. Listen to actual gameplay, including the join or cadence. Test mute, readability and control without developer explanations. Check pacing, hitches and package startup. Record specific observations and fix every mismatch. Recheck the same route after fixes. A passing CI run, concept art, an isolated music file or a video of a different build cannot close this review.

For each domain record one observable success and any remaining defect. Missing playback, inaccessible hardware, rights gaps, unfinished user-facing elements or an unreviewed build block the corresponding invitation. Name the limitation and continue work that is possible. Once ready, ask for feedback on a particular feeling or choice. Do not ask the user to find defects the developer can already see. Never claim universal appeal.

Optional evidence preflight: run `python scripts/preview_check.py path/to/preview.json`. Start from [the deliberately blocked sample](../examples/preview/preview.json). It checks locally recorded files, hashes and review coverage. A green result means the record is complete. It cannot determine whether a frame is beautiful, a mix is convincing or the review is truthful. It never authorizes distribution.

## Worked cut

A small ferry game first opens with a permanent task panel, numbered posts, a generic loop and a working crossing. Keep this as an internal test. For the invitation, show a folded sail against a clear morning sky and a single empty mooring. Let the wake rock the dangling bell. Drag the rope to bring the ferry in. A plucked string stretches with the rope and resolves when a passenger steps onto the pier. The bell stops. Let the player reset from the same pier. Remove the second port and inventory from this preview. Inspect the rope against the brightest water and listen for clicks on repeated docking. If the rope vanishes, fix contrast before adding arrows.
