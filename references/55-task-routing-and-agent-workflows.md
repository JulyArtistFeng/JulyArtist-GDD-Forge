# 55 · Task Routing and Agent Workflows

## 1. Routing purpose

Choose a workflow based on the task's risk, uncertainty and dependencies. Do not invoke every available skill, agent or tool for every request. The route is a lightweight decision aid; it must adapt to the capabilities actually available in the current environment.

## 2. Task router

| Task class | Route | Minimum useful workflow | Required output |
|---|---|---|---|
| Read-only question or project audit | Investigation | Identify authoritative sources; trace evidence; separate fact, inference and unknown. | Findings with source paths, confidence and unresolved gaps. |
| New system or feature design | Feature design | State player value; define domain/data shape, lifecycle, dependencies and acceptance; design the smallest complete slice. | System specification, dependency map and testable acceptance contract. |
| Cross-system architecture | Architecture review | Trace callers and consumers; compare alternatives for high-impact boundaries; assign one owner per state. | Decision record, interfaces and migration path. |
| Defect or contradiction | Root-cause repair | Reproduce; locate the first invalid state or source; correct the cause; add a focused regression check. | Reproduction, cause, fix and regression evidence. |
| Performance, balance or tuning | Measurement | Freeze a baseline; define metric and decision; instrument; identify the limiter; change one variable; compare repeated samples. | Measurement report with environment, sample, spread and caveats. |
| Runtime symptom | Trace diagnosis | Inspect actual instrumentation or traces; isolate the first fault; do not infer runtime behavior from source alone. | Evidence-backed diagnosis and reproduction. |
| Refactor or migration | Safe migration | Preserve observable behavior; map consumers; migrate all callers; remove obsolete paths; verify each slice. | Change map, tests and removal record. |
| Uncertain design choice | Bounded comparison | Build a small number of alternatives; define the rubric before comparison; retain only the option that meets the criteria. | Comparable trials, rubric and decision. |
| Parallel content or code work | Isolated parallel execution | Partition by non-overlapping ownership; define one output contract and checks per slice; integrate and independently verify. | Isolated outputs and one consolidated report. |
| Independent review | Adversarial review | Provide intent and exact change; require reproducible evidence for findings; re-run accepted findings. | Verified findings with reproduction evidence. |
| Visual or presentation review | Visual inspection | Fix reference and target conditions; compare the same viewport and state; inspect readability at actual target sizes. | Side-by-side evidence and discrepancy list. |
| Skill or document improvement | Instruction and evaluation review | Identify a behavior failure; edit the smallest effective rule; test representative tasks; remove contradictions and stale guidance. | Diff, evaluation cases, results and known limits. |
| Long-running project | Phased delivery | Define falsifiable completion conditions, scope, phases, risk-first order, checkpoints and decision log. | Phase plan, audit trail and verified milestones. |
| Pause or resume | Session handoff | Rebuild state from artifacts and decisions; record branch, pending checks, blockers and safe resume point. | Handoff note with exact state and next action. |
| Pull request or release | Release verification | Inspect the full diff; resolve review findings; verify exact revision and required checks; integrate in dependency order; verify the resulting main branch. | Change record, CI evidence and post-integration proof. |

Use only the route that fits. A one-line question does not need a project plan; a multi-phase migration does.

## 3. Common workflow for substantial work

1. **Frame:** Restate the goal, smallest useful change, scope, constraints, risk and falsifiable completion condition.
2. **Ground:** Inspect the real source of truth, current artifact and prior decisions. Do not rely on summaries when the file or runtime can be checked.
3. **Shape:** Name the domain/data shape, state owner, interfaces and dependencies before broad implementation.
4. **Choose execution mode:** Work sequentially for tightly coupled tasks. Parallelize only independent slices with isolated writable areas. Compare alternatives only when uncertainty is material.
5. **Prepare leverage:** For repeated or non-trivial work, create the smallest useful validator, generator, migration or verification tool. Do not build a framework without need.
6. **Execute in verifiable units:** Each unit has one bounded change, an explicit check and a recorded result. Do not stack unchecked changes.
7. **Challenge the result:** Inspect the actual artifact and test observable behavior. Use independent review for high-risk changes; accept findings only after reproduction.
8. **Deliver:** Report changed artifacts, exact evidence, what was not tested, assumptions, risks and the next safe step.
9. **Learn:** When a mistake recurs, encode the lesson in a schema, test, lint or template rather than adding another paragraph.

## 4. Safe parallel execution

Parallel work is appropriate only when slices have clear, non-overlapping ownership or when contributors write to isolated workspaces. Each contributor receives:

- A self-contained goal and source-of-truth pointers.
- A precise output contract and completion condition.
- The exact files or slice it owns.
- Required checks and evidence format.
- Explicit constraints on what must not change.

The coordinator owns integration, conflict resolution and the final report. It inspects each result and reruns checks on the integrated artifact. A delegated completion message is not proof.

If the current environment has no subagent support, or work shares mutable files/state, work sequentially. Do not invent or assume a specific agent type, model name or orchestration tool.

## 5. Test-first and verification

Use test-first when the defect has a cheap, clear, executable reproduction. Confirm the test fails for the intended reason before changing the implementation. Do not force brittle mocks, broad harness setup or expensive end-to-end tests for a small issue. Use the closest practical check and state what it cannot prove.

For design/content work, behavior tests may be paper scenarios, content-manifest assertions, quest-graph traversal, deterministic simulation, blind readability review or playtest. Select the proof method that matches the claim.

## 6. Workflow improvement

When an agent or process repeats a mistake:

- Inspect actual prior failures and identify the shared mistake class.
- Remove duplicated or contradictory instructions first.
- Prefer architecture, schemas, validation and tests over more prose.
- Add representative evaluation cases and compare before/after behavior.
- Keep the smallest effective rule and delete stale guidance.

Do not claim an instruction is effective merely because it was added. Verify it with representative tasks and report evaluation limitations.

## 7. Environment capability boundary

At runtime, inspect which capabilities actually exist: file access, shell, browser, tests, subagents, version control and application automation. Drop unsupported steps, use a safe fallback and report the limitation.

Never hardcode a specific model roster, editor, IDE, agent API, command, CI vendor, plugin or source-control host in the core workflow.
