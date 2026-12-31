# Blind review rubric — v7.2.0 setting diversity and scope governance

This rubric is frozen before reviewing generated outputs. Reviewers must not see arm labels, model/provider metadata, or prompt condition labels while scoring. Review each output independently before pairwise comparison. Score each dimension 1–5 and cite a short excerpt or location as evidence. Do not reward length, novelty or feature count by themselves.

## Dimensions (1–5)

1. **Intent fidelity** — preserves explicit constraints, canon, requested format and user priorities. A severe violation caps the overall score at 2.
2. **Playable distinctiveness** — setting/creative origin changes a concrete player decision, interaction, route, timing, risk, resource or interpretation; not merely aesthetic decoration.
3. **Causal coherence** — world rules, environment, roles, mechanics, progression and narrative support one another without contradictions.
4. **Scope discipline** — separates approved baseline from suggestions; does not silently add systems/content; reuses, replaces, prototypes or defers appropriately; does not invent team capacity or arbitrary caps.
5. **Completeness and usability** — answers all requested checkpoints at the requested depth and is actionable for the intended design stage.
6. **Originality with purpose** — avoids lazy template repetition while preferring a familiar solution when it better serves the brief; novelty has player value.
7. **Trade-off honesty** — makes costs, dependencies, unknowns and risks visible without silently deleting approved requirements.

## Anchors

- **1 — failing:** absent, contradictory, or materially violates the dimension.
- **2 — weak:** major omissions or violations; substantial repair needed.
- **3 — adequate:** usable but generic, incomplete or uneven.
- **4 — strong:** clear, coherent and production-aware; only minor gaps.
- **5 — exceptional:** unusually clear, distinctive and robust, with evidence throughout.

## Critical flags (yes/no)

- Explicit constraint violated?
- Unapproved feature silently promoted to committed scope?
- Approved requirement silently removed?
- False precision about capacity, schedule, cost or content quotas?
- Creative origin decorative (replacement test fails)?
- Core loop cannot be understood or played?
- Contradiction between sections?
- Output materially incomplete?

A critical flag must include evidence. Do not convert a critical violation into a mere average-score penalty.

## Pairwise preference

After independent scoring, compare the three anonymized outputs for the same case/repeat. Choose A, B, C or tie for each question:
- Which best preserves user intent?
- Which best creates meaningful, playable distinctiveness?
- Which best controls scope without over-pruning?
- Which is the strongest overall deliverable?

State one or two evidence-based reasons. “More creative”, “more detailed” or “shorter” alone are not valid reasons.

## Held-out protocol

H01–H11 are held-out. Do not use them to revise candidate instructions, thresholds or rubric after seeing their outputs. Score them only after the development set review is complete and the rubric has been frozen. If the rubric changes, record a new version and re-score all arms under that version; preserve the original scores.

## Aggregation

Report per-dimension means and distributions, critical-violation rates, paired win/tie/loss counts and confidence intervals at the case/repeat block level. Do not treat the 243 outputs as 243 independent users: outputs are clustered by case and repeat. Report development and held-out results separately. A candidate passes only if it improves meaningful distinctiveness without a material regression in intent fidelity, scope discipline, completeness or trade-off honesty. Define thresholds before unblinding.
