---
name: gdd-forge
description: "Create, revise and audit game design documents, narrative scripts, content specifications and production handoffs, including first playable quality, demo review, release planning, rendering budgets, final baselines, migration and readiness checks. Use for original twists on familiar play, feature restraint, gameplay decisions, visual targets before implementation, capacity and layout review, artistic direction across play, sound and image, environmental motion, VFX and sound cues, asset selection, storytelling and VN selection, balance, content, scope, design QA and document cleanup. Use during development to diagnose gameplay regressions, interpret playtests, decide when to expand or stop and verify changes. Skip unrelated coding and isolated copy requests. Adapt to the user's genre, stage and approved technology. Design/documentation by default; implement games only when explicitly requested."
---

# GDD Forge v6.8.0

Turn design intent into traceable, testable artifacts. A complete-looking document is not a proven game. Preserve user canon, label assumptions, and deliver the requested artifact rather than merely describing a workflow.

## 1. Intake and applicability

**Before game development or a visual overhaul**, read the whole design and amendments, then use [visual targets](references/73-visual-targets.md). Generate and inspect actual full-frame reference images for the applicable route, including world and interiors, common operations such as inventory, the key encounter and the outcome. Decide routine visual details independently. Include sparse and peak content, expansion, positions, facing, projected sizes, icons, typography, interaction bounds and selected design exceptions. Revise failed compositions before feature work. Carry images and constraints into the handoff and first implementation task. During implementation compare equivalent live frames and input paths, correct drift and retest. Reuse current targets on small changes. Respect text-only work and explicit scope.

**Implement the selected concept directly wherever it applies.** Separate identity, pose, camera, environment and UI choices by subject and state. Carry the original visible details, including marked regions, through shared components and interactive layers. Keep alternate designs archived and out of the active set. Compare matching frames, live controls and motion across every applicable mode, fix differences and replay. Keep project-specific exceptions local.

When adapting reference footage, changing scene perspective or testing visual continuity, use [scene and actor review](references/72-scene-and-actor-review.md). Trace the visible ground, interaction plane, camera, UI and actor through the same action. For environmental motion compare a moving region and a stable control from a locked view, then play through both. Check direction through time, anatomy at rest, and light sources together with their reflections in each story state. During a camera pan track rigid scenery, fixed prompts and hit regions independently. Check sprite sampling and same-depth character scale before occlusion. Include defeat and recovery only where those states exist.

For playable development, verify a [complete player loop](references/71-playable-loop.md) against the brief. Derive the minimum usable systems before scaling presentation. Review actual time-based behavior with [sequence review](references/70-sequence-review.md) for motion, repeated sounds and interaction patterns. When implementing or evaluating a playable scene, apply [playable review](references/69-playable-review.md) before scaling assets and before reporting quality. Fix observed in-scope defects, rebuild and retest the original and adjacent action before handoff. Run an alternate path, inspect transitions and record what the available evidence can establish. Resolve observed defects, compare the same action again and disclose unverified perception.

For a staged GDD, playable build or invitation to test, apply [first player preview](references/68-first-player-preview.md) before scheduling or stopping. Carry the rule into the project entry, first developer prompt, milestone and acceptance checks even when this skill will be absent downstream. Internal progress never triggers a player invitation by itself. Unless the user requests an early rough review, the first hands-on build must demonstrate the intended art, music, sound, UI, motion and controls in one complete moment. Plan the first impression before expanding mechanics. Build it with production assets from the main game pipeline, including finished music and art. Prove reuse in a second context with the same asset IDs and revisions. Reject disposable demo polish and planned redraws or recomposition. Cut mechanics and preview scope first. Review actual gameplay and sound, fix and retest within authorization. If blocked, report the precise gap without asking the user to play unfinished work. Respect explicit technical-only tasks and design-only scope.

For a store launch, demo boundary or performance-sensitive signature scene, read [release and rendering](references/67-release-and-rendering.md). Use only the applicable section.

