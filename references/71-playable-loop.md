# Verify a complete player loop

Use for playable builds, missing fundamentals, source-based reference requests or demo readiness. Respect scope. A design-only request calls for a test plan. A deliberately narrow interaction prototype need not implement a whole genre.

## Start from what the player can complete

Write one player goal, a resource or state that changes, a consequence, and a way to see that consequence again. Identify which systems the user explicitly requires. For each, list the entry point, useful decision, feedback, cancel path, empty or blocked state, persistence and return to control. A visible icon, a database row and a feature on a roadmap provide no usable action by themselves.

For a collecting RPG, try discovery, preparing supplies, an encounter, weakening or retreat, acquisition, party management, a field consequence, use or healing, saving and returning. Contrast a fast main route with a detour. Can a newcomer find both? Check what happens before acquisition and after exhaustion. Retain the identity of the actual recruit across transitions. Separate seen, owned, following and deployed if the brief distinguishes them. Keep practice resources separate. Other genres should derive their own verbs.

## Read the specific source when requested

Locate the user's exact version, file and function. Trace the caller, the state change and the visible or audible feedback, including one interruption. Record which observations come from code, which come from playing and which are hypotheses. Inspect layout, input handoff, icon selection, frame treatment, map effects, audio priority and animation completion as applicable. Distill behaviors into original implementation. Verify permissions for each code or asset reuse independently. A public listing alone does not establish permission. If a source is unavailable, identify the gap.

## Test state changes across systems

- Approach before accepting a quest. Fill the relevant container. Simulate a duplicate click and an unavailable target. A failed transfer must leave the source, destination and retry opportunity consistent.
- Inspect an item, select a target, cancel, switch input and try again. Compare selected row, icon, description, quantity, focus, resource delta and return position. Try long labels and an unseen entry.
- Check the first encounter before any tutorial initializes state. Revisit after the tutorial. Test defeat, lack of resources, a healing route and a second attempt.
- Exit the process, reopen an isolated copy, verify identity, quantities and world markers, then try a previous-version save and an invalid latest slot. Use disposable profiles for destructive tests.
- Run one route without scripted help. Keep human newcomer observations, direct operation, scripted playback and model checks distinct. If an independent reviewer is authorized, give them the build and goal without the solution. Never silently recruit or publish to testers.

## Check the entire log

For plain text event logs, run python scripts/route_check.py RUN.log --start "BUILD 42" --step "PASS collect" --step "PASS restore" --finish "ROUTE PASS". Supply unique, ordered, line-leading markers for the candidate and pass the real process status via --exit-code when available. Use one fresh log per run. The checker rejects missing or out-of-order checkpoints, error signatures anywhere including after completion, and nonzero exit codes. Extend detection for the actual engine and local language. Keep warnings for manual review. A clean log does not establish visual quality, genuine input, correct state, a fresh build or readiness. Attach the build digest, observations, captures and unmet requirements separately. Apply references 69 and 70 before recommending a player invitation.
