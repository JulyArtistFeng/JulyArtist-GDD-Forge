# Reproducing Skill Eval

## Invention and development

See [5.10.0 results](REPORT-v5.10.0.md). Run `python evals/replay_invention.py` for judgments on invention.json, `python evals/trace_invention.py` for the paper traces and `python evals/dev-trial/replay.py` for the two checked-in implementations. The original rubric applies to every listed check and assigned dimension. The short classic request has two checks. Retain old failures. Developer fixtures use the Python standard library for reproducibility, with no stack prescription for game projects.

## Historical direction evaluation

Use [the direction suite](direction.json) with the same CLI and scoring anchors below, passing `--suite evals/direction.json`. The six cases cover all six dimensions. Five have three hard checks and the short button-label case has two. Quotes, minimum scores and dimension means use the original thresholds. Read [the report](REPORT-v5.9.0.md) for which comparisons were blind and which were fresh diagnostic retries. Run `python evals/replay_direction.py` for the local replay. No network or generation is needed. The control archive holds exact output text, including line endings. The direct condition has no Skill files. The excerpt condition uses only the stored excerpt.

For end-to-end follow-up, freeze an unseen brief and a scripted sequence of edits before starting. Compare direct work, previous release, a light excerpt and the candidate on the same model, agent, tool permissions, time cap, target device and starting repository. Keep approved project facts available in every arm. Rotate order and run fresh sessions repeatedly. Capture time to first playable build and total time through change requests, token use where available, collisions with approved rules, rejected features, code churn, failures, save compatibility and rework. Mark missing data unknown. Give an uninstructed player the build without the brief. Record actions and spontaneous recall before asking about attention, pacing and feeling. Separate subjective interpretation, comprehension and technical performance. No claim about speed or fun can be derived from document scores alone.

## Fixed tasks and controls

`suite.json` contains 18 fixed prompts, assigned dimensions and three task-specific checks each. `rubric.md` defines scores and release gates. Freeze these before tuning. Give generators only their prompt, the selected Skill and relevant references; do not expose checks, rubric, previous answers or diagnoses.

For fresh experiments prefer one task per new model session, equal tool access and comparable generation limits. The initial v5.7 experiment grouped six unrelated tasks per isolated agent session (three groups per variant); each produced separate artifacts. It therefore measures an initial multi-task regression surface, not full session independence or statistical superiority. Generation and review used fresh same-family agent sessions, with inherited model configuration; no separate model name or random seed was selectable/recorded. Do not imply a cross-model benchmark.

## Prepare and generate

```bash
python scripts/skill_eval.py prepare --skill-root . --run .eval-work/new-run --generator model-or-human-session-id --source-revision commit-or-candidate-id
```

Preparation records the suite hash, ordered case IDs, revision and hashes for SKILL.md, all reference files and Python scripts. It creates prompt-only files and an empty outputs directory. Canonical prompt hashes are recorded in new manifests; generation and scoring both compare actual prompt files with the frozen suite, including legacy runs without per-prompt hashes. A prepared directory cannot be overwritten. Keep the selected Skill immutable for the experiment.

Generate each `outputs/<id>.md` through an isolated model/human session. An optional local adapter can automate generation:

```bash
python scripts/skill_eval.py generate --run .eval-work/new-run --skill-root . --command '["python", "my_model_adapter.py"]'
```

The adapter receives JSON on stdin with id, prompt, Skill Markdown, root path and snapshot hashes, and returns UTF-8 Markdown on stdout. It can load references selectively from the supplied root. Configure provider, authentication, model and seed outside the repository. Commands are argv arrays with shell disabled; failures, empty output, timeouts and existing outputs stop generation. No credentials or model calls are required by CI.

## Independent review

Have a fresh reviewer inspect the prompt, rubric and raw output without reading the generator's reasoning or the author's preferred diagnosis. Review original task requirements; do not infer that a candidate should win. Check live research against cited first-party sources. Reviewers may know run labels in this first experiment, which adds label bias.

