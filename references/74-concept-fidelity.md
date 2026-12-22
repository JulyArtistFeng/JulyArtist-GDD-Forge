# Concept art grounded in the current design

## When to use this

Check the design before the first game concept prompt, commissioned brief or mock-up, before each target is adopted and on reuse after changes. Apply this to one character, a full scene, an interface and a batch, even in Free mode. Keep it internal for an image-only request. Use project-native evidence when available. No JSON or new paperwork is required. Preserve text-only and local edits. A purely exploratory mood study can stay loose if clearly identified as such. Do not advance it as a literal production target.

## Resolve one possible moment

1. Find the active design revision, authoritative data, latest explicit instructions, applicable amendments and the actual story or save state. Cite a short locator for each consequential fact. Inspect the system that owns the value, including any override. A screenshot, old build, marketing illustration or prior prompt cannot silently amend a rule. Resolve contradictions by scope and authority. Record an explicitly requested change as an amendment and trace its consumers. If a material conflict remains, keep that choice open, continue independent work and ask only if necessary.
2. Trace the route to the requested instant. Name the scene, branch, prerequisites, clock, input, event order and the exact frame relative to resolution. Show what the player can know then. Work out the state from the rules, including resource arithmetic. Record the legal next action and one plausible but impossible neighbor. For an isolated design, do the equivalent for the subject and its visible attributes. For a new game without settled rules, propose a coherent state, state assumptions and keep unapproved inventions provisional.
3. Write a compact list of visible facts and exclusions. Use only applicable fields. Record exact counts **by role**, instance IDs, sides, positions, depth, facing, forms, loadout, injury, phase, props, attachments, weather and visibility. Distinguish current occupants from maximum capacity, summons from permanent allies and illustrations from interactable objects. Count hidden, defeated and off-camera entities separately. Respect unique and mutually exclusive content. For each UI element resolve actual text, values and units, status, input and enabled, disabled or hidden state. Include telegraph targets, currency, progression, locks and localized overflow where relevant. Cover deliberate absences, including unavailable shortcuts. Keep a rule's cause and its visible result together.
4. Assign each reference a narrow role. Write **take** and **exclude** separately for camera, composition, painting, light, HUD geometry, identity, form and gesture as applicable. Use only the roles selected by the user or delegated to you. An image chosen for spacing supplies no roster, costumes, story facts, action bar contents or numerical balancing. Treat motifs as decoration only when players cannot mistake them for signals.
5. For a set, choose a valid state per frame. Keep separate frames for mutually exclusive outcomes. Trace the boundary immediately before and after a change, including states retained across it. List stable identity cues and legal changes. Stress fixtures and future forms have separate labels. Do not combine every unlock into one opening scene. Re-check feasibility at target aspect, safe area and supported sizes. Solve congestion by framing and staging within the rules.

## Compose from that state

Build the actual generation instructions from the resolved facts. Include the revision or local scene key, what must appear, what must stay absent, the applicable reference roles and the intended readability. Omit private and unrelated inputs. Keep implementation choices such as brushwork, atmosphere and shot rhythm free within those bounds. Do a reverse read of the final prompt. Every consequential depicted fact must trace back to the checked state. Remove drift before generating. Follow applicable permissions and [rights](52-external-tool-selection-and-rights.md).

For precise text, repeated units, maps, numbers, grid marks or controls, separate painted layers from layout. Composite verified instances, typography, meters and icons with real data. Inspect a full frame at actual size. Use the [visual target workflow](73-visual-targets.md#make-the-pictures-first) for screens. Isolated layers can serve their assigned asset roles, never proof that an entire screen works.

## Inspect and decide

Open each result. First transcribe visible facts from the image independently of the prompt, including unexpected subjects and controls. Count silhouettes, check facing and occlusion, read values and trace each marker to its actual source. Compare the transcription against the resolved facts and the negative case. Check aesthetic fidelity separately, including hierarchy and spacing. A good palette cannot offset a wrong identity, an impossible event, unreadable required text or one extra button. Mark unobservable details unresolved. A validator cannot inspect the pictures for you.

A production target needs both reviews to pass. Reject or recompose the affected view, keep the reason and inspect the new bytes. Reuse well-drawn rejected assets only in legal roles. When a rule, reference or dependency changes, invalidate affected prompts, images and comparisons until rechecked. Hand off a revision, route, fact sources, chosen traits, exclusions, matched images and unresolved work. Compare a real build at the same state and viewport. Test its commands, alternate branch, motion and recovery separately. Appearance alone cannot prove input restrictions or persistence.

## Worked example

In a mail-sorting puzzle the sorting desk has six hooks. A courier arrives with two parcels, leaves one, then the bell locks dispatch. A reference shows five gilded hooks, three couriers and an active Send button. The user chose its warm rim light, portrait scale and right rail.

- At the locked beat, draw six hooks with **one** parcel on hook 3, one waiting courier with one parcel still in hand, a still bell and a dimmed Send button. Keep the right rail and warm light. No second courier, bonus stamp or success ribbon. A badge reads 1/6.
- At the earlier beat the bell has not sounded. The same button is available. Preserve the courier's scarf, hook and count. Capture both states independently if the transition is in scope.
- An attractive frame showing six filled hooks fails. So does a frame with the right count but a parcel on the wrong hook. Recompose the affected layer. A receipt title cropped in another locale is a separate layout failure.

## Optional local check

For repeatable checks, a project may use the companion [script](../scripts/concept_check.py) and [example](../examples/concepts/desk.json). Keep a local, independently checked extract of the design in `concept-source/1`. Use stable fact IDs and exact JSON values. Record the source revision and locator for each claim. Include exclusions as testable facts. Give each reference a specific use and exclusions. Use the command below to print a scene brief with the source digest. Keep it local.

```sh
python scripts/concept_check.py examples/concepts/desk.json --brief locked
python scripts/concept_check.py art/source.json --observations art/observed.json
python scripts/concept_check.py art/source.json --observations art/observed.json --targets art/targets.json
```

For exact fields in a local JSON design, optionally add `authorities` with an ID, relative file path and SHA-256 per document. In a fact, `"read":{"authority":"rules","path":["desk","hooks"]}` reads object keys or zero-based array indices. The preflight compares the declared value directly with the pinned file. Keep files under the extract directory. After a source change, inspect the amendment, recompute affected facts and refresh both digests only after review. Keep a named source for derived facts such as counts or visibility and recompute those separately.

After opening the PNGs, write an independent `concept-observations/1` with `source_sha256` and `scenes`. Each scene carries `id`, relative `png`, file `sha256`, a concrete `finding`, `visual_verdict` of `matched` and `observed`, a mapping of fact ID to actual value. Record unexpected content explicitly. See the [example review and negative cases](../evals/REPORT-v7.4.0.md). Optional targets use the unchanged `visual-targets/1` format with the same revision, states and full-frame PNG bytes. Keep contact sheets for presentation outside this strict whole-frame check.

The script checks declared values, files and binding only. It cannot tell if an extract matches a prose GDD, verify the truth of an observation, judge an image, authorize reuse or infer omitted conditions. Review original sources and actual images. Preflight covers declared inputs only. Art selection requires opening and inspecting the output.
