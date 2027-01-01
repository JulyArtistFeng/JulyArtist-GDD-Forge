# Changelog

## v7.7.0 · 核验玩家何时会改变选择

走冰面近路还是绕行公路？先固定两条路线的收益和暴露时间，只改变玩家出发前能看到的风力。用 [双行动核验](references/62-original-play.md#check-a-claimed-reversal) 分别算出两条路线在两种风力下的结果，区分真正的选择反转、平手和收益差缩小。仅适用于两个合法行动和已知线性成本。[复测记录与适用范围](evals/REPORT-v7.7.0.md)

## v7.6.0 · 单关教学与规则验证

只设计一个固定规则的教学关时，先确定教学动作，倒推终局，再回放一条合法解。单箱转向练习可用 `python scripts/tutorial_layout.py --build R U 2 2` 生成地图和解法。[单关指南](references/75-tutorial.md)包含检查已有地图的方法。完整试玩版仍需覆盖第一阶段。

开放创意增加场景替换检查，观察玩家决策是否随设定改变。制作规划区分已批准范围、建议、延后项和未知产能。短篇交付保留已批准范围与未知条件，只改文案时可直接返回替换文字。详见[候选版三题回归及局限](evals/REPORT-v7.6.0-rc.3.md)。该测试未做独立盲评。

## v7.5.0 · 试玩版就是完整第一阶段

[划分开发阶段](references/57-scope-and-ai-deliverability-management.md)时，可以适当减轻第一阶段的工作量，让玩家更早看到初期成果。例如先做一条能接单、运货、结算、再玩的航线，把其他航线排到后续阶段。估算时计入美术、声音、存档和测试，保留完整玩法与质量要求。

第一阶段列入设计的内容，试玩版全部保留。开场、单关和主线路线可以先做内部测试。即使主线能通关，只要阶段内的支线、可选玩法或读档回访还有缺项，就继续标为内部开发构建。排期紧时调整开发顺序，不能另做缩水版，也不能把未完成项悄悄挪到下一阶段。

[交接与验收指南](references/68-first-player-preview.md)要求从同一份阶段清单逐项核对实机结果。旧试玩记录需补交第一阶段清单和同一构建的验收证据。[示例](examples/preview/preview.json)故意留有缺项。完整阶段验收与商店公开发布分别判断。

## v7.4.0 · 概念图先对齐 GDD

先按剧情、进度与操作推演一个确实能发生的画面，再出图。参考图选了光影、镜头和界面布局，就只沿用这三项。参战者、形态、格位、提示与可用指令逐项查设计和存档。出图后独立读图，画面再漂亮，违反规则的部分也得重做。被淘汰的画稿可保留适用的视觉元素。

- [操作步骤与英文说明](references/74-concept-fidelity.md)覆盖单张、批量、跨阶段与变更后复查。
- [两个相邻状态的例子](examples/concepts/desk.json)与[验收边界](evals/REPORT-v7.4.0.md)演示可选的本地核对工具。旧版视觉交接格式兼容。
- 升级请同步更新入口与 references 目录。使用工具时也要更新 scripts 目录。

## v7.3.0 · 完整策划、规则增补与局部修改

- “写一页完整 GDD”或“重写现有游戏的完整策划”先做完整设计，保留代表性选择、整局推演、视听反馈与制作验收。短篇压缩表述，自由模式保留创作空间。
- “调整船票上限”对照新旧结果，追踪关卡、结局、提示和旧档。默认只交付受影响部分。
- “改按钮文案”直接局部检查。上一轮的发布流程不会自动延续。显式要求和项目规定优先。

[同题对照、设计样例与测试局限](evals/REPORT-v7.3.0.md)。升级请同步更新入口与 references 目录。

## v7.2.0 · 日常小改默认局部验证

上一轮刚发布，这轮说“拾取提示上移 8px”，只检查相关布局、遮挡和相邻状态。再说“显示时间缩短 0.2 秒”，复用有效上下文，检查新时长与重复触发。无需重新出图、录屏或打包。

共享规则、旧档兼容或回归失败时沿依赖扩大检查。项目强制检查照常执行。需要完整验收时可直接说“按发布流程验收”。升级时请同步更新 SKILL.md 和 references 目录。

## v7.1.0 · Focused references and testable rules

- Prefer bounded section reads and reuse earlier findings.
- Check exact triggers, near misses and how a signature feature affects decisions.
- Trace a numerical loop and verify its threshold. See [evaluation](evals/REPORT-v7.1.0.md).

## v7.0.0 · Adaptive design

- Default to Auto and support Free, Balanced and Strict by request or section.
- Shorten the entry point and route detailed checks to existing specialist guides.
- Add [mode smoke cases](evals/README.md#design-mode-smoke-cases).

## v6.8.0 · Concept fidelity across states

- Implement usable concepts by subject and role, including small design details.
- Compare the same cast, environment and controls in each applicable state.
- Support text details with one reusable item icon and scope demos within milestones.
- Validate reference status, unique decisions, per-state findings and optional build bytes. Prior sidecars remain valid.

## v6.7.0 · Visual targets before development

- Generate and inspect whole screens from the design and actual data limits before feature work.
- Carry measured proportions, typography, icons, actions and layout exceptions into implementation.
- Add a shared visual-targets/1 sidecar and a separate, digest-bound runtime review.
- Exercise empty, last visible, first overflow and expansion states in collection views.

## v6.6.3 · Moving camera review

- Measure rigid landmarks, fixed prompts and click centers over a camera pan.
- Review sprite filtering, alpha edges and character scale before occlusion.

## v6.6.2 · Motion direction and lighting

- Inspect rigid anatomy beside moving fabric and check light states across painted reflections and scenery.
- Add a directional brightness profile check with reverse, freeze and flicker controls.

## v6.6.1 · Environmental motion review

- Compare a moving detail and a stable control in fixed-camera footage with a dependency-free RGB24 check.
- Separate visual references for density, line quality and weather. Recheck the route, contact and reduced motion after replacing art.
- Check the active v6.6.1 source fingerprint alongside the redacted historical archive.

## v6.6.0 · Scene and actor review

- Compare footage with a playable route, separate useful props from clutter, trace facing, knockout and recovery, and verify saved visual identity. Add an optional projection comparison utility and regression fixtures.

## v6.5.0 · Playable loops

- Derive usable systems from player goals. Check source behavior, first use, persistence and alternate paths. Add a standalone replay log checker.

## v6.4.0 · Sequence review

- Compare interaction layout and command order, poses, hit timing and repeated sounds. First-player records now require sequence fields from reference 70.

## v6.3.0 · Playable review

- Add review of visual coherence, reference use, sourcing and believable spaces. Require alternate play, observation provenance and repair history in first-player records. Migrate with reference 68.

## v6.2.1 · Production assets from the first invitation

- Establish art and music before expanding mechanics. Reject demo-only replacements and require evidence of reuse from shared sources.

## v6.2.0 · First player preview

- Carry presentation quality into downstream prompts, milestones and acceptance criteria.
- Add a blocked example and optional build-specific review checks. Preserve requested prototype studies.


## v6.1.0 · Release planning and rendering budgets

- Plan store evidence, demo scope, independent platform launches and recovery alongside production.
- Check overlapping calendar windows with unknown-date handling.
- Translate procedural motion references into art inputs, fallback tiers and measurable tests.


## 6.0.0 — 2026-12-14

- Change the final production handoff contract. Tie every readiness claim to its implementation, integration or runtime scope. Retain prior authoring and audit tools.
- Add a migration route for v5 packages, one canonical source per fact, shared permanent claims, explicit recovery and local failure isolation.
- Add the optional gdd-handoff/1 manifest, file and receipt checks, dependency ordering, a deliberately incomplete example and regression tests.

## 5.12.0 — 2026-12-14

- Tie environmental motion, effects and sound to player decisions. Protect useful silence, timing, contact and readable alternatives.
- Add an optional engine-neutral cue coverage check for combined settings, with a ferry example and bounded enumeration tests.
- Compare a single representative asset before bulk work. Separate rights and measured costs by input and production route.
- Record generalized external-tool selection criteria, rights boundaries and two short comparisons. Historical research artifacts are retained in generalized form; no external product or asset is a required dependency.

## 5.11.0 — 2026-12-14

- Compare keeping, reshaping and expanding a playable moment. Protect the most expressive investment and stop when the goal is met.
- Diagnose changed gameplay across input, state, replication, feedback and the next action. Compare two aligned traces with a standard-library CLI.
- Retain three independent answer sets and the historical v5.10 source. Check source integrity and replay a synthetic stale-state example.
- Rewrite the introduction and practical guide for design, development and QA. Preserve the writing, localization and optional tooling guidance.

## 5.10.0 — 2026-12-14

- Choose a distinctive, testable action for an open brief and protect simple or locked rules. Check counterplay and reversion criteria.
- Add bounded state exploration, resource-policy comparison and optional PNG header/anchor checks with independent fixtures.
- Add paired design reviews, replayable counterexamples and an original headless development exercise with two rule changes and old saves.
- Preserve the existing writing guidance, technology neutrality and replaceable external recommendations.

## 5.9.0 — 2026-12-14

- Add player-led feature selection, per-scene narrative staging and artistic direction across rules, interaction, sound, image, pacing and language. Keep small requests small.
- Compare replaceable skill recommendations against current alternatives and direct work. Preserve explicit choices and a tested fallback.
- Validate narrative membership, reference lists and unique choice IDs. Keep default chapter requirements while allowing independent linear and non-adversarial policies.
- Add six new design tasks, comparison conditions, evidence replay and a current source check. Keep prior regressions separate.

## 5.8.0 — 2026-12-11

### Added
- Explicit document-hygiene workflow: classify source/entry/summary/generated roles, inspect redundancy/conflict/history evidence, edit authorized sources and regenerate dependents.
- Portable paragraph audit with exact/near candidates, protected contracts and intentional compiled-book checks.
- Hash-bound exact-prose cleanup plans and revalidated candidate generation; no arbitrary semantic deletion or silent source overwrite.
- Adversarial tests and independent cleanup tasks. The v5.7.0 outputs remain historical evidence and are not relabeled as v5.8.0 proof.
- Explicit numerical-plan subtotal/buffer/capacity recomputation after a retained failing generated example; separate new full-suite evaluation.
- Consistent calibrated timing/expiry domains after a second retained failure; fresh isolated rhythm retest plus17 reviewed artifacts with verified lineage, explicitly a composite regression.

### Local validation
- Three independent cleanup-task artifacts pass; final-tool scan replays and29 focused tests (28pass/1host skip).
- At the local checkpoint, full suite124run:113pass/11skip; schema dependency and host symlink limits are explicit. The18-case composite regression passes54checks; earlier failed18-case runs remain unchanged. See publication checks for subsequent remote validation.

### Publication checks
- Initial GitHub CI passed both Linux jobs and all Windows tests/audits, then Windows scoring logs failed under a legacy console encoding. Set Python UTF-8 I/O explicitly in the workflow; no evaluated source or stored judgments changed.
- Corrected remote run48720292127 passed all four OS/Python jobs. Add a quality-gated, exact-head GitHub Release job with publication-only ephemeral content permission and non-overwriting tag checks.

### Boundary
- v5.7.0 had general concision/single-source principles and task-specific manual cleanup, without this dedicated reusable tool/workflow. Similarity alone does not establish redundancy or authorize deleting current rules.

## 5.7.0 — 2026-12-11

### Changed
- Compact core with conditional genre, feature, platform and technology routing; preserve approved project choices without imposing historical RPG examples.
- Require worked-rule arithmetic, mechanic isolation, branch evidence continuity and finite no-input exits for temporary cues.
- Make coverage, presentation and audio audits support explicit project applicability while validating every supplied reference.
- Validate actual music-event priority tiers, declared platform budgets, disabled-empty modules and malformed new fields consistently.

### Added
- Frozen 18-task output evaluations with baseline, candidate, failed preflight and final artifacts, independent quote-backed review and reproducible scoring.
- Prompt integrity checks, source/script fingerprints, portable evidence bytes and adversarial audit/evaluator regressions.
- Windows/Linux, Python 3.12/3.13 CI with mandatory schema validation, historical replay and final release gates.

### Evidence boundary
- Model-generated design artifacts and structural validation do not establish runtime correctness, native-language certification, fun, balance or device performance. See evals/REPORT-v5.7.0.md for the retained results and limitations.

## 5.6.0 — 2026-12-11

### Added
- Consolidated engineering verification, bounded execution, task routing, safe parallelism, independent review, context management and evidence-based handoff guidance.
- Technology-neutral core policy, project technology profile and optional engine/platform adapters.
- Scope & AI Deliverability Management with project-specific budgets, reuse-before-add, dependency/test-surface analysis, P0–P3 prioritization, phased delivery and auditable scope changes.
- Technology-profile and scope-baseline schemas, starter examples, audits and unit tests.

### Changed
- Removed engine-specific implementation assumptions from the core skill and generalized runtime verification to the user-selected stack and declared target platforms.
- Kept engine-specific references optional and conditional; no universal content-count caps are imposed.


## 5.5.0 — 2026-12-11

### Added
- Adaptive Music System for Boss and regional-mythic companion events, including priority arbitration, deferred cues, restore rules, save/load, accessibility, PC/mobile budgets and audio rights.
- Adaptive-music JSON schema, template, example manifest, audit script and unit tests.
- Added engineering verification guidance for artifact inspection, state models, behavior-level tests, verifiable work units and target-device benchmarking.

### Preserved
- All v5.4.0 combat identity, Boss Hunt Knowledge, regional mythic companion, narrative QA and regional recovery contracts.


## 5.4.0 — 2026-12-11

### Added
- Enemy taxonomy, combat identity and AI policy reference.
- Mechanic-driven Boss encounter and Hunt Knowledge system.
- Regional mythic companion design; rarity/identity and mutation axes are independent.
- Narrative Story Bible, chapter beat and Quest Graph production contracts.
- Dialogue voice, five-pass editing and bilingual localization QA.
- Cross-system regional recovery contract.
- External dependency selection and third-party rights policy.
- Content-coverage and narrative QA JSON schemas, templates, examples, audit scripts and unit tests.
- GitHub Actions workflow for compile, unit tests and example audits.
- MIT license file.

### Preserved
- Boss visual hierarchy, equipment manifestation, artifact VFX/aura, transport artifact constraints and regional disaster lifecycle from v5.3.0.
- Design-only default; no game implementation is implied.