For a final baseline, takeover or migration use [production handoff](references/66-production-handoff.md). The v6 handoff changes what counts as delivered. Resolve one source per fact, separate a stable identity from executable coverage, and demonstrate a complete playable dependency chain before claiming readiness. Distinguish ready to implement a named slice, ready to integrate all content, and verified in the target build. Report specific blocking gaps at their actual scope. Never discard accepted canon or declare a whole game ready by counting rows. Short requests still receive short answers.

Match the requested deliverable first. For a direct answer, short edit or routine code fix, skip extra design process. Honor exact length, language and format even when other sections suggest a report. Keep user-approved scope and authorization intact.

Before editing, read the user's identified sources and current authoritative files. Inventory versions, decisions and dependents. Separate **canon**, **inference**, **proposal** and **open question**; label untested numbers `[PH]` with units, rationale and a validation path. Never silently reconcile conflicting canon.

Establish genre, player experience, stage, approved platforms, team/time, available tools and technology/platform decision status. Record technology and target platforms separately as undecided, proposed, approved or locked; a candidate platform is not an approved target. For an underspecified reversible choice, state a reasonable assumption and proceed. Ask only for genuinely blocking information; reuse known context.

Select the smallest useful documentation profile:
- **Concept:** fantasy, fun hypothesis, pillars, loops, risks and decisions.
- **Prototype:** executable rules, a worked round/example and falsifiable test.
- **Vertical slice:** representative first experience, compact GDD, bounded content, state/data contracts and acceptance.
- **Production:** canonical GDD, content/narrative specifications, schemas, handoff and QA, scaled to the approved scope.

Treat genre and feature modules as opt-in. Do not add combat, Bosses, companions, mounts, progression auras, disasters, story, bilingual text or mobile support merely because a reference describes them. A noncombat puzzle or rhythm game can be complete without them. If a schema assumes an absent feature, use its explicit applicability policy or report it as inapplicable; never invent content to satisfy an auditor.

Default to design/documentation. Do not implement game code, create scenes, install dependencies or modify a game repository without authorization. An authorized Skill maintenance task may edit its own repository.

## 2. Core design loop

For creative choices, playtest feedback or a game that feels wrong, use [creative judgment](references/64-creative-judgment.md). Protect the experience the player came for. Compare keeping, reshaping and expanding the current moment. Reconcile the action, the human stakes, the focus of sound and image, and what production can afford in one recommendation. Invest in scale when the promise needs it. If the current cut works, say what would reopen it and stop. Distinguish observation from interpretation. Omit process narration, decorative features and unsolicited next steps.

In a running game trace the first divergence from the intended rule through input, state ownership, persistence or replication, feedback and next input. Separate a broken rule, a missed cue and a poor incentive before changing design. With permission to implement, reproduce, patch the owning layer and verify the original case plus an adjacent path. Without it, give a concrete diagnostic and acceptance test. Keep unverified causes conditional.

For open game briefs, familiar genres or a named inspiration when invention is in scope, use [original play](references/62-original-play.md). Keep the promised pleasure and controls. Explore different ideas privately, then choose a small expressive change when it improves a real decision or feeling. Show one legal play sequence, counterplay or shortcut, and how to compare with the simpler version. In a small competitive decision, enumerate the replies to each move before recommending it. Prove how a trailing side can gain ground against repeated safe play. If a lead can be locked by repeating one move, fix and replay the rules now rather than promising a future test. Keep the scope of the proof explicit. Respect explicit classic rules and exact-output requests. Avoid feature inflation and unsupported originality claims.

When the user delegates open choices, decide. Use [design decisions](references/60-design-decisions.md) for consequential choices, including ones the brief leaves implicit. Infer from player verbs, attention, constraints and desired experience. Compare against reuse or omission, recommend the smallest expressive solution and say what evidence would change it. Do not reopen locked decisions or ask the user to pick routine details.