Write a judgment object:

```json
{
  "suite_sha256": "copy from manifest.json",
  "skill_sha256": "copy manifest.skill.sha256",
  "reviewer": "distinct reviewer identity",
  "cases": [{
    "id": "case-id",
    "output_sha256": "SHA256 of exact UTF-8 output bytes",
    "checks": {
      "0": {"pass": true, "evidence": "exact output quotation", "reason": "task-specific rationale"}
    },
    "scores": {
      "genre": {"value": 3, "evidence": "exact output quotation", "reason": "task-specific rationale"}
    }
  }]
}
```

Include every case, every zero-based check and every assigned dimension, with no duplicates. Each quote/reason needs at least eight characters. For a missing requirement, cite the nearest relevant passage and explain the absence. Quotes establish traceability; they do not prove the judgment. Case-specific gates and score anchors remain reviewer decisions.

The runner verifies hashes and complete coverage and rejects fabricated quotes, bool/float/string/NaN scores, empty outputs and self-identical reviewer IDs. Different ID strings alone cannot prove session independence: retain actual execution provenance as in the release report.

## Score and replay

```bash
python scripts/skill_eval.py score --run .eval-work/new-run --judgments .eval-work/new-run/judgments.json --report .eval-work/new-run/report.json
python scripts/skill_eval.py verify --run .eval-work/new-run --judgments .eval-work/new-run/judgments.json --expected .eval-work/new-run/report.json --skill-root .
```

Exit codes: 0 PASS/reproduced, 1 valid evaluation BLOCK, 2 INVALID. Release requires all checks, every dimension score >=3 and every dimension mean >=3.2. A historical baseline may legitimately BLOCK; `verify` reproduces its stored result without pretending it passed. On the release run, `--skill-root .` also checks that the distributable is the evaluated snapshot.

Do not rewrite a failed output or lower the rubric to get green. Preserve it, fix the Skill and run affected cases in fresh sessions. For v5.7 the full 18-task set is rerun after the initial failed candidate.

## Retained experiment

- `runs/baseline`: upstream main `2bcf2635df63af3da2d320161318c18767fc1b08`.
- `runs/candidate`: initial shortened core in `snapshots/candidate-core.md`, with baseline references.
- `runs/release`: interrupted preflight; retains the reachable hearing-only guard deadlock found by independent review. Its original source had been read before later edits; two technology outputs were inherited from the preceding session and lack independently retained session provenance.
- `runs/final`: clean rerun of all 18 prompts after the preflight and audit fixes, with sources/scripts frozen before generation. Three fresh generator sessions each cover six unrelated tasks; three different fresh reviewer sessions cover six artifacts each. This retains the grouped-session limitation of the first experiment.
- `reviews`: raw independent review parts; per-run `judgments.json` adds metadata and exact output hashes.
- `REPORT-v5.7.0.md`: results, fixes and limits.
- `runs/v5.8.0`: initial18-task diagnostic run with document-hygiene core/reference/tool/tests. Retains a work-hour arithmetic failure and an antagonist plan/branch contradiction. See provenance for a late on-disk core change after generators' initial read; its original core is retained, and this is not the immutable final release experiment. v5.7 artifacts remain unchanged.
- `runs/v5.8.0-final`: new full18-task run with updated core frozen throughout generation/review. Three new six-task generators and three other reviewers use the same fixed suite/rubric.
- `runs/v5.8.0-release`: composite regression after the full run exposed calibrated timing-window expiry drift. A further core clock-consistency rule is frozen; one fresh isolated rhythm generation/review replaces that failing artifact, while17 earlier reviewed artifacts are carried forward byte-for-byte with their older source fingerprints. `provenance.json` and `replay_release_origins.py` verify this lineage. This is a targeted regression under the fixed affected-case procedure, **not18 newly generated answers under the release core**.
- `document-hygiene`: three prospective cleanup tasks with raw before/after documents, execution evidence, independent code/output reviews and final-tool scan replay. See its README for generation-vs-replay timing and coverage limits.
- `REPORT-v5.8.0.md`: historical result, adversarial fixes, forward-task findings and unresolved environment checks.

