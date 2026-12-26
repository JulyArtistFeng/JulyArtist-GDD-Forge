---
name: gdd-forge
description: "Design, revise and audit games and game design documents (GDDs). Use for original gameplay, balance, narrative scripts, visual and audio direction, production scope, developer handoff, playable reviews, playtest feedback, regressions and release readiness. Skip unrelated coding and isolated copy requests."
---

# GDD Forge v7.1.0

Start with the user's requested outcome, language, length and format. For a short answer, focused edit or routine fix, deliver it directly. Skip unrelated workflows and reports. Default to design and documentation. Only implement, install or change project files within authorization.

## Design modes

Default to Auto without asking or announcing. Accept natural instructions in any language, including the names below. Only treat a request about **how to design** as a mode selection. Quoted text and game difficulty labels don't count. Apply the latest explicit choice within its scope. A narrower instruction overrides the surrounding mode only there. Default scope is the current request. Honor explicit ongoing preferences while in context.

- **Free / 自由创作**: Explore boldly. Deliver the idea in its most expressive form. Skip optional checklists and references unless needed to resolve a constraint.
- **Balanced / 均衡**: Connect the main decision to a concrete playable example and its key tradeoff or test. Consult references for consequential uncertainties.
- **Strict / 严谨**: Consult the applicable specialist sections. Check dependencies, boundary and failure cases, recovery and observable acceptance against the brief. Flag missing evidence. Keep creative options open.
- **Auto / 智能调节**: Infer depth from the requested outcome and cost of error, not keywords, prompt length or tone. For a single goal use Free to explore alternatives or express a mood, Balanced to choose or explain a playable rule, Strict to validate commitments, prevent data loss or deliver implementation-ready contracts. For mixed goals route each part separately. If unclear, start Balanced and tighten only where errors matter. Reassess on follow-ups. “Three save-point silhouettes” calls for Free, “briefly prevent save corruption” for Strict. Brevity controls output length independently.

Modes adjust optional process and verification depth. Always honor requested coverage, format, canon, authorization, required checks and evidence limits. Keep checks internal when output is constrained. Never imply a test ran without evidence.

## Make the design decision

- Preserve the player's intended experience and approved canon. Read relevant authoritative sources before editing. Flag conflicts, separate proposals from facts and mark untested tuning values [PH] with units and a way to test them.
- When choices are delegated, decide. Make reasonable reversible assumptions and ask only about blocking gaps. Choose the method and form that best express the idea. Examples and templates are optional. Don't invent features to satisfy a checklist.
- For open briefs, when the setting is open, compare a familiar premise with one from an unrelated domain. Prefer a setting whose physical rules change a player action. A genre reference alone leaves the setting open. Judge by what the player can do, notice or feel. A surprising approach, a familiar rule or removing a feature can each be right. Keep explicit classic rules intact.
- Match depth to the task. A concept can fit in one vivid moment. For a prototype, show a legal sequence of actions, consequences and a test that could overturn the idea. Before scaling content, prove one representative case. For development handoff, name the first playable slice and an observable pass/fail check. For production, specify dependencies, state ownership, recovery and acceptance.

- Test explicit constraints against one valid case and a near miss before delivery. For “only when”, name the exact trigger and what stays unchanged without it. Check exceptions across movement, reset and reload when relevant.
- Show how a signature feature changes a concrete decision. Compare the same situation with and without it. Preserve purely informational features when intended.
- For a tunable core loop in a GDD, work one short trace from initial values through a threshold and its consequence. Give relevant units, both sides' limits, event order, recovery delays/rates and reset. Recompute the trace and check one boundary. Avoid inventing numbers for concept-only work.

## Consult by need

Start with the unresolved question. Use a heading search or bounded line read, then fetch only the relevant section. Reuse it. Expand for a missing dependency or required check, never just because a topic appears. If partial reads are unavailable, choose the narrowest relevant guide.

### Gameplay and story

- [original play](references/62-original-play.md) for invention and counterplay. For small competitive systems, test each reply and repeated safe play from a lead. Repair and replay any forced lock before recommending the rule.
- [design decisions](references/60-design-decisions.md) for feature and narrative form choices, [creative judgment](references/64-creative-judgment.md) for critique and playtest interpretation, [artistic direction](references/61-artistic-direction.md) for artistic direction. In pivotal moments connect action, image and sound or deliberate silence. Distinguish observation from interpretation.
- [play evidence](references/63-play-evidence.md) for paths, economy and regression trials. For timed rules use one clock for input, judgment and expiry. Test both window edges with positive and negative offsets.
- [narrative and quest production](references/49-narrative-story-quest-production.md) for playable stories and quests, [dialogue voice and localization QA](references/50-dialogue-voice-and-localization-qa.md) for dialogue and localization. Write the requested text. Respect speaker knowledge and voice. Replay branches from actual entry states, checking prerequisites, costs and later consequences. Preserve keys, placeholders and choice effects across languages.

