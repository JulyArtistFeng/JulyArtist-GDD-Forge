# 54 · Engineering Verification and Delivery Standards

## 1. Purpose and boundary

GDD-Forge defines design intent, player value, content identity, scope and acceptance conditions. The implementation workflow for the project's approved technology is responsible for proving runtime behavior. A written rule, a passing structural check and a playable build are different kinds of evidence.

Use the smallest process that can establish the claim. Do not turn a local task into a framework project, and do not claim proof that was not collected.

## 2. Planning and design rules

| Rule | Required practice | Evidence to retain |
|---|---|---|
| Define the outcome | State the user-visible result, scope, constraints and a falsifiable completion condition before substantial work. | Goal, exclusions and acceptance criteria. |
| Model the domain | Identify entities, state ownership, lifecycle and relationships before adding detailed exceptions. | Domain model, state table or data dictionary. |
| Challenge assumptions | When repeated fixes fail, test the shared premise with a discriminating example before adding another workaround. | Premise, counterexample and decision. |
| Reduce before expanding | Inventory duplicate, obsolete and low-value material before adding systems or content. | Keep / merge / remove / defer decision. |
| Protect player value | Prefer a smaller, coherent and understandable experience over shallow feature count. | Player decision and value statement. |
| Keep one authority | Give each important fact, rule and state one canonical owner; link to it rather than maintaining competing copies. | Source-of-truth map. |
| Bound alternatives | Compare a small number of materially different options when a high-impact decision is uncertain. | Shared criteria, comparable trials and selected option. |
| Respect approved constraints | Keep engine, platform, services and budget open only when undecided; do not reopen an approved choice without a reason. | Decision record and explicit assumptions. |

## 3. Architecture and change-control rules

| Rule | Required practice | Evidence to retain |
|---|---|---|
| Make contracts explicit | Use stable identifiers, schemas, enums, ownership and clear failure behavior at important boundaries. | Contract plus positive and negative examples. |
| Validate at boundaries | Validate imported, user-supplied and external data where it enters the system; keep trusted internal paths simple. | Boundary tests and error behavior. |
| Make repeat operations safe | Re-running generation, import, migration or event resolution should converge on the same valid result. | Repeat-run and recovery test. |
| Migrate before removal | Find and update every dependent document, schema, example and consumer before deleting an obsolete path. | Dependency map, migration and removal diff. |
| Isolate concurrent work | Parallelize only independent slices with separate writable ownership; serialize shared decisions and shared files. | Ownership map and integration check. |
| Control context | Load only relevant sources, preserve authoritative pointers and divide long work into bounded phases. | Source index, phase note and handoff. |

## 4. Execution rules

| Rule | Required practice | Evidence to retain |
|---|---|---|
| Work in verifiable units | Make one bounded change at a time, run its closest useful check and record the result before stacking more changes. | Per-unit diff and check result. |
| Find the first cause | Reproduce a defect and trace it to the earliest invalid state, decision or data transition. | Minimal reproduction, cause and regression check. |
| Automate repeated work selectively | For genuinely repeated work, build the smallest useful validator, generator, migration or measurement tool. | Rerunnable tool and representative fixture. |
| Keep reversible work moving | Proceed on low-risk, reversible tasks using stated assumptions; reserve questions for blocked or user-owned decisions. | Assumption and decision log. |
| Inspect integrated output | A delegated or generated result is not complete until the coordinator inspects it and verifies the combined artifact. | Integrated diff and final check. |

## 5. Verification rules

- Test externally observable behavior and invariants, not private helper calls alone.
- Use test-first when a defect has a cheap, deterministic reproduction. Confirm the test fails for the intended reason before changing the implementation.
- For design and content, choose evidence that matches the claim: worked examples, paper scenarios, graph traversal, deterministic simulation, blind readability review or human playtest.
- Verify the actual deliverable. A completion message, timestamp, successful compile or proxy metric is not a substitute for inspecting the file, build, recording or behavior the user will receive.
- When a mistake recurs, encode the lesson in a schema, test, lint, template or workflow gate instead of adding another unverified paragraph.

### Evidence ladder

Report the highest level actually reached. Levels complement rather than replace one another.

1. **Artifact inspection:** inspect the real edited files, links, diff and generated output.
2. **Structural validation:** check schemas, identifiers, references, coverage and declared invariants.
3. **Rule/model validation:** run focused tests, deterministic simulations, probability checks or bounded state models.
4. **Integration validation:** confirm that the selected runtime loads and connects data, assets, persistence, UI and required services.
5. **Runtime validation:** launch the real application or build and exercise the feature with a reproducible setup.
6. **Human experience validation:** observe whether a reviewer or player can understand, use and evaluate the intended experience.
7. **Target-platform validation:** measure the release-relevant build on each declared platform and device configuration.

A structural pass does not prove runtime correctness. A runtime pass does not prove fun, balance, accessibility or performance at scale.

## 6. Measurement and model boundaries

Before measuring, state the decision the number will inform, the baseline, target, sample unit, expected noise and stop condition. Record environment, build/version, hardware or device, settings, sample count, spread and observed bottleneck. Rule out cached or skipped work, errors and unrelated bottlenecks. Do not claim improvement when the difference is within measurement noise.

For content estimates, distinguish item counts from workload. Uniqueness, dependencies, asset needs, review depth and test surface determine effort; raw counts do not.

Use a statechart or bounded model when a system has meaningful lifecycle states, competing events, retries, persistence or costly invalid transitions. Define invariants and forbidden transitions first, keep the model bounded and disclose assumptions. A model checker finds counterexamples only within the modeled state space; it does not prove unmodeled runtime code correct.

Do not force formal methods onto simple local behavior. A transition table and ordinary tests may be sufficient.
