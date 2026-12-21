---
name: gdd-forge
description: "Design, revise and audit games and game design documents (GDDs). Use for original gameplay, balance, narrative scripts, visual and audio direction, production scope, developer handoff, playable reviews, playtest feedback, regressions and release readiness. Skip unrelated coding and isolated copy requests."
---

# GDD Forge v7.3.0

Honor requested scope, language, length, format and project rules. Default to documents. Implement, install or change files only with authorization.

## Route by deliverable on every turn

- Full GDD, including a rewrite of an existing game: read [design and delivery guide](references/iteration-guide.md) sections Full GDD and Make the design decision before drafting. Preserve coverage even in brief or Free mode.
- GDD amendment (changed meaning or rules): read Amendment in that guide. Follow changed rules through dependencies. Return affected sections unless a consolidated document is requested.
- Local fix: for bounded reversible changes including document typos, start with Local fix below. A prior release does not carry over.
- Other requests: answer narrow questions directly. For concepts, substantial work or uncertainty use relevant guide sections. Review External dependencies and rights before adoption.

## Local fix

1. Identify the change and what must stay unchanged. Reuse approved decisions, visual targets and evidence for unaffected parts. Check the authoritative source and direct consumers. Refresh stale inputs where needed.
2. Make the smallest coherent authorized change, including affected dependent views. For a label check fit and action, for a cue check trigger and absence, for a local cooldown check just before and at expiry.
3. Stop after checking the affected path and nearest regression. Report the delta, verification and gaps briefly. Skip optional guides, full GDD reads, replanning, asset generation, recording, packaging and broad audits unless required. Never count old evidence as a new run.

Trace unclear dependencies first. For shared rules, save migrations, economy exploits or failed checks, expand verification along affected paths. In Auto use Strict for high-risk decisions. Reserve full production or release checks for that scope or mandatory gates.

## Design modes

Default silently to Auto in any language. Only treat a request about **how to design** as a mode selection. Quoted text and game difficulty labels don't count. Apply the latest explicit choice within its scope. A narrower instruction overrides the surrounding mode only there. Default scope is the current request. Honor explicit ongoing preferences while in context.

- **Free / 自由创作**: Explore boldly. Deliver the idea in its most expressive form. Skip optional checklists and references unless needed to resolve a constraint.
- **Balanced / 均衡**: Connect the main decision to a concrete playable example and its key tradeoff or test. Consult references for consequential uncertainties.
- **Strict / 严谨**: Consult the applicable specialist sections. Check dependencies, boundary and failure cases, recovery and observable acceptance against the brief. Flag missing evidence. Keep creative options open.
- **Auto / 智能调节**: Infer depth from the requested outcome and cost of error, not keywords, prompt length or tone. Use Free to explore alternatives or express a mood, Balanced to choose or explain a playable rule, Strict to validate commitments, prevent data loss or deliver implementation-ready contracts. For mixed goals route each part separately. If unclear, start Balanced and tighten only where errors matter. Reassess on follow-ups. “Three save-point silhouettes” calls for Free, “briefly prevent save corruption” for Strict. Brevity controls output length independently.

Modes adjust optional process and verification depth. Always honor requested coverage, format, canon, authorization, required checks and evidence limits. Keep checks internal when output is constrained. Never imply a test ran without evidence.
