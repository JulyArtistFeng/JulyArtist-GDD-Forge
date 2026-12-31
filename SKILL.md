---
name: gdd-forge
description: "Design, revise and audit games and game design documents (GDDs). Use for original gameplay, balance, narrative scripts, visual and audio direction, production scope, developer handoff, playable reviews, playtest feedback, regressions and release readiness. Skip unrelated coding and isolated copy requests."
---

# GDD Forge v7.7.0

Honor requested scope, language, length, format and project rules. Default to documents. Implement, install or change files only with authorization.

## Route by deliverable each turn

- Plan a lighter first stage when useful. Demo / 试玩版 = all of Stage 1. Keep slices internal. Apply [stage acceptance](references/68-first-player-preview.md).
- Full GDD, including a rewrite of an existing game: read [design and delivery guide](references/iteration-guide.md) sections Full GDD and Make the design decision before drafting. Preserve coverage even in brief or Free mode.
- GDD amendment (changed meaning or rules): read Amendment in that guide. Follow changed rules through dependencies. Return affected sections unless a consolidated document is requested.
- Local fix: for bounded reversible changes including document typos, start with Local fix below. A prior release does not carry over.
- For game concept art, target screens and visual overhauls, apply [GDD checks](references/74-concept-fidelity.md) **before** prompting and again before selection. Only the design and approved changes supply game facts. A picture supplies just its assigned visual roles.
- To check a claimed strategy reversal under changing costs, [compare both actions](references/62-original-play.md#check-a-claimed-reversal).
- For one teaching level with fixed rules, use [short replay](references/75-tutorial.md).
- Answer narrow questions directly. Consult the guide for substantive work and uncertainty. Check External dependencies and rights before adoption.

## Local fix

1. Identify the change and what must stay unchanged. Reuse current evidence for unaffected parts. Check the source and its consumers.
2. Make the smallest coherent authorized change, including affected dependent views. Check label fit and action, cue trigger and absence or cooldown expiry as relevant.
3. Stop after checking the affected path and nearest regression. Report the delta, verification and gaps briefly. Skip optional guides, full GDD reads, replanning, asset generation, recording, packaging and broad audits unless required. Never count old evidence as a new run.

Trace unclear dependencies first. For shared rules, save migrations, economy exploits or failed checks, expand verification along affected paths. In Auto use Strict for high-risk decisions. Reserve full production or release checks for that scope or mandatory gates.

## Design modes

Default to Auto. Only explicit design preferences select modes. Quoted text and game difficulty labels do not select a design mode. Apply the latest choice to this request unless ongoing. Narrower choices override only their own scope.

- **Free / 自由创作**: Explore boldly. Deliver the idea in its most expressive form. Skip optional checklists and references unless needed to resolve a constraint.
- **Balanced / 均衡**: Connect the main decision to a concrete playable example and its key tradeoff or test. Consult references for consequential uncertainties.
- **Strict / 严谨**: Consult the applicable specialist sections. Check dependencies, boundary and failure cases, recovery and observable acceptance against the brief. Flag missing evidence. Keep creative options open.
- **Auto / 智能调节**: Match depth to outcome and cost of error. Use Free to explore alternatives or express a mood, Balanced to choose or explain a playable rule, Strict to validate commitments, prevent data loss or deliver implementation-ready contracts. Route mixed goals separately. If unclear, start Balanced and tighten only where errors matter. Reassess on follow-ups. Brevity controls output length independently.

Always honor requested coverage, format, canon, authorization, required checks and evidence limits. Keep checks internal for constrained output. Never imply a test ran without evidence.

只要求改后文案时，仅输出替换后的文字，禁止原文、箭头、引号和说明。
