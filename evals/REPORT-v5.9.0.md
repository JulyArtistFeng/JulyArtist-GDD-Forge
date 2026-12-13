# GDD Forge v5.9.0 evaluation record

## What was measured

The six prompts and their checks in [direction.json](direction.json) were fixed before tuning. Each condition received identical UTF-8 prompts in the order ferry, letters, ridge, tools, repair, label. All were offline, one inherited model session per condition and one answer per case. The prompt-only inputs were isolated by instruction. Sessions shared a filesystem. No independent hardware, paid tools, model selection, timing, decoding seed control or real players were involved.

The first panel used direct responses, v5.8.0, the opening and core-loop excerpt of v5.8.0, and a candidate. For each task the four answers were shuffled before two independent same-family model reviewers assessed alternating tasks. The archive stores the order for each task in A–D order. Digits 1, 2, 3, 4 mean direct, initial candidate, v5.8.0, excerpt. Reviewers saw the prompt, checks, dimensions, score anchors and anonymous answers. They did not see the key. The original v5.8.0 snapshot was matched before edits. Controls were packaged after generation. The initial candidate manifest was prepared prospectively under the v5.9.0 run name and archived under direction-initial. Its core is retained separately.

## Findings

| Condition | Hard checks passed | Verdict |
|---|---:|---|
| Direct | 16/17 | BLOCK |
| v5.8.0 | 15/17 | BLOCK |
| Short excerpt | 16/17 | BLOCK |
| First candidate | 16/17 | BLOCK |
| Revised full run | 16/17 | BLOCK |
| Composite after targeted retry | 17/17 | PASS |

All four initial answers to the ferry prompt omitted the sound interaction. This was a deliberately implicit creative criterion, not an explicit request in the prompt. The direct answer still offered a workable paper interaction. All four gave the same two button labels. More instructions added no observable value on that task. The first candidate also had a prop continuity issue in the staged confession. A character crossed out a name without clearly signing first. The older version was marked down for assuming a change would restore attention before testing.

The revised core asks for a specific sonic decision during emotional turning points. This may involve purposeful absence. A fresh session generated all six answers again. The reviewer for this run assessed the artifacts without the initial results or source condition, separately from the shuffled panel. In the ferry answer the player pulls a line to bring the boat back and knocks twice. Letting the line slip free ends the sound. The revised answer passed that criterion. The climbing scene did not specify whether retry after separation replayed the event. All other cases passed. A further core rule asks for retry behavior before and after one-way events, including shared and individual state. One fresh session answered only the climbing prompt, separately judged by a new reviewer. Joint checkpoint, restoration and no replay are explicit. The final result is five byte-identical full-run answers and their previous judgments plus one new answer and review. It is not a six-answer generation under the last revision.

The two earlier candidate cores are in snapshots. Only SKILL.md changed between the three candidate snapshots. Output hashes and retained judgments are checked by replay. The diagnosis of the missing sound preceded final assembly of the first reviews. The first candidate and its reviewers never received the revised core.

The controls and early failure must reproduce. The current run must reproduce and meet the original score gates. Every hard check must pass, every dimension rating must reach 3/4, and each dimension mean must reach 3.2/4. This is strict on singleton dimensions where only 4 qualifies. [Replay script](replay_direction.py) verifies exact quotes, output bytes, judgments, source snapshot and results.

## Limits and next test

A small same-family test with known prompts and separate reviewers cannot establish general superiority. No unassisted coding speed, skill auto-activation, cross-model effect, human enjoyment or device performance was measured. The 18 previous tasks and three cleanup tasks are historical replay only. Use the [paired development protocol](README.md) on unseen briefs before making gameplay or productivity claims.

Local Windows tests ran 130 cases with 118 passes and 12 skips (11 schema checks and one symbolic link check). The remote matrix requires schema support. Consult the matching Actions run for remote status.
