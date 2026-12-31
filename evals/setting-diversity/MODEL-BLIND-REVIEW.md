# v7.2 model blind review

**Decision — insufficient evidence for promotion.** All 243 outputs met the individual minimum under this judge. The held-out improvement criterion failed. Human review remains outstanding. This study compares the v7.2 candidate with v7.1.0 and an unassisted control. It does not evaluate v7.6.

| Split | Outputs | Triplets | Playable distinctiveness, C minus B | Case-cluster 95% interval | Wins / ties / losses |
| --- | ---: | ---: | ---: | ---: | ---: |
| Development | 144 | 48 | +0.083 | −0.104 to +0.271 | 9 / 34 / 5 |
| Held-out | 99 | 33 | +0.030 | −0.152 to +0.212 | 5 / 24 / 4 |

The [aggregate data](model-blind-summary.json) contain means, 1–5 histograms, critical flags, paired comparisons and intervals. Scores were paired within case and repeat, then resampled by case with all three repeats intact (10,000 draws, seed 243). The 11 held-out cases give limited precision.

## Protocol

The frozen 238 responses and five separately verified D12 completions cover 27 cases × 3 arms × 3 repeats. D12 is development only. A separate local Qwen3-4B Q4_K_M judge (GGUF SHA256 7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5, llama.cpp b13849, reasoning off, temperature 0.1) received the rubric, task, checkpoints and masked text. No arm names, mapping or provider metadata were supplied to the judge. One malformed pilot with repeated digits was discarded before the labeled format was used. The judge scored development outputs individually and compared their randomized triplets before following the same procedure on held-out data. Local evidence and the private assignment key are kept outside the repository.

The preset individual minimum was 3 on each of seven dimensions and no critical flag. Candidate promotion also required all held-out candidate items to clear that minimum, a positive lower confidence bound for playable distinctiveness over B, and no mean decline exceeding 0.2 on intent, coherence, scope, completeness or trade-off honesty. The lower confidence bound failed. No thresholds were adjusted.

## Reliability

The judge assigned identical marks across all dimensions on 152/243 outputs, cited one line for all dimensions on 121/243 and raised zero critical flags. The references were in range, but evidence quality was uneven. Many reasons ended at the length limit and some contradicted the selected winner. Treat the 243 minimum scores as weak evidence.

The initial overall choice favored the last position 74/81 times. A post-hoc audit cycled each triplet through both remaining orders with the same model and prompt. Across all 243 presentations the overall counts were X 4, Y 0, Z 227, tie 12. One development rotation supplied identical choices on six attempts with unusable reasoning. Its first choice is retained for positional diagnostics only. All preference summaries, including rotation majorities, are diagnostic and excluded from promotion decisions. Array order is intent, play, scope, overall.

## Human review

Pending separately. Two independent reviewers should receive fresh randomized packets without model results or the key, score individually before comparing triplets and document disagreements. Do not tune the candidate against these held-out results.