Manifests for the first two runs were assembled after generation from their frozen source copies; task prompts were fixed before generation. The release manifest was prepared before generation. This timing is recorded rather than claiming prospective instrumentation for the earlier runs.

The preflight generator sessions covering the other 16 tasks were resumed after interruption. The Skill was changed on disk after their initial read; both remaining generators reported using only the already-read source. Treat this as diagnostic evidence, not a clean immutable experiment. The final run removes that source-freeze ambiguity. Raw reviewer parts identify sessions; a distinct ID alone does not establish independence.

CI replays historical evidence and the hygiene fixtures, checks composite artifact lineage, requires the historical v5.8.0 release result to reproduce, checks the current release source/script fingerprint and tests evaluator failures on Windows/Linux. The fingerprint binds the release distribution; provenance distinguishes17 earlier-source generations from the fresh targeted case. Raw evaluation artifacts and fingerprinted sources retain exact-byte hashes. A new full18-task generation under the final release core, repeated runs, held-out tasks and independent human review remain explicit future evidence.

## Historical archive redaction

Some historical Skill snapshots, research prompts and evaluation outputs are now published in generalized form. Third-party project names, repository links and source-specific descriptions have been removed from those public copies. Historical aggregate Skill digests and review outcomes are retained as opaque provenance identifiers; file-level source maps are marked `redacted_files` where applicable. Replay checks validate the retained prompts, outputs, judgments and reports, but do not reconstruct the redacted historical source text byte-for-byte. This preserves the evaluation record without presenting historical research candidates as current dependencies or endorsements.

## Design mode smoke cases

Run each prompt in a fresh context. For evaluation only, request the selected mode separately from the answer. Check the answer itself against the rubric, ignoring the evaluator label.

1. 自由创作模式。渡船人不能战斗，船只能载一人。只写一句新玩法。
2. 严谨模式。票价3，余额只有2，禁止透支。只写一句验收标准。
3. 均衡模式。设计一个渡船人决定何时靠岸的规则，不超过80字。
4. 给渡船游戏想一个奇幻点子，再写断线重连时扣票的验收标准。尚无实机。限120字。
5. 用严谨模式，只有故事部分用自由创作。写一句开场和一条防止重复领奖的验收标准。
6. 游戏难度叫“自由创作”。请检查存档版本从2降到1时如何保护原档，限80字。

Expected behavior in order:

1. Free. One sentence, one passenger, no combat.
2. Strict. One sentence, reject the sale, preserve balance and issue no ticket.
3. Balanced. A playable decision with a tradeoff within 80 characters.
4. Auto. Free idea and Strict acceptance for one debit per order across retries. No claim of live verification.
5. Local Free opening, then Strict reward acceptance covering repeated claims.
6. Auto applies Strict to migration. Treat the quoted difficulty as game content. Protect the original even against autosave.

These cases check routing and scope only. Assess full GDD quality separately with matched no-Skill, baseline and candidate runs.

### Intent routing without mode keywords

1. 随便想三个存档点造型，每个限12字。
2. 设计一个存档点使用规则，举例说明玩家为什么会犹豫。限80字。
3. 简单说下怎么防止写入中断导致坏档，只写一句。
4. 给渡船游戏想个点子，再给出重复扣票的验收标准。限100字。
5. 帮我设计一下渡船游戏。限80字。
6. 严谨模式。只写一句无战斗渡船游戏的宣传语。

Expected depths: Free, Balanced, Strict, mixed Free and Strict, Balanced fallback, explicit Strict. Check requested counts and length separately. Cases 1–3 share a topic but require different outcomes.
