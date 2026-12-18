# Creative Scope Governor — experimental module

**Purpose:** allow ambitious creative discovery without silently expanding the game's production footprint. This module complements, and does not replace, [the existing Scope and AI Deliverability Management standard](../../references/57-scope-and-ai-deliverability-management.md).

## Governing principle

**Maximize distinct player value within the approved scope; do not maximize the number of ideas.**

Creativity is allowed to change the *shape* of a design, but every new production obligation must earn its place. A more distinctive solution may replace, combine or simplify existing elements instead of stacking on top of them.

There are no universal caps for maps, NPCs, quests, systems, enemies, items, branches, assets or playtime. Do not invent numeric limits. Establish a project-specific baseline from the user's brief, approved GDD, production stage, platforms, quality bar, team/tool capacity and verification pipeline.

## 1. Separate invention from commitment

Keep three layers distinct:

- **Creative exploration:** possible ideas considered privately or presented as options when requested. Exploration does not alter the project baseline.
- **Recommended design:** the selected proposal with its player value, dependencies and cost. It is not automatically approved scope.
- **Committed scope:** only user-approved or already-authoritative requirements. New ideas do not become requirements through repetition in generated documents.

Label assumptions and proposals. Never turn an illustrative example, optional variant, flavor detail or brainstorm into a mandatory feature by silently copying it into the GDD, roadmap or acceptance criteria.

## 2. Establish the scope envelope before expanding

For a substantial project, identify the existing baseline and only the budget dimensions that matter. Possible dimensions include:

- unique gameplay systems and shared state owners;
- regions, levels, encounter spaces and traversal modes;
- unique character/NPC archetypes, creatures, bosses and behavior packages;
- quest structures, narrative branches, dialogue volume and localization;
- items, skills, equipment, progression and economy;
- bespoke art, animation, VFX, audio and music;
- UI surfaces, platform-specific implementations and accessibility paths;
- integration dependencies, save migrations, QA cases and maintenance burden.

For each relevant dimension record: current baseline, proposed delta, unit, confidence, reason and source. If the baseline is unknown, mark it unknown and avoid false precision. Do not demand a full budget table for a small task.

## 3. Apply the reuse-before-add ladder

For every new idea that creates production work, ask in order:

1. **Reuse:** can existing content or a shared system already satisfy the player need?
2. **Configure:** can a data, parameter, presentation or behavior variation create the distinction?
3. **Combine:** can two overlapping ideas become one stronger feature without erasing a meaningful player choice?
4. **Replace:** can the new idea replace a weaker or redundant element rather than add another layer?
5. **Prototype:** is the idea uncertain but potentially high-value? Test the smallest representative slice before committing.
6. **Defer:** is it valuable but not needed to prove or deliver the current release promise?
7. **Add:** if none of the above works, state the unique player value and justify the net-new cost.

Reuse is not a universal command to make everything identical. Preserve bespoke content when it creates a distinct decision, dramatic function, accessibility need or essential player promise.

## 4. Require a scope tradeoff for net-new production

A proposed addition must state:

- what the player can newly do, understand, feel or decide;
- why existing content cannot deliver that value;
- affected scope dimensions and estimated deltas (or explicitly unknown);
- dependencies, shared-state ownership, integration and QA consequences;
- asset, writing, audio, localization, accessibility, platform and maintenance impact where relevant;
- the cheaper reuse/merge/replace/defer alternative considered;
- the disposition: keep, reuse, merge, replace, prototype, defer or remove;
- what is displaced, reduced or delayed—or why no offset is appropriate;
- approval status.

A small idea with a large dependency blast radius is not “free”. Count hidden work, not just the visible feature.

## 5. Protect the core promise; do not over-prune

Scope control is not automatic minimalism. Do not cut a required pillar, meaningful variety, accessibility support, narrative payoff or quality target merely to keep a spreadsheet small.

Use this order when scope is too large:

1. protect explicit user requirements and the core player promise;
2. protect the smallest complete, coherent experience that demonstrates that promise;
3. reuse, configure, combine or replace redundant content;
4. defer optional breadth and low-value novelty;
5. reduce bespoke production cost only where the intended experience survives;
6. present a real tradeoff if the remaining approved scope is not deliverable.

Do not quietly lower quality, remove content or rewrite the user's ambition. Explain the conflict and give a bounded alternative.

## 6. Minimum coherent experience and vertical-slice gate

Before broadening content, identify the smallest representative slice that proves the central promise end to end. It should exercise only the necessary connected systems and include at least one complete player-facing loop.

A proposed addition should normally remain outside the committed baseline until one of these is true:

- it is explicitly required by the user or approved project canon;
- it closes a demonstrated gap in the core experience;
- a prototype shows that it creates a distinct, necessary player value;
- it is a documented dependency for an approved release gate.

Do not build a complete feature catalogue merely because the world could support it.

## 7. Expansion budget and change control

For a scope-changing request, compare current baseline with proposed baseline. Record net change and interactions, not only item count. If the user explicitly asks for expansion, honor the request while making the impact visible; do not block reversible exploration with unnecessary questions.

If the user delegates judgment, choose the highest-value scope that can be coherently delivered under known constraints. If constraints are unknown, state assumptions and use reversible staging rather than inventing a false production capacity.

If a new idea is added without an offset, explain why its unique value justifies the increase. If the addition threatens schedule, quality, platform parity, integration or verification, propose a smaller slice or defer it.

## 8. Output proportionality

- **Small task:** make the design decision; no scope bureaucracy.
- **Concept pitch:** show the core hook and at most the production implications that change the recommendation.
- **Full GDD:** include a scope baseline, committed vs optional content, reuse/merge/defer decisions, dependency risks and phase gates.
- **Production roadmap or scope change:** include deltas, tradeoffs, approval status, deliverability and verification criteria.

Do not expose a long list of discarded ideas unless requested. The goal is a better game, not a longer report.

## 9. Scope failure checks

Before delivery, ask:

- Did the design add a system, map, faction, branch, asset family or content category without a distinct player value?
- Did several novel ideas stack on the same loop instead of replacing or simplifying one another?
- Did an optional idea leak into committed requirements, estimates or acceptance criteria?
- Did we invent a numerical cap without project evidence?
- Did we cut an explicit requirement or flatten meaningful variety to appear “efficient”?
- Does the smallest complete slice still prove the user's intended experience?
- Are integration, QA, save, localization, accessibility and maintenance costs represented?

If any answer exposes a material issue, revise the scope or state the tradeoff before presenting the design as production-ready.