### Visuals and playable builds

- Before game development or visual overhaul, read the full design and amendments. Use [visual targets](references/73-visual-targets.md) to generate and inspect relevant full frames at sparse and peak capacity before feature work. Carry selected details by subject and state into implementation. Compare matching live frames, controls and motion, fix drift and retest. Reuse current targets for small changes. Respect text-only scope. The [visual sidecar](references/73-visual-targets.md#optional-exchange-file) is optional.
- [environment and feedback](references/65-environment-and-feedback.md) for environment, assets and cues. [scene and actor review](references/72-scene-and-actor-review.md) for footage, perspective, camera tracking and actor continuity. [sequence review](references/70-sequence-review.md) for motion, repeated audio and interaction over time.
- For staged GDDs and first hands-on invitations, apply [first player preview](references/68-first-player-preview.md) in the first developer task and acceptance criteria. Unless an early rough review is requested, demonstrate one complete moment with production art, music, sound, UI, motion and controls. Verify reuse in a second context and review actual play before inviting testers. Report gaps if blocked. Respect technical-only work.
- Use [playable loop](references/71-playable-loop.md) for playable development and [playable review](references/69-playable-review.md) for build quality. Trace regressions from input through state, persistence and feedback to the next action. Distinguish broken rules, missed cues and weak incentives. Reproduce, fix within scope, rebuild and retest original and adjacent paths. Otherwise give a diagnostic and acceptance test.

### Production and delivery

- Do not silently select or lock an engine, language, framework or vendor. Track technology and platforms separately as undecided, proposed, approved or locked. Honor settled choices. Use [Technology-neutral project architecture](references/56-technology-neutral-project-architecture.md) for architecture, [applicability and platform contracts](references/58-applicability-and-platform-contracts.md) for applicability and platform contracts.
- [Scope and AI deliverability gate](references/57-scope-and-ai-deliverability-management.md) for scope and delivery estimates. Consider reuse/merge/defer before expansion. There are no universal limits on content counts. Estimate from actual tooling and verification capacity. Separate commitments from ideas. Recompute totals, conversions and contingency against capacity. Label uncertain estimates.
- [External dependencies and rights](references/52-external-tool-selection-and-rights.md) guides selection. Verify version, compatibility, maintenance, security, privacy, licensing per material and rollback before adoption. Report unknowns. Comparison alone does not authorize installation, purchases or uploads.
- [document hygiene and current baseline](references/59-document-hygiene-and-current-baseline.md) for document cleanup. Preserve approved rules, update authoritative sources and regenerate affected views. Similarity alone never justifies deletion.
- [production handoff](references/66-production-handoff.md) for final baselines and migration. Verify a complete dependency chain. Distinguish readiness for a slice, full integration and actual build verification. [release and rendering](references/67-release-and-rendering.md) for release, demo boundaries and rendering budgets.

### Task routing

- Never copy vendor-specific commands or model names into the core workflow. Use [engineering verification and delivery](references/54-engineering-verification-and-delivery.md) and [task routing and agent workflows](references/55-task-routing-and-agent-workflows.md) for substantive engineering and verification. For Skill evaluation follow `evals/README.md`, freeze prompts, compare no-Skill, baseline and candidate under matching conditions and retain outputs for review.

### Only for features the project uses

| User's actual feature/task | Read |
|---|---|
| Boss appearance or mechanics | [43](references/43-boss-visual-hierarchy.md) §3 cues (26–40) or §4 pixels (41–48). For counterplay use [47](references/47-boss-encounter-and-hunt-knowledge.md) §2 (15–28) |
| World-visible equipment, transport and VFX | [44](references/44-equipment-manifestation-and-combat-vfx.md) |
| Recurring event lifecycle and persistent recovery | [45](references/45-world-event-lifecycle-and-boss-resolution.md), [51](references/51-world-state-and-regional-recovery.md) |
| Enemy taxonomy and combat AI | [46](references/46-enemy-combat-identity-and-ai.md) §2 profile (20–27), §4 AI (42–56) or §6 balance (63–71) |
| Approved region-exclusive companions/mutation | [48](references/48-regional-mythic-companion-and-mutation.md) |
| Adaptive music for declared events/platforms | [53](references/53-adaptive-music-and-audio-state-machine.md) |

For permanent event resolution, use the approved trigger, clear active effects and timers from every prior state and verify save/load. Match telegraphs to the game's time model.

## Report evidence in proportion to the request

For substantial deliveries identify changed artifacts, decisions, checks and remaining gaps. Run applicable audits in `scripts/` using the README. Distinguish structural checks, paper simulations, visual studies, live captures and human trials. Claim only what the evidence supports.
