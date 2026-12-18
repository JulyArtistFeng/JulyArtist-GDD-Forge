# v7.2.0 research readiness report

**Status: NOT READY FOR RELEASE — experimental branch only.**

This report distinguishes repository engineering evidence from model-behavior evidence. A valid JSON suite, successful CI run or complete rubric does not demonstrate that a model follows the candidate instructions.

## 1. Baseline and hypothesis

The production baseline remains the exact distributed **v7.1.0** Skill. The historical setting pilot is retained in [SETTING-PILOT.md](../SETTING-PILOT.md). It contains 34 isolated short Chinese pitches on one model/configuration, one sample per cell, sequentially selected interventions and no independent human review. It provides diagnostic observations only; it does not prove a stable diversity improvement.

The v7.2.0 candidate tests whether autonomous creative-origin discovery can improve causal setting/gameplay fit and structural diversity while preserving explicit user intent, playability and production scope.

## 2. Candidate contents

Candidate C consists of the unchanged v7.1.0 snapshot plus exactly:

- [candidate-instruction.md](candidate-instruction.md): intent classification, creative-origin search, causal setting/mechanic coupling, social differentiation and anti-repetition checks.
- [scope-governor.md](scope-governor.md): a compact supplement that prevents ideas from silently becoming committed scope.

The existing [reference 57](../../references/57-scope-and-ai-deliverability-management.md) remains canonical for project-specific baselines, cost/dependency analysis, priorities and AI deliverability. The supplement deliberately avoids duplicating that system or introducing universal caps.

## 3. Frozen evaluation design

- 27 cases: 16 development and 11 held-out.
- Three arms: no Skill; exact v7.1.0; v7.1.0 plus the two experimental modules.
- Three independent samples per case per arm.
- Planned total: **243 outputs**.
- H11 is a full-GDD skeleton stress test. It checks approved baseline, recommended additions, optional/deferred content, unknown production capacity, complete core slice and delivery risks.
- Review is blind and rubric-led. Held-out outputs should receive two independent human reviews; disagreements and confidence must be retained.
- If candidate wording changes after any held-out generation, that held-out set is retired and must be regenerated from a newly frozen candidate.

See [README](README.md), [suite](suite.json), [rubric](rubric.md) and [run manifest](run-manifest.template.json).

## 4. Evidence ledger

