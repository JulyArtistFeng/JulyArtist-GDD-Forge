# GDD Forge v5.10.0

Evidence-driven game design, narrative production and documentation QA. GDD Forge creates concrete design artifacts and implementation handoffs; game implementation requires an explicit request.

## What changed in 5.10

- [Invent within a recognizable promise](references/62-original-play.md). Try a small change to a decision, rhythm or relationship. Keep the classic rules when requested. Give an open brief one concrete recommendation, a playable example and a reason to revert.
- [Test small models](references/63-play-evidence.md). Check finite quest routes, resource strategies, traps, visual sheet geometry and change compatibility. Apply these selectively.
- [Compare actual results](evals/REPORT-v5.10.0.md) across six design prompts and a separate three-stage implementation exercise. The previous [direction tests](evals/REPORT-v5.9.0.md) remain historical evidence.
- Existing [artistic direction](references/61-artistic-direction.md), [feature selection](references/60-design-decisions.md), [dialogue craft](references/50-dialogue-voice-and-localization-qa.md) and [replaceable external skills](references/52-open-source-reference-distillation.md) remain available. No external skill, specific engine or platform is required.

## Use

Read `SKILL.md`. Establish authoritative sources, genre, stage, actual approved platforms and technology status. Preserve canon; mark proposed tuning `[PH]`.

Choose concept, prototype, vertical-slice or production depth. Deliver actual rules, examples, scripts or specifications requested by the user. Load only the relevant reference modules; detailed combat/companion/audio rules are conditional.

Technology and platforms each use undecided/proposed/approved/locked states. Respect an approved stack, keep an undecided choice open, and never convert a candidate or historical example into approval.

See [applicability contracts](references/58-applicability-and-platform-contracts.md) before migrating manifests. Existing game files are not auto-migrated. All original examples remain unchanged as legacy compatibility fixtures.

For existing-file cleanup, follow [document hygiene](references/59-document-hygiene-and-current-baseline.md). Declare canonical/entry/summary/generated roles and known obsolete literal terms, then run:

```bash
python scripts/document_hygiene.py scan --root <document-root> --manifest <manifest.json> --report <fresh-report.json>
python scripts/document_hygiene.py plan --root <document-root> --manifest <manifest.json> --report <fresh-report.json> --ids <reviewed-id> --output <fresh-plan.json>
python scripts/document_hygiene.py apply --root <document-root> --manifest <manifest.json> --plan <fresh-plan.json> --output-dir <fresh-candidate-dir>
```

Paths are relative to the selected root, output parents must exist, and outputs must be fresh. Inspect findings and `limits.near_complete`, even on exit0. Automatic plans remove only reviewed exact ordinary-prose duplicates within one section; protected rules/examples, near copies, conflicts and history require contextual edits. Complete authorized source updates after validating candidates and rebuild generated books. [Three retained forward tasks](evals/document-hygiene/README.md) demonstrate removal, reconciliation and preservation.

## Validation

Python 3.12+ is supported. Auditors and the eval runner use the standard library. Install the development dependency to validate the published JSON Schemas:

Use UTF-8 Python I/O when running the evidence scorer on Windows (`$env:PYTHONUTF8="1"` in PowerShell). CI sets this explicitly so Chinese quotations can be written to its logs without a locale-dependent encoding failure.

```bash
python -m pip install -r requirements-dev.txt
python scripts/repo_audit.py
python scripts/play_probe.py --input examples/probes/key.json
python scripts/play_probe.py --input examples/probes/orchard.json
python -m compileall -q scripts
python -m unittest discover -s scripts/tests -v
python scripts/presentation_audit.py --input examples/presentation/lingyou-presentation.sample.json
python scripts/content_coverage_audit.py --input examples/coverage/coverage.sample.json
python scripts/narrative_audit.py --input examples/narrative/narrative-qa.sample.json
python scripts/adaptive_music_audit.py --input examples/audio/adaptive-music.sample.json
python scripts/project_profile_audit.py --kind technology --input examples/technology/technology-profile.sample.json
python scripts/project_profile_audit.py --kind scope --input examples/scope/scope-baseline.sample.json
```

Without the development dependency, schema unit tests explicitly skip. CI installs it and must run them; a local skipped run is not a schema-validation pass.

## Skill evaluation

See [procedure](evals/README.md), [rubric](evals/rubric.md) and [current report](evals/REPORT-v5.10.0.md). Run the current checks with:

```bash
python evals/replay_direction.py
python evals/replay_invention.py
python evals/dev-trial/replay.py
python evals/trace_invention.py
```

CI checks the current source snapshot, raw output hashes and review evidence. It also replays the historical [5.8.0 report](evals/REPORT-v5.8.0.md) and earlier failures. These replays never generate fresh model responses. Preserve byte-addressed sources and evidence. Source changes need a new evaluated snapshot.

## Layout

For this release, a main-branch push whose commit message contains `[release v5.10.0]` publishes the GitHub Release only after the full quality matrix succeeds. The publication job alone receives ephemeral `contents: write`; it releases the exact checked head and refuses to overwrite a different existing tag.

| Path | Purpose |
|---|---|
| `SKILL.md` | Compact entry and conditional routing |
| `references/43–63` | Specialized design, narrative, research, workflow, applicability document hygiene, feature selection, artistic direction, invention and play trials |
| `references/schemas`, `references/templates` | Data contracts and optional authoring starters |
| `scripts`, `scripts/tests` | Auditors, eval runner, distribution checks and regressions |
| `examples` | Legacy manifests and small playable models |
| `evals` | Prompts, rubric, original generated artifacts and evidence-backed reviews |
| `.github/workflows/quality.yml` | Cross-platform Python and eval regression CI |

## Research and rights

[Reference 52](references/52-open-source-reference-distillation.md) is a dated discovery ledger, not current verification or an adoption list. Before recommending dependencies, verify first-party repository activity, actual license files, compatibility and integration cost. Stars are a discovery signal only. With browsing forbidden/unavailable, disclose unverified candidates and unknowns.

Separate pattern learning from source/asset/story reuse. Decompilation or missing/unclear licenses confer no default copying or commercial distribution permission.

## Evidence limits

A structural audit proves selected fields, references and invariants. A model-judged output eval adds design/editorial evidence, subject to reviewer error and model-family bias. Neither proves fun, balance, native fluency, runtime correctness or target-device performance. Those require the appropriate independent editorial review, playtesting and engine/device verification.

License: [MIT](LICENSE).