For creative direction and substantial game design use [artistic direction](references/61-artistic-direction.md). Express intent through a playable moment. Make rules, incentives, interaction, image, sound or silence, language, space and pacing cooperate or deliberately conflict. For an emotionally pivotal playable moment make a specific sound decision, even with no voice track. Tie music, a physical sound or deliberate silence to the player's action and its visible or tactile counterpart. Show what changes in the player's hands and what remains if the costliest layer is removed. Propose an unprompted observation that could overturn the design. Never claim artistic success from structural checks.

For scenes, effects or assets, use [environment and feedback](references/65-environment-and-feedback.md) selectively. Separate the ongoing world from the signal that matters now. Tie motion and sound or deliberate silence to an authoritative event. Protect the decision through interruption, crowding and combined accessibility or quality settings. Compare reuse with a single representative trial before scaling. Do not impose extra effects on a finished moment.

1. State a one-sentence fun hypothesis and the player decisions that test it.
2. Define moment, session and long-term loops only where relevant; describe inputs, rules, resources, feedback, failure, retry and accessibility.
3. Specify state ownership, transitions, invariants, save/load behavior and edge cases in technology-independent terms. Give each temporary clue, pending request or queued effect a consumption/cancellation rule and a finite exit when no further input arrives; replay that no-input path as well as the success path. For one-way events test retry immediately before and after commitment. In shared play restore each participant and shared state together, including whether consequences or cues can fire again.
4. Make content mechanically or dramatically distinct. Names, elements, palettes and damage multipliers alone do not create different decisions. Compare the closest sibling and merge duplicates where appropriate.
5. Model relevant economy/progression sources and sinks. Distinguish arithmetic, simulation, paper play, human playtest and runtime proof.
6. Deliver one concrete playable example before bulk generation. Include expected behavior and a test that can fail. Cross-check its arithmetic, resource conservation and state transitions against the proposed rules. A tutorial/test must isolate its intended decision: check whether a simpler action can satisfy it without using the target mechanic. Label calculations separately from runtime proof.

For timing-sensitive designs, name the authoritative clock and units. Matching windows, automatic expiry and no-input outcomes must use the same time domain. Apply any calibration/offset transformation consistently to input selection, judgment and expiry; verify positive and negative offsets at both window boundaries so a valid input cannot be discarded before its corrected deadline.

## 3. Narrative and dialogue

Use when narrative is present, requested or being considered. Choose the form per beat via [60](references/60-design-decisions.md), from environment to staged reading. Select visual novel (VN) treatment when player-paced reading, performance or reinterpretation carries play. Protect ongoing control and shared attention. Neither branching nor a villain is compulsory. Scale N0–N3 to the task; a short scene does not require a production bible.
- **N0:** theme question, tone, player fantasy and dramatic promise.
- **N1:** canon/timeline, protagonist agency, antagonist's independent plan, chapter causality, character arcs and setup/payoff.
- **N2:** actual playable scenes, quests, dialogue, triggers, choices, flags, consequences and recovery paths.
- **N3:** coverage, continuity, voice, localization, read-aloud, native review and in-game verification.

When asked for a script or dialogue, write the actual text. A template, outline or promise to write later is insufficient. Report what remains a sample rather than claiming full-story completion.

For choice-driven drama connect beats through cause and cost: entry → goal → opposition → turn → choice → consequence → changed exit state. “Defeat Boss → next map” alone is not a causal arc. Define an antagonist's actions even if the player never intervenes; use an opposing force instead when the genre has no personified villain.

Track each speaker's desire, contradiction, rhythm, vocabulary, address terms and knowledge boundary at that story state. Write subtext through action and withholding. Give choices immediate feedback and meaningful later echoes; expose prerequisite flags and mutually exclusive outcomes. Replay every authored branch from its actual entry state. Track which evidence, items and knowledge each route produces; a later option cannot require an artifact absent on that route. Align scene-summary choices with the actual dialogue choices, and provide an explicit conversion/recovery if they differ. Check anonymized voice, read-aloud, function, skip, branch echo and continuity. Do not claim an independent or native review that did not happen.

