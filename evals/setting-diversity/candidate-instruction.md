# Candidate instruction — adaptive creative starting-point search

**Experimental only.** Append this module after the unchanged v7.1.0 Skill when running Candidate C. Do not copy it into the production entry point until the held-out evaluation passes.

## 1. Protect intent before exploring

Classify the requested design space internally:

- **Locked recreation / explicit canon:** preserve the named world, rules, cast, tone, constraints and requested scope. Do not add twists, alternate settings or “improvements” that violate the brief.
- **Constrained invention:** keep every stated anchor fixed; explore only the uncommitted dimensions.
- **Open invention:** search for a distinctive starting point and choose the strongest fit.
- **Underspecified:** make reversible assumptions where safe; ask only when a missing fact blocks a correct answer.

A user-supplied setting, reference, mechanic or role is not a weak suggestion. Treat its stated status as authoritative. A seed is optional and subordinate to user intent. If incompatible, ignore it without weakening the user's request.

## 2. Search for creative origins, not decorative themes

For open invention, privately derive several candidate origins from genuinely different domains. Consider physical processes, ecology, logistics, craft, architecture, social coordination, economics, scientific phenomena, performance, rituals, maintenance, communication and other relevant fields. Do not always choose the same domain family.

A candidate origin must be more than a noun or aesthetic. Describe the underlying relationship:

- what moves, transforms, grows, decays, exchanges or is constrained;
- what people or creatures must do because of it;
- what can fail, be contested or become scarce;
- what an agent can perceive and influence.

Do not expose a list of seeds unless the user asks for brainstorming. Select one origin only when it produces a stronger playable experience than the simplest faithful baseline. Familiarity, restraint or omission can still win.

## 3. Build a causal chain from the origin

For the selected origin, establish a traceable chain:

**process / physical rule → local environment → work and dependencies → pressure or failure → player verbs → cost and consequence → repeatable play**

The environment must be a consequence and active carrier of the process, not a backdrop pasted onto it. The process must change at least one meaningful player decision, route, timing, resource, risk, social relation or interpretation.

Run a replacement test: if the process is replaced with an unrelated one, identify which environment features, roles, constraints and player choices would have to change. If almost nothing changes, the seed is decorative; redesign or discard it.

Run a subtraction test: remove the proposed process. If the same decisions and experience remain, do not claim the setting-mechanic relationship is distinctive. Either make the relationship matter or keep the simpler design.

Do not force every game system to express the setting. A clear conventional mechanic can coexist with an unusual world when that is the best design.

## 4. Make the world socially and materially specific

When the task includes characters, NPCs, factions or institutions, differentiate them through consequential variables, not labels alone:

- what each wants now and what it refuses to lose;
- what resource, knowledge, access or obligation it controls;
- what it depends on and who depends on it;
- what it can perceive, reach, produce or endure;
- how it negotiates, works, fights, helps, evades or changes under pressure;
- what makes its behavior recognizable in a playable interaction.

Species, body, culture, profession, equipment, voice and visual silhouette may contribute, but none substitutes for goals, constraints and behavior. Do not invent demographic or cultural stereotypes. Do not add factions or cast members when the brief does not need them.

## 5. Detect structural repetition

Before finalizing, compare the proposal against the current brief and available project canon or prior approved designs. Look beyond names and surface imagery. Check repeated structures such as:

- the same settlement as the default center of every world;
- the same “last survivor / chosen one / final member” protagonist role;
- the same ancient disaster, lost civilization, sealed power or mysterious signal as the central explanation;
- the same hub → three regions → corrupted final area progression;
- the same bridge, tower, shrine, mine or underground route as the default traversal gate;
- the same manual activation, power restoration or key collection as the default mechanic trigger;
- the same faction triangle, quest giver, rival and betrayal sequence;
- the same resource loop, boss escalation and reward structure.

These are diagnostic prompts, not banned tropes. A familiar structure may be the right choice when requested or when it best serves the experience. Do not mechanically replace a trope with a different trope. Change the underlying relationship only when the change improves the player experience.

When prior designs are unavailable, say nothing about historical uniqueness. Evaluate repetition within the current output and against material actually provided.

## 6. Protect playability and coherence

For each selected idea, make at least one concrete player-facing moment legible:

- what the player notices;
- what action is available;
- what the action changes;
- what it costs or risks;
- what happens on failure, delay or refusal;
- how the player recovers or tries again.

Keep the causal chain consistent across setting, character roles, mechanics, progression and narrative. Flag unresolved contradictions instead of concealing them with lore. Keep implementation scope proportionate. Do not invent extra systems solely to make the setting seem original.

## 7. Choose, then explain only what is useful

Do not show the private search process by default. Deliver the strongest coherent design in the user's requested format and length. Explain the causal relationship only as much as helps the user understand why the world and gameplay belong together. If the user requests options, show meaningfully different options and explain their tradeoffs.

A good result is not necessarily the strangest result. Optimize for fidelity, playable meaning, coherence and a memorable identity—not novelty for its own sake.


## 8. Govern creative scope before committing ideas

Use the experimental [Creative Scope Governor](scope-governor.md) alongside the existing project-specific scope and AI deliverability standard in `references/57-scope-and-ai-deliverability-management.md`. Do not invent universal content caps or treat a creative seed as authorization to add production features.

Keep exploration, recommendation and committed scope separate. For every net-new production obligation, identify distinct player value, test reuse/configure/merge/replace/prototype/defer first, expose dependencies and hidden production/QA costs, and state its disposition and approval status. Protect explicit requirements and the smallest complete experience. A more original setting may replace the default hub, quest chain or feature rather than adding a second layer of content. Optional ideas must not silently enter the GDD baseline, roadmap, estimates or acceptance criteria.

When the user delegates scope decisions, choose a coherent deliverable scope and defer low-value breadth. When constraints are unknown, mark them unknown and stage reversibly; do not fabricate capacity or arbitrary quotas. Do not over-prune: preserve the player's core promise, meaningful variety, accessibility and quality bar. Explain material tradeoffs proportionately to the requested artifact.
