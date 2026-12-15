# Review the complete sequence

Use when implementing a playable flow, revising animation or sound, or comparing the result with a reference. For design work, specify tests without inventing results.

## Match the interaction
Trace what the reference lets a player do. Capture screen zones as fractions, action order, target eligibility, hover, cancellation, feedback and return of control. Borrow useful conventions with original art. In a turn-based game compare command selection, pointer distance to intended targets, keyboard focus, hover and undo at the minimum window size. Try command first and target first. Cancel one level at a time. Test long translated labels. Use only functioning controls. Check icon recognition at actual size and avoid overlapping the active subject.

## Watch motion, including silence between actions
Record idle, start, stop, reversal and recovery. Compare the terrain under each planted foot, the support shadow, upper body and trailing cloth or fur. Distinguish display FPS from distinct poses per stride. Fast rendering can replay a frozen pose. Review at normal speed and frame by frame. A GIF may help inspection but is not a fix for missing poses. Prefer authored contacts, secondary motion and a stable root. Look for unintended synchronization among identical actors. Check stationary interiors for moving sources such as a kettle, heat, curtain, dust or light. Verify source attachment, occlusion, drift and reduced motion.

Follow one action through anticipation, release, flight, impact, target response and recovery. Compare impact sound, flash, health and floating numbers on the same timeline. Preview a hit, a miss and an interruption. Distinguish actions through timing and trajectories as well as color. A sprite moving from one endpoint to another does not prove the full sequence. Avoid displacing planted feet to fake breathing.

## Listen repeatedly
List every audible trigger in a short route, including startup and automatic rewards. Group sounds by perceived timbre. Test a quiet mix with redundant cues removed. If requested, prioritize compatible pre-existing recordings, tracks and libraries. Verify provenance and terms on the source page. Compare candidates at matched level before integration. Repeat an interaction three times, cross a loop seam, listen with music and effects isolated and together, then test a busy scene. Document a rejected option and why. An open instrument library alone does not guarantee a natural composition.

## First-player records
The sequence object in examples/preview/preview.json uses the candidate build and playthrough capture. Provide short observations for idle, action, response, recovery, cancel and retry. Use a specific design rationale for a deliberately absent feature. For audible builds record sound_trials (integer at least 3), repeated_sound, and audio_evidence (game_audio or playthrough). Keep observations distinct. Reproduce the fault, fix, then replay the same sequence and a neighboring case under reference 69. Do not infer readiness from fields or test counts. Report any missing perception and scope separately.