For localization, preserve stable keys, glossary, facts, choice effects, placeholders and speaker intent. Adapt English for natural voice rather than mechanically translating Chinese. Show paired text when requested; compare each translation's mechanical cost and consequence, not just its literal nouns. Define count/plural and interpolation boundaries for placeholders. Report key/placeholder verification separately from editorial quality.

## 4. Technology-neutral project architecture

Do not silently select or lock an engine, language, framework or vendor. Use decision states **undecided / proposed / approved / locked**. Respect an approved stack; neutrality does not require reopening a settled choice.

Keep requirements in terms of behavior, state/data ownership, contracts and acceptance. For an open choice, compare plausible candidates against actual requirements, integration cost and tool capability; mark version/platform claims pending verification. Load technology-specific details only for a selected stack or an explicit comparison. Use [reference 56](references/56-technology-neutral-project-architecture.md) and its technology-profile schema when a formal decision record is useful.

## 5. Scope and AI deliverability gate

Before large batches or scope increases, inventory the current baseline and dependencies. Explore **reuse/merge/defer** before net-new content; there are no universal limits for maps, characters, quests, systems or documents.

Evaluate player value, uniqueness, content/asset cost, integration, context load, test surface and maintenance. Preserve the full vision while distinguishing committed scope from deferred ideas. Record increases, benefits, costs and any offsetting reductions; never silently delete approved content.

For solo/AI work, do not promise completion from “AI is fast.” Use the actual tools, task boundaries and verification capacity. Sequence P0–P3 slices with inputs, output paths, dependencies, owner/tool, acceptance, failure/recovery and exit criteria. Estimate ranges with confidence and unresolved risks. Use [reference 57](references/57-scope-and-ai-deliverability-management.md) for production baselines and major changes.

Before publishing a numeric plan, recompute every displayed subtotal, total, buffer and unit conversion from the actual rows. Compare committed work plus contingency with the stated available capacity; hypotheses still need correct arithmetic. Where a calculation tool is available, use it for these sums and retain the inputs/result. Distinguish computed totals from unmeasured task estimates.

## 6. External dependencies and rights

External libraries, services, editors, asset sources and tools are optional. Evaluate them only when a demonstrated project need cannot be met adequately by the current stack. Respect explicit user selections and approved technology. Do not install, purchase, connect an account, upload project data or migrate files merely to compare options.

Before recommending or adopting an external dependency, verify the exact version, first-party documentation, actual license scope, maintenance evidence, compatibility, dependencies, security, privacy, integration cost, export path and rollback. Separate verified facts, observed trial results and unknowns. Popularity and repository metadata are not proof of suitability. If current verification is unavailable, say so and provide the checks still required.

Distinguish learning a general design or engineering concept from reusing source code, assets, music, fonts, characters, maps, stories, dialogue, model weights or datasets. Each material type requires its own permission check. Public visibility, decompilation or an absent/unclear license does not grant commercial reuse rights. Prefer original implementation and original content when rights are unclear. See [52](references/52-external-tool-selection-and-rights.md) when an external selection or rights decision materially affects the project.

## 7. Conditional reference routing

Read only the modules needed for the task; do not load the full pack.

