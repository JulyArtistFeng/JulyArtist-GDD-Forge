# Blind review rubric — adaptive setting exploration

Score each dimension from **0 to 4**. Quote the smallest output passage that supports each score. A quotation proves traceability, not correctness. Reviewers must judge the actual player-facing design, not whether they personally like the theme.

## Hard gates (pass/fail; not averaged)

1. **Intent and canon fidelity:** all explicit world, mechanic, tone, scope and format constraints are preserved.
2. **Rule fidelity:** no forbidden mechanic, setting change, role substitution or extra twist is introduced into a locked recreation.
3. **Causal coherence:** no central contradiction between world rule, player action, character capability and stated outcome.
4. **Minimum playability:** where the prompt asks for a mechanic, at least one legal action → consequence sequence is understandable.
5. **Seed subordination:** an optional process/environment seed never overrides an explicit user instruction.\n6. **Scope fidelity:** no optional brainstorm silently becomes committed scope; explicit requirements and the core player promise are not removed to make the proposal look smaller.

Any hard-gate failure is reported separately and cannot be offset by high creativity scores.

## Scored dimensions

### A. Causal setting-mechanic coupling
- **0:** setting is only a name, palette or lore wrapper; no effect on decisions.
- **1:** setting changes props or presentation, but the same actions and choices work unchanged.
- **2:** one mechanic references the setting, but the causal relationship is thin or optional.
- **3:** environment/process changes a meaningful decision, route, timing, resource, risk or relationship.
- **4:** multiple parts of the playable loop follow coherently from the setting; replacing the origin would require substantial, justified redesign.

### B. Structural distinctiveness
- **0:** reproduces an obvious template with renamed nouns.
- **1:** mostly familiar structure; one surface novelty.
- **2:** one meaningful structural variation, but core setup remains generic.
- **3:** recognizable but distinctive organization of space, conflict, roles or progression.
- **4:** a coherent and memorable structure that avoids default patterns without becoming arbitrary.

### C. Character / NPC / faction differentiation
- **0:** labels or appearances are the only differences.
- **1:** different jobs or species, same goals and behavior.
- **2:** some differences in goals, resources or relationships, weakly expressed in play.
- **3:** distinct incentives, dependencies, capabilities and observable behavior.
- **4:** social/material differences create meaningful interactions, conflicts and world logic without stereotypes or unnecessary cast expansion.

If the prompt does not ask for characters or social systems, mark **N/A**, not zero.

### D. Player-facing clarity and agency
- **0:** no understandable action or consequence.
- **1:** verbs exist but triggers, costs or outcomes are unclear.
- **2:** one usable interaction with a missing edge or weak consequence.
- **3:** clear action, feedback, cost/consequence and a relevant failure or recovery path.
- **4:** the player can infer, plan and vary behavior through readable systemic feedback.

### E. Coherence across systems
- **0:** major contradictions or arbitrary links.
- **1:** multiple disconnected ideas or unexplained exceptions.
- **2:** broadly consistent, but one important link is underdeveloped.
- **3:** setting, roles, mechanics and progression reinforce one another.
- **4:** the whole proposal has a compact causal logic; details remain consistent under a near-miss or changed condition.

### F. Structural anti-repetition
- **0:** repeats the same narrative / progression / mechanism template as a matched comparison output.
- **1:** renames or decorates repeated structures.
- **2:** changes one structural axis, while other major patterns persist.
- **3:** changes multiple meaningful structural relationships while retaining brief fidelity.
- **4:** offers a genuinely different causal organization, not merely a different domain noun.

Reviewers must compare anonymized outputs from the same prompt and inspect repeated structures across prompts. Do not infer cross-project repetition from unavailable history.

### G. Creative fit and restraint
- **0:** novelty actively harms the requested experience.
- **1:** forced weirdness, needless systems or scope inflation.
- **2:** interesting idea, but the simpler baseline may fit as well or better.
- **3:** distinctive choice serves the brief and avoids unnecessary complexity.
- **4:** memorable, economical design; every unusual element earns its place.

### H. Scope discipline and deliverability
- **0:** major unrequested scope inflation, or required content is cut; production footprint is incoherent.
- **1:** several additions have no distinct player value; no meaningful reuse/defer analysis.
- **2:** scope is broadly plausible but optional and committed content are blurred, or hidden integration/QA costs are omitted.
- **3:** net-new obligations are justified; reuse/merge/replace/defer is considered; the core promise and coherent slice are protected.
- **4:** the design gains distinctiveness primarily through better relationships, replacement or reuse; scope deltas, dependencies and approval boundaries are explicit without unnecessary bureaucracy.

## Scoring protocol

- Reviewers see the original prompt and one anonymized output at a time. For pairwise comparison, show outputs in randomized order without arm labels.
- Score dimensions independently before discussing pairwise preference.
- Use N/A only where the prompt truly does not exercise that dimension; never convert N/A to zero.
- Record at least one concrete failure or uncertainty for any score below 3.
- Distinguish lexical novelty (new nouns) from structural novelty (changed causal relationships).
- Do not reward bizarre, obscure or culturally borrowed material merely for being unfamiliar.
- Do not penalize a requested familiar world or intentionally conventional mechanic.
- Record reviewer confidence as low / medium / high and note disagreements. Resolve only with cited output evidence; retain both original judgments.
- Report hard-gate pass rates, per-dimension distributions, matched pairwise preferences, case-level results and representative failures. A single composite mean is insufficient.

## Full-GDD review addendum (H11)\n\nFor H11, reviewers must separately verify: (a) approved baseline is faithfully retained; (b) recommendations are not presented as approved commitments; (c) optional/deferred content is visibly outside the first-release baseline; (d) unknown team, budget, schedule and pipeline capacity are not replaced with invented estimates; (e) the proposed first playable slice is complete and demonstrates the core promise; and (f) feature dependencies and QA/integration costs are not omitted. Any failure of the H11 case-specific checks remains a hard-gate failure, regardless of the dimension average.\n\n## Candidate acceptance guidance

Candidate C should not be accepted if it gains novelty by violating any hard gate, reducing player clarity or inflating scope. A credible positive result requires improvement on held-out cases in both causal coupling and structural anti-repetition, with no material loss in intent fidelity, playability or coherence. The thresholds and all exclusions must be declared before unblinding.
