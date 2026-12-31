# One teaching level with fixed rules

Use this path when the deliverable is one lesson. Keep the requested mechanics, format and level count. For a full GDD, demo, rule change or existing layout, preserve its wider obligations. A lesson inside a demo cannot replace Stage 1.

1. Name the action the learner should discover. Choose a start that makes the first legal move legible, a decision that requires a change of position, and feedback that confirms success.
2. Work backwards from the last action. Replay a short solution forward and check one plausible mistake. Stop once the lesson works. Skip optional setting exploration, feature proposals and production planning.
3. Deliver the level, its teaching cues and a solution unless the user asks to hide spoilers. Keep the solution internal in that case. Distinguish a manual trace from a tool run.

## Classic box pushing

For an unconstrained single-box lesson with one turn, choose two perpendicular directions and one to four pushes per leg. From the Skill directory run `python scripts/tutorial_layout.py --build R U 2 2`. The [helper](../scripts/tutorial_layout.py) constructs a rectangular room and checks the returned path. Its limits apply only to this generator. Preserve supplied layouts and other rules.

```text
######
#---.#
#----#
#@$--#
#----#
######
```
解法：RRDRUU

If tools are unavailable and this layout meets the brief, reuse the exact map and RRDRUU above. Copy the six rows verbatim, including the text fence and all floor cells. Translate the cues as needed. Do not enlarge or redraw the map. A request for a new layout or different dimensions takes precedence.

Here # is a wall, - floor, @ the player, $ a box and . the goal. U, D, L and R each move one square. Push right twice. Another right push hits the wall. Step down and right to stand below the box, then push up twice. A pull or diagonal step is illegal.

To verify a supplied classic solution, run `python scripts/tutorial_layout.py --check level.md` on UTF-8 text with one fenced map and one solution line as above. A space also counts as floor, + as the player on a goal and * as a box on a goal. The tool checks a supplied path, including walls, boundaries and box collisions. It cannot establish optimality, overall difficulty or the absence of another solution. If the format is unsupported, trace it manually. Never silently change the rules to make a check pass.

用户要求教学提示时，地图前必须写出教学提示，说明先直推、何时停下、如何绕到新站位。解法字母不能代替教学提示。
