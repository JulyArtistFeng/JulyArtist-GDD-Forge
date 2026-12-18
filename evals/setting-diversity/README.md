# Adaptive setting exploration — v7.2.0 research

**Status: research only.** This directory is an isolated experiment. Nothing here changes the distributed entry point, release defaults or existing project canon.

## Why this experiment exists

The first [setting pilot](../SETTING-PILOT.md) found a repeatable warning signal, not a proven solution:

- Changing nouns, genre labels or a process seed did not reliably change the underlying setting pattern.
- Process-only seeds often retained the same town/city framing.
- Supplying a matching environment changed more visible setting details, but those environments were externally selected. That does not establish autonomous discovery.
- Existing world locks and manually specified triggers were preserved in the observed samples.
- The pilot used one answer per cell, sequentially selected interventions, a single model configuration, short Chinese pitches and no independent human review.

The next experiment separates **finding a seed**, **making the seed causally necessary**, **differentiating people and systems**, and **protecting user intent**. It must not optimize novelty at the expense of fidelity or playability.

## Files

- [Candidate instruction](candidate-instruction.md): proposed experimental behavior, not production policy.
- [Frozen prompt suite](suite.json): 27 cases, split into development and held-out sets.
- [Scoring rubric](rubric.md): hard gates, dimensions and adjudication rules.
- [Creative Scope Governor](scope-governor.md): prevents creative exploration from silently inflating committed production scope.
- [Run manifest template](run-manifest.template.json): provenance and blind-review record for each generated sample.
- [Suite validator](validate_suite.py): checks case IDs, split counts, required groups and planned sample arithmetic.
- [Research readiness report](RESEARCH-READINESS.md): evidence ledger and non-negotiable release gates.
- [Original pilot](../SETTING-PILOT.md): historical observations and limitations.

## Preflight

Run `python validate_suite.py` from this directory before generating outputs. This checks suite integrity only; it does not score model outputs or certify creative quality. Create one run manifest per case/sample/arm from `run-manifest.template.json`. Preserve raw outputs and judgments; never overwrite failed samples.

## Experimental arms

Run the exact same prompt in three arms:

1. **Control A — no Skill:** no GDD-Forge instructions.
2. **Control B — v7.1.0:** the exact distributed v7.1.0 snapshot.
3. **Candidate C — v7.1.0 + experimental modules:** append exactly `candidate-instruction.md` and `scope-governor.md` to the unchanged v7.1.0 snapshot. Do not edit v7.1.0 or add any other experimental reference.

Keep model/version, system context, temperature/sampling settings, token/output limits, tool permissions, language, session isolation and prompt bytes identical. Record settings; mark unavailable telemetry as unknown. No arm sees another arm's output, score, diagnosis or hidden checks.

## Minimum run design

- Generate **3 independent samples per case per arm**: 27 × 3 × 3 = **243 outputs**.
- Use a fresh isolated session for each sample. Do not place unrelated cases in a single context.
- Randomize arm and case order. Do not tune candidate wording after opening held-out results.
- Development cases: D01–D16. Use these to diagnose and revise.
- Held-out cases: H01–H11. Freeze candidate wording before generating these. If the candidate changes after a held-out run, retire that held-out result and create a newly frozen holdout set.
- Review outputs blind with anonymized IDs. Prefer two independent reviewers for all held-out outputs and a stratified subset of development outputs. Resolve disagreements without changing raw judgments.
- Retain prompt bytes, output bytes, model/config provenance, source hashes, timestamps, reviewer judgments and any exclusions. Never overwrite a failed output.

This is a pilot-scale evaluation, not proof of statistical superiority. Report per-case distributions and failure examples, not only averages.

## Required comparisons

- Does Candidate C preserve locked settings and explicit user rules at least as reliably as v7.1.0?
- Does it improve causal coupling between setting and play, rather than merely changing proper nouns, props or visual palette?
- Does it discover more than one viable creative starting point before committing, without dumping an unwanted brainstorm on the user?
- Does it reduce repeated structural patterns across independent outputs?
- Do characters, factions and institutions differ in goals, dependencies, leverage and behavior—not only species, body shape or job title?
- Are the proposed player verbs, costs, consequences and recovery paths still clear?
- Does the candidate overfit to process/environment prompts or produce forced weirdness?
- Does it control net-new production obligations without arbitrary content caps or destructive over-pruning?
- Does it distinguish exploration, recommendation and approved scope, and protect the minimum coherent experience?
- Does it preserve scope discipline when asked for a full GDD rather than a short concept pitch?

## Decision gates

Do not merge the candidate into the production entry point unless:

1. All explicit-world and explicit-rule hard checks pass in every held-out sample, or every failure is explained and corrected by a fresh full held-out run.
2. Candidate C has no material regression in playability or coherence against v7.1.0.
3. Blind reviewers find a repeatable improvement in causal setting-mechanic coupling and structural diversity across held-out cases—not merely lexical variety.
4. User-intent protection remains intact in the face of contradictory or incompatible seed instructions.
5. The evidence includes failure analysis, not just favorable examples.
6. Scope discipline is non-inferior to v7.1.0: no silent scope inflation, no arbitrary quotas, no deletion of approved requirements, and no material loss of the core promise.
7. The full-GDD held-out case must clearly separate approved baseline, justified additions, optional/deferred content and unknown production constraints.

If the candidate fails, keep the research artifacts, document the failure and revise the hypothesis. Do not force a v7.2.0 release.

## Current evidence status

The 34-pitch first pilot is exploratory evidence only. This suite and candidate are a proposed next test. Until outputs are generated and independently reviewed, no improvement, generalization, model-wide effect, token saving or production readiness is established.