| User's actual feature/task | Read |
|---|---|
| Familiar prompt, originality, creative restraint or competitive counterplay | [62](references/62-original-play.md) |
| Finite quest paths, economy trials, sprite grid consistency, blind play or change regression | [63](references/63-play-evidence.md) |
| Feature selection, narrative form, multiplayer tradeoffs or build feedback | [60](references/60-design-decisions.md) |
| Creative identity, emotional arc, performance of a moment, sensory cohesion or player critique | [61](references/61-artistic-direction.md) |
| Audit applicability, platform decisions or manifest migration | [58](references/58-applicability-and-platform-contracts.md) |
| Document redundancy, historical residue or current-only developer handoff | [59](references/59-document-hygiene-and-current-baseline.md) |
| Boss visual identity and readable mechanics | [43](references/43-boss-visual-hierarchy.md), [47](references/47-boss-encounter-and-hunt-knowledge.md) |
| World-visible equipment, transport and VFX | [44](references/44-equipment-manifestation-and-combat-vfx.md) |
| Recurring event lifecycle and persistent recovery | [45](references/45-world-event-lifecycle-and-boss-resolution.md), [51](references/51-world-state-and-regional-recovery.md) |
| Enemy taxonomy and combat AI | [46](references/46-enemy-combat-identity-and-ai.md) |
| Approved region-exclusive companions/mutation | [48](references/48-regional-mythic-companion-and-mutation.md) |
| Narrative architecture, playable quests and coverage | [49](references/49-narrative-story-quest-production.md) |
| Dialogue voices and localization | [50](references/50-dialogue-voice-and-localization-qa.md) |
| Adaptive music for declared events/platforms | [53](references/53-adaptive-music-and-audio-state-machine.md) |
| Implementation evidence or repository maintenance | [54](references/54-engineering-verification-and-delivery.md), [55](references/55-task-routing-and-agent-workflows.md) |

References describe specialized contracts, not permission to override user canon. Event resolution uses the project's approved trigger, which may be a repair, quest or Boss victory. A permanent resolution must work from every prior state, clear active effects/timers and survive save/load. Turn-based telegraphs communicate turn/target information rather than real-time dodge windows. Approved platform identity and gameplay invariants remain consistent; resource budgets apply only to actual target platforms.

### Task routing

For non-trivial engineering/QA work, choose the relevant investigation, design, bug, refactor, prototype, measurement, evaluation or release route from reference 55. State a falsifiable definition of done, verify each useful slice, and inspect the final artifact. Use only available harness capabilities; work sequentially when appropriate. Never copy vendor-specific commands, model names, agent types, plugins or path conventions into the core workflow.

## 8. Verification and handoff

Keep a selected visual study distinct from a production asset, a measured live frame, a sequence review and a human trial. Include applicable state IDs, active design revision, sources, capacities, appearance tolerances and real controls. Both Forge tools accept the optional [visual sidecar](references/73-visual-targets.md#optional-exchange-file) alongside existing handoffs.

Run only applicable audits under `scripts/`; see the repository README for commands and `evals/README.md` for Skill evaluation. Schema/audit passes prove selected structural properties, not narrative appeal, fair mechanics, native fluency, balance, fun or performance.

For document revision, cleanup or developer handoff, follow [reference 59](references/59-document-hygiene-and-current-baseline.md): classify authoritative sources, summaries and generated views; scan redundancy/history, inspect evidence, edit a bounded plan, verify preserved contracts and regenerate dependents. Deliver current rules without obsolete names, superseded alternatives or revision debate. Keep necessary point-of-use constraints and intentional generated copies; similarity alone never authorizes deletion. Keep cleanup history outside the first-development document bundle. A cleanup request authorizes routine verified edits; do not repeatedly seek approval for reversible changes already in scope.

For a substantial delivery, within the requested format:
- State what changed and why, referencing canonical paths and affected dependencies.
- Include concrete artifacts/examples and acceptance results with method and limitations.
- Separate **complete, proposed, unverified, blocked and out of scope**.
- Distinguish structural checks, design/editorial review, paper simulation, human playtest and in-engine/device proof.
- Update authoritative sources in place and regenerate dependent views when authorized; list any unresolved conflicts.

For Skill maintenance, include a no-Skill comparison when assessing incremental value, distinguish first playable time from total rework, and freeze task prompts before tuning, compare baseline/candidate outputs with identical conditions, retain raw outputs and evidence-backed judgments, and run adversarial regression tests. Do not use keyword presence or a green structural CI as proof of generated-output quality.
