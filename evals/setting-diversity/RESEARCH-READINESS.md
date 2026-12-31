# v7.2.0 research readiness report

**Supplemental coverage update** — [Run 52951295593](https://github.com/JulyArtistFeng/JulyArtist-GDD-Forge/actions/runs/52951295593) returned five complete D12 responses (B repeats 1–2 and C repeats 1–3) after a gateway failure in run 52950720849. All five stopped normally under the original 16,384-token ceiling. The frozen ledger remains 238/243. The separate supplement brings verified coverage to 243/243 across 81 blocks. Run python evals/setting-diversity/test_research.py to check both datasets. Coverage does not imply quality approval. [Model blind review](MODEL-BLIND-REVIEW.md) finished. The held-out improvement gate failed. Human review remains separate and pending.

### Independent human review

Run python evals/setting-diversity/human_review.py OUTSIDE_REPOSITORY in the repository root with a new destination. Give each reviewer only their own ZIP. Keep both private JSON mappings with the custodian. Each reviewer sees each arm in each position once per case across the three repeats. Every item changes position between reviewers. Lock independent scores before comparison and development before held-out. Preserve both sets of evidence and disagreements. This packet does not change the model-only decision.

### Original checkpoint

**Status: NOT READY FOR RELEASE — experimental branch only.**

This report distinguishes repository engineering evidence from model-behavior evidence. A valid JSON suite, successful CI run or complete rubric does not demonstrate that a model follows the candidate instructions.

## 1. Baseline and hypothesis

The frozen experiment baseline is the exact distributed **v7.1.0** Skill. The historical setting pilot is retained in [SETTING-PILOT.md](../SETTING-PILOT.md). It contains 34 isolated short Chinese pitches on one model/configuration, one sample per cell, sequentially selected interventions and no independent human review. It provides diagnostic observations only; it does not prove a stable diversity improvement.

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
| 243 isolated model outputs | **87 verified at 824f140, collection in progress** | No behavioral conclusion possible |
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

## 8. Pilot audit and matched run (2026-12-21)

Run 50268978517 stopped on the daily free quota (HTTP 429). The nine zero-cost records in runs/openrouter/samples.jsonl include five at the 4096-token ceiling. Each of the three blocks has at least one such response. Finish reasons were unavailable. Preserve all nine as diagnostics and exclude the entire pilot from comparisons.

The new dataset is runs/openrouter/matched-16k.jsonl. All arms share a 16384-token limit, temperature 0.7 and the original locked free model. The original sources and prompts remain frozen. Generation visits development cases first. Every checkpoint may contain an interrupted block. Only the full validator can admit data to blind review. Run validate_results.py on the new dataset without flags before scoring. A provider stop still requires semantic review for completeness.

Research pushes trigger batches. The previous branch-only schedule did not establish daily execution. A new batch can be requested by updating resume.txt on this branch after checking the prior job. Never retry a daily quota error on the same quota day. Keep blind keys private and use reviewers who have not inspected the arm-labelled repository data.


## 9. Recovery at the 87-record checkpoint (2026-12-26)

[Run 50962560956](https://github.com/JulyArtistFeng/JulyArtist-GDD-Forge/actions/runs/50962560956) retained 39 new records before rejecting D12, candidate C, repetition 1. The log contained only ValueError. The rejected body was never recorded, so its failure category is unknown. All 87 retained records pass the original checks in 29 complete blocks. Count accepted records separately from attempted requests and disclose this interruption in any analysis.

The PR quality failure was independent. Testing against the merge tree read the newer production entry. The runner now uses skill-v7.1.0.md from 38cec5c with the original source digest. The full prompt hashes still match. This historical comparison does not evaluate the current production release.

From this directory, run the following before starting another batch.

    python validate_suite.py
    python test_research.py
    python validate_results.py runs/openrouter/matched-16k.jsonl --allow-partial

The last command requires complete triplets. If it reports missing responses in a started block, inspect the interruption and use the runner to complete the missing arms after the checkpoint test passes. Do not discard the accepted arms. A source, model, cost or identity failure requires investigation before another request. Record any repeated length failures as a limitation of the fixed budget. Do not silently raise the cap, change models or keep sampling until an answer looks better.

[Recovery batch](https://github.com/JulyArtistFeng/JulyArtist-GDD-Forge/actions/runs/51955376783) starts at D12. Check the Actions log and branch checkpoint together after completion. Only the unflagged full validator can admit the dataset to review.

## 10. Confirmed length stop and incomplete triplet

[Run 51955376783](https://github.com/JulyArtistFeng/JulyArtist-GDD-Forge/actions/runs/51955376783/job/160636395852) rejected D12 C_candidate repetition 1 at 2026-12-26 13:40:41 UTC with finish_reason=length and 16,384 completion tokens. This is a failed attempt. The earlier ValueError cannot be retrospectively classified. Neither attempt contributed an accepted output.

Hold D12 repetition 1 across all arms. Continue the other 80 blocks in the original relative order with unchanged settings, including D12 repetitions 2 and 3. At most 240 of 243 outputs can qualify under this hold. No partial dataset qualifies for the planned blind comparison. Preserve the failure in the analysis, including if a replacement is later attempted. Define a uniform prospective replacement policy before lifting the hold. A changed budget or prompt requires a separate matched experiment.

[Run 51955945895](https://github.com/JulyArtistFeng/JulyArtist-GDD-Forge/actions/runs/51955945895) also exhausted 16,384 completion tokens on D12 C_candidate repetition 2. Hold that triplet as well. This reduces the ceiling to 237 accepted records. The two confirmed failures are distinct repetitions.

For subsequent batches only an explicit length finish at exactly the cap with valid model, identity and zero cost can defer the rest of a block. Preserve any previously accepted arms, continue unrelated blocks in order, and fail the batch after recording progress. Check the final list of length stops in Actions and add them to HELD_BLOCKS before triggering another batch. The workflow commits only the accepted dataset. Other evidence failures still stop generation immediately.

## 11. Third D12 length stop and verified progress

[Run 51956611999](https://github.com/JulyArtistFeng/JulyArtist-GDD-Forge/actions/runs/51956611999) added 46 accepted outputs at 9a7472b. The original 87 records are byte-for-byte intact. All three D12 candidate repetitions now have a confirmed length stop at the frozen cap. The latest run reported failure as designed while saving unrelated results. Preserve D12 repetition 3 arm A as unmatched evidence. The 133 records comprise 44 complete blocks and one unmatched response. The partial triplet validator correctly refuses this file.

Hold all three D12 blocks. The remaining 34 unaffected blocks can add 102 records, reaching 235 stored responses including one unmatched record, with 234 in complete triplets. The eight missing D12 responses remain required by the original protocol. Treat systematic truncation as a candidate limitation. Do not count these failures as successful outputs or infer a result on the full suite.

## 12. Quota interruption and checkpoint inspection

[Run 51980157400](https://github.com/JulyArtistFeng/JulyArtist-GDD-Forge/actions/runs/51980157400) saved two D04 responses before HTTP 429 on repetition 2 arm B. At 64dd2c5 the verified checkpoint contains 135 records, 44 complete triplets and three unmatched records. The next batch starts with D04 arm B and can admit 46 new records without splitting another block.

Run `python checkpoint_status.py` in this directory to inspect the latest saved checkpoint. It revalidates every accepted record, reports held and runnable gaps separately and shows the next request without printing output text. The report does not inspect in-flight jobs. A zero runnable count does not imply completeness. Use the full validator before review.

### D12 follow-up outside the frozen comparison

The logged token count does not identify whether reasoning or visible text exhausted the budget. There is one accepted control response and no complete triplet for D12. Attribution to the candidate instructions alone remains unproven.

For a separate development diagnostic, compare the original candidate with the following single routing change applied before creative search. Keep the original D12 task, provider, temperature and token cap. Use three interleaved repetitions per condition. Report every attempt including length stops. Store this diagnostic separately from matched-16k.jsonl.

> When the user locks the rules and asks for one teaching level, skip creative-origin exploration and production planning. Give one compact layout, its legend, the intended teaching sequence and one verified solution. Check each move against the locked rules. If verification fails, simplify the layout before delivery.

Check legal movement, solution reachability, fidelity to the requested mechanics and the teaching sequence. Report completion separately from quality. Never substitute the diagnostic for missing original records or change the candidate while collecting held-out cases.

## 13. Development-only D12 diagnosis at dc7d746

[Run 52073725093](https://github.com/JulyArtistFeng/JulyArtist-GDD-Forge/actions/runs/52073725093) wrote 46 accepted records. The 181 records cover 60 complete triplets and one unmatched D12 control. Run `python diagnose_d12.py` to reconcile the three documented length stops with the saved checkpoint. The command emits only development metadata. It rejects any silent replacement of a length stop.

| Development arm | Other accepted records | Median completion tokens | Maximum completion tokens | D12 |
| --- | ---: | ---: | ---: | --- |
| A | 45 | 4569 | 6305 | 13796 in repetition 3, two deferred |
| B | 45 | 5946 | 8993 | Three deferred |
| C | 45 | 5925 | 8843 | Three confirmed stops at 16384 |

The single accepted D12 control includes 12280 provider-reported reasoning tokens within 13796 completion tokens. The corresponding breakdown for the three rejected responses is unknown. The control also exceeds all other development totals. This warrants testing task difficulty alongside the instruction change. No causal estimate follows from one unmatched control. The older unclassified rejection is a separate attempt on the same slot.

Five deferred controls have no recorded length failure. Keep these distinct from the three truncated candidate slots. If collected later, report the ordering deviation and compare completion rates separately from any content scores. The ordinary full validator continues to require all 243 qualifying outputs.

## 14. Deferred controls after the last held-out batch

[Run 52228833359](https://github.com/JulyArtistFeng/JulyArtist-GDD-Forge/actions/runs/52228833359) preserved all 181 earlier rows and added 48 at f41e8a9. The 229 accepted records include 93 of 99 held-out responses. The original scope guide is now pinned as scope-v7.1.0.md because production v7.5 changed reference 57. All source and prompt digests remain unchanged.

After all unaffected blocks are complete, collect only the five previously unattempted D12 controls in their original relative order. This delays their collection relative to C and may confound comparisons with provider changes over time. Preserve A repetition 3. Leave the three C length failures in the failure ledger. No generation settings change and no replacement attempts are authorized by this phase.

The research workflow serializes batches. Only a triggering push whose head message starts with `[D12-controls] ` selects the deferred phase. An earlier queued push keeps ordinary selection even when checking out newer files. A workflow rerun of the control phase refuses to send requests. Check the logs before scheduling any additional attempt, especially after a length stop. The checkpoint report describes the next eligible phase independently of the queue.

If the five controls complete, the maximum is 240 accepted answers and three confirmed length failures across 243 slots. The extra historical unclassified rejection remains recorded separately. No complete 243-answer comparison or release claim follows. Do not silently replace a failed candidate answer or send incomplete data through the blind review exporter.

## 15. D12 bounded tutorial diagnostic

The experimental [tutorial route](tutorial-route.md) starts from the final move, uses one short witness path and stops after a forward replay. It leaves the original candidate and production Skill unchanged. The original six remaining held-out requests use the frozen protocol.

The combined push replaces the pending controls-only batch. It requires the 235-row checkpoint and all five untouched controls. After those requests, [the diagnostic](tutorial_probe.py) makes six independent calls using the same locked model, zero-price ceiling, temperature, budget and D12 user message. Condition A uses the original candidate. B appends the tutorial route. Order is AB, BA, AB. The diagnostic writes escaped records to the GitHub job summary, separate from matched-16k.jsonl. Report every length stop. A successful job alone does not mean the revised instruction passed.

Compare completion rates and completion tokens first. Check both arms for legal moves and pedagogical quality manually. The routed format makes automatic replay easier, so manual_review is inconclusive. Require all three revised answers to finish and have valid solutions before considering adoption. Keep the original length failures even if the diagnostic passes.

## 16. Held-out collection complete

[Run 52789221285](https://github.com/JulyArtistFeng/JulyArtist-GDD-Forge/actions/runs/52789221285) appended six responses at 31543fc. The 229 prior records are unchanged. The 235 accepted rows contain all 99 held-out answers (33 per arm), 135 answers in other complete development blocks and one unmatched D12 control. All accepted usage records report zero cost. This establishes collection coverage only.

To independently replay the separate diagnostic, save the six full records from the job summary as JSONL or the original escaped pre blocks and run `python audit_tutorial.py PATH`. The audit rejects partial sets, duplicate response IDs, changed prompts, mismatched conditions and inconsistent replay outcomes. Console metadata alone lacks the responses needed for replay. Manual checks of teaching quality are still required.

## 17. D12 control failures and revised layout check

[Run 52792720281](https://github.com/JulyArtistFeng/JulyArtist-GDD-Forge/actions/runs/52792720281) retained A1 and B3. B1 and B2 reached 16384 tokens. A2 was skipped after B2 failed. Five confirmed length stops now remain excluded from generation and acceptance. At d115302 there are 237 accepted answers and one untouched slot. At most 238 answers can qualify in this original dataset.

The separate first diagnostic recorded original 1 (14013 tokens, manual review), routed 1 (11991, solved), routed 2 (10747, ragged grid). The next request returned an invalid envelope or provider error. The exact error code is unknown. This incomplete diagnostic does not support an improvement claim. Its original instructions are preserved in tutorial-route-v1.md.

After A2, start a distinct six-request diagnostic using the fixed-width construction rule in tutorial-route.md. Keep the original comparison arm and generation settings. Only explicit 502/503/504 error envelopes without choices, usage or response ID receive one retry. Treat nonrectangular maps as failures. Use the audit script at 5a618c7 for the earlier protocol and the current version for this diagnostic.

## 18. D12 resolution and limits

[Original collection](https://github.com/JulyArtistFeng/JulyArtist-GDD-Forge/actions/runs/52908994314) finished A2. The original 243 slots now have 238 accepted responses and five length failures (B1, B2, C1–3). The v2 diagnostic stopped on an invalid provider envelope after four outputs. [Full-context layout attempt](https://github.com/JulyArtistFeng/JulyArtist-GDD-Forge/actions/runs/52910188994) also stopped on an invalid provider response.

[Run 52910815921](https://github.com/JulyArtistFeng/JulyArtist-GDD-Forge/actions/runs/52910815921) tested the narrow single-box teaching route at 3172571. The model chose directions, distances and three hints. A deterministic helper placed the pieces, constructed the map and replayed the solution. The original D12 user task remained unchanged. The new system instruction omits the long design context and constrains the output to this supported family. This is a separate engineering regression, not a replacement for any original arm.

| Repetition | Completion tokens | Solution | Replay |
| --- | ---: | --- | --- |
| 1 | 1432 | RRURDD | solved |
| 2 | 611 | RRURDD | solved |
| 3 | 2806 | RURD | solved |

All three hint sequences match the turns and push counts. Two distinct layouts occurred. The [saved responses](runs/layout-52910815921.json) are replayed by test_research.py alongside all 128 parameter combinations. This establishes feasibility for one-box, one-turn lessons only. No independent blind review or evidence of a universal pass rate follows. The production entry remains unchanged.