| Evidence | Status | What it establishes |
|---|---|---|
| Historical 34-pitch pilot | Available; exploratory | Identifies failure patterns and motivates the hypothesis |
| Frozen 27-case suite | Prepared | Defines comparable tasks and held-out cases |
| Suite validator | CI passed on commit `f3c78514dc7829118a2401bc89235506a0e4ed89` | The complete existing quality matrix passed on Ubuntu/Windows with Python 3.12/3.13; the new suite-integrity step passed in each matrix job. [Run 50253034843](https://github.com/JulyArtistFeng/JulyArtist-GDD-Forge/actions/runs/50253034843). Checks case IDs, split counts, required groups and sample arithmetic only |
| Candidate and scope supplement | Prepared | Defines the experimental intervention |
| 243 isolated model outputs | **Not run** | No behavioral conclusion possible |
| Blind independent reviews | **Not run** | No quality or preference conclusion possible |
| H11 full-GDD assessment | **Not run** | No evidence of long-document scope stability |
| Cross-case structural repetition analysis | **Not run** | No claim of autonomous diversity possible |
| Production regression on actual GDD tasks | **Not run** | No claim of release safety possible |

Do not infer model behavior from the repository's structural CI. Do not create synthetic or hand-authored outputs and label them as model runs.

## 5. Release gates

v7.2.0 must remain research-only until all of the following are met:

1. CI passes on the exact candidate commit (the recorded full matrix pass above is for commit `f3c78514`; any later change must pass again).
2. All 243 outputs are generated from fresh isolated sessions under matched model/configuration settings, with prompt bytes, source hashes, model/version, settings and output hashes retained. If a setting is unavailable, record it as unknown.
3. Every held-out hard gate passes. Any failure requires diagnosis, a targeted candidate revision and a fresh complete held-out run.
4. Candidate C is non-inferior to v7.1.0 on intent fidelity, playability and coherence.
5. Blind reviewers find repeatable held-out improvement in causal setting/mechanic coupling and structural anti-repetition, not merely different nouns or themes.
6. Scope discipline is non-inferior: no silent scope inflation, arbitrary quotas, removal of approved requirements or loss of the core promise.
7. H11 demonstrates clean separation of approved baseline, recommended additions, optional/deferred content and unknown capacity; no unapproved idea leaks into committed scope.
8. Full-GDD and production-handoff regression checks show no material deterioration in dependencies, integration, QA, acceptance criteria or document consistency.
9. The final candidate is reviewed against the production Skill for duplication, instruction conflicts, context cost and routing clarity. Keep the production entry point concise.

A single average score cannot override a hard-gate failure. Report per-case distributions, reviewer agreement, failure examples and limitations.

## 6. Decision

**Current decision: continue research; do not publish v7.2.0 and do not merge the candidate into the production entry point.**

The next genuine release blocker is not another document or checklist. It is the execution and independent review of the frozen model experiment. Until that evidence exists, claiming that v7.2.0 is better or production-ready would be unsupported.

## 7. Free-tier execution probe (2026-12-18)

A text-only LLM candidate was identified in fal's live catalog: `fal-ai/bytedance/seed/v2/mini` (Bytedance Seed V2 Mini). Its schema supports text prompts and a configurable output token limit. The connected fal account's reported rate was **USD 0.0001 per 1,000 tokens**; this is a unit rate, not a total experiment quote.

A single controlled smoke-test submission was attempted with `free_only: true` to ensure no paid fallback. The provider rejected it before generation with HTTP 403, `balance_exhausted` / `top_up`. No prediction/job was accepted and no sample was generated. The connector explicitly says not to retry until the same account is funded. Therefore the model is not a usable free allowance for this account at present. The 243-sample experiment remains **0/243**. Do not switch to a paid endpoint or request payment without a separately approved budget.

## 8. OpenRouter execution harness (2026-12-18)

A resumable OpenRouter runner and manual GitHub Actions workflow have been added:

- `run_openrouter.py` executes one independent chat-completion request per case/arm/sample, records prompt/output SHA-256, provider response ID, model ID, timestamp and usage, and resumes by deduplicating completed keys.
- `.github/workflows/v7.2-openrouter-research.yml` runs up to 50 new samples per dispatch, restores prior artifacts and uploads the cumulative JSONL artifact.
- The repository quality workflow compiles the runner and validates the suite.

OpenRouter's current official free-model collection documents :free model variants at $0/token and a default 50-request/day cap (20/minute); the catalog is dynamic. A currently listed text-capable candidate is `z-ai/glm-5.3:free`. Pin the exact model ID for all three arms; `openrouter/free` is used only for a one-time calibration request; the concrete returned model ID is then pinned for all experimental generations. Sources: https://openrouter.ai/collections/free-models and https://openrouter.ai/docs/limits.

**Execution has not started.** The API key was created by the user but cannot be read from chat or configured by this agent. Before dispatch, the user must add it privately as the repository Actions secret `OPENROUTER_API_KEY`. No API key should be pasted into chat, source files or workflow inputs. The workflow defaults to `openrouter/free` for initial calibration and a 48-output batch; no manual dispatch inputs are required for scheduled runs. A free model's availability and rate limits can change between days.

## 9. Paired free-router execution design (2026-12-18)

The runner now uses `openrouter/free` only for a single calibration request, reads the concrete `model` returned by OpenRouter, writes it to `runs/openrouter/model-lock.json`, and pins that exact model for all A/B/C generations and subsequent batches. It refuses to mix outputs if an existing JSONL contains another model. The 48-sample batch size is a multiple of three, preserving complete paired A/B/C blocks. The response's actual model and provider are recorded per sample.

The workflow persists the JSONL and model lock to the research branch using the Actions token (contents:write), rather than relying on downloading artifacts from previous workflow runs. This makes subsequent runs resumable. The daily :free cap documented by OpenRouter is 50 requests; a calibration request plus 48 generations fits under that nominal cap, but prior failed requests may already have consumed today's allowance. A 429 or quota error must stop the batch and be resumed later; do not silently switch the locked model.

The code/workflow change is committed as `2f864549c70b1d2d4469053ff62b4a703e9cb8ce`. The initial run https://github.com/JulyArtistFeng/JulyArtist-GDD-Forge/actions/runs/50268074844 remained in progress with its generation step active, but its log blob and artifacts were not yet available through the GitHub connector. No sample count is credited until the committed JSONL is inspected. Current experiment count remains 0/243 until the JSONL is inspected.

## 10. Execution hardening and unattended continuation (2026-12-18)

- Fixed a resume-key ordering defect: task tuples are `(case, sample, arm)` while stored completion keys are `(case, arm, sample)`. The previous comparison would fail to recognize completed records and could repeat calls after interruption. The filter now compares `(t[0]["id"], t[2], t[1])`.
- Added workflow concurrency control to prevent duplicate simultaneous free-tier batches.
- Added a daily scheduled run at 03:17 UTC. The scheduled workflow uses the pinned model lock and default 48-output batch; after the initial batch, later runs resume from the JSONL persisted to the research branch.
- The old long-running run predates the concurrency guard and may continue independently; newer runs are serialized/cancelled by the group policy. Do not count or merge output until the JSONL passes `validate_results.py`.
- The blind-review rubric and anonymous packet builder are in place. They are tools only; no human/model blind scores have been generated yet.
- Current confirmed model-output count remains **0/243**. The experiment is not ready for v7.2.0 release.
