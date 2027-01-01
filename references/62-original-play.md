# Giving familiar play an identity

Use when the user offers a familiar loop, names a reference as shorthand, delegates creative direction or reports that play feels generic. Keep the requested medium. Make a concrete decision instead of asking the user to invent the hook. Do not paste this procedure into the output.

## Read the promise

- **Locked recreation of rules, accessibility exercise, constrained change.** Fulfil the permitted scope exactly. If the user asks for classic rules, no twists or only a small change, do not append a variant. Respect the requested format. Do not copy copyrighted games, characters, maps or assets from a title alone. Translate references into abstract pleasures, then create independent expression.
- **Open shorthand.** Infer the pleasure a player would miss immediately. Preserve the familiar verb, rhythm, stakes, essential controls and social contract. Give the user a playable recommendation, including a small surprise when it earns its place.
- **Explicit reinvention.** Explore farther while naming what remains recognizable. Do not silently replace an approved design. Keep changes to an existing baseline reversible until accepted.

A simple ruleset can sustain deep play. Look for a predictable decision, a dead period, a feeling the rules contradict, or a gesture worth revisiting. If the core is already satisfying, refine timing, physical response, negative space or sound. Do not manufacture a second economy, narrative, unlock ladder or mandatory mode to display effort.

## Explore privately, commit clearly

When the brief is open, consider a faithful baseline and a few meaningfully different moves. Try a possibility from outside the genre, such as folding, negative space, call and response or a shared rhythm. Translate the observation into something the player actually does. Discard borrowed decoration. Vary one relationship at a time.

| Lever | Question to try |
|---|---|
| Time | Can a choice now become the obstacle, shelter or opportunity on the next pass? |
| Space | Can the route itself leave a usable mark, with a readable lifetime? |
| Social | Can passing initiative or letting a teammate act be as satisfying as taking the lead? |
| Perception | Could anticipation, echo or deliberate silence teach a rule without another meter? |
| Incentive | What if stopping, yielding or leaving something unfinished had a meaningful cost and payoff? |
| Subtraction | What single removal makes the next decision clearer or more expressive? |

Pick the strongest fit the player can learn through feedback. Prefer a changed decision with existing inputs over another button. Avoid novelty that only changes names, palette, damage or randomness. Present the chosen rule, a before/after moment and a reason to cut it. The winning idea can be restraint. Omit process and alternatives when the user only requested the finished work.

## Stress the chosen move

- Make the opening playable. State defaults that matter, trigger, telegraph, action, timing, cost, other outcome, end and retry. Resolve ties, overlap, board exhaustion and no-input cases when relevant. Walk through actual numbers or positions. For grid movement use a legal consecutive body, an unambiguous head, a moving-tail rule and an available spawn cell.
- Try the obvious shortcut, the opposite strategy, waiting forever and repeating the best action. Find a position that reverses the preferred choice. If the new rule is always optimal or irrelevant, simplify or replace it.
- In competitive play preserve the core objective. Show both sides' information, a response **before** commitment, contested resolution, expiry, and the losing side's next chance. Test first-mover, runaway advantage and coordinated abuse. A forced win with a cosmetic response is not counterplay.
- Give the important gesture a legible response. Keep essential information without color or sound alone. Test a novice and a repeat attempt. Meet the emotion through the gesture rather than rewarding arbitrary compliance.
- Compare classic and variant on the same starting state and equivalent difficulty. Name a meaningful behavioral sign and a reason to revert. State that a trial is proposed unless observed. No claim of unprecedented originality from an unsearched concept.

## Check a claimed reversal

When the setting is meant to change a strategy, hold the goal, available actions and starting resources fixed. Change one condition the player can perceive before acting. Resolve **both actions in both states**. If the preferred action stays the same, describe the actual effect (perhaps only a closer margin). A tie gives another viable action. A blocked route changes legality. Neither proves a strict reversal. For qualitative goals, trace consequences in words. Keep the check internal when the requested answer is short.

A courier can cross a frozen canal or take the road. The crossing earns 19 before heat loss and exposes the parcel for 4 beats. The road earns 12 and exposes it for 1. A windsock shows the current loss per beat before departure. At loss 1, crossing wins 15 to 11. At loss 3, the road wins 9 to 7. Both routes must still be reachable. If wind is revealed only on arrival, the player cannot use that information when choosing.

For two legal options and a single known linear cost, use [choice_check.py](../scripts/choice_check.py) when available. From the Skill root run:

    python scripts/choice_check.py --a 19 4 --b 12 1 --costs 1 3

Each action takes a base and a nonnegative exposure. Maximize base minus exposure times cost. Use --minimize for a duration or expense where exposure adds to the base. Use consistent integer units. Preserve the given cost order. If asked for only two letters, add --letters and return stdout verbatim (A, B or T for a tie). For prose, verify each stated winner against its row. Use the project's actual rules for nonlinear costs, hidden states, shared budgets or later consequences. Never invent inputs to make a reversal pass.

## Example of restraint and invention

A one-button paper lantern drifts toward a landing. Holding slows the descent. Releasing lets it fall. The quiet version needs only a crisp contact and easy restart. If the last stretch becomes passive, make holding also widen the paper shade. The same press that buys time can catch a crosswind. A crease opens and rustles before the gust. The player can close it to fall below the current or ride the gust across a gap. Keep the narrow landing possible without deliberately drifting. Compare the same two landings with the shade detached from wind. If a continuous hold solves both, or players cannot predict the gust on a second attempt, remove or revise the coupling. This is a hypothesis, not a template for all games.
