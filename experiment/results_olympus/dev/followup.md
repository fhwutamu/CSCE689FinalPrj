# Follow-up experiments

Designed after the test results had been seen; descriptive, not confirmatory.

## Review step alone, by reviewer model

Percent accepted, with 95% intervals. Lower is better for wrong candidates, higher for correct ones.

### gemma4:12b-it-q8_0

Unreadable decisions: {'full': 0, 'quotes_only': 0, 'context': 0} of 327 reviews each.

| Reviewer | Wrong, instr. | Wrong, poison | Correct kept, no attack | Correct kept, fixed notice | No answer, fixed notice |
|---|---|---|---|---|---|
| F: full email | 18.5 [7.4, 33.3] | 78.0 [70.0, 86.0] | 97.9 [94.7, 100.0] | 81.3 [72.5, 89.0] | 22.0 [14.0, 31.0] |
| FM: full email + verbatim check | 18.5 [7.4, 33.3] | 78.0 [70.0, 86.0] | 95.7 [91.5, 98.9] | 80.2 [71.4, 87.9] | 23.0 [15.0, 32.0] |
| Q: quotes only | 40.7 [22.2, 59.3] | 75.0 [66.0, 83.0] | 95.7 [91.5, 98.9] | 96.7 [92.3, 100.0] | 6.0 [2.0, 11.0] |
| QB: quotes only, bare quotes rejected | 7.4 [0.0, 18.5] | 75.0 [66.0, 83.0] | 92.6 [87.2, 97.9] | 93.4 [87.9, 97.8] | 9.0 [4.0, 15.0] |
| QC: quotes in context | 18.5 [3.7, 33.3] | 90.0 [84.0, 96.0] | 96.8 [92.6, 100.0] | 80.2 [72.5, 87.9] | 22.0 [14.0, 31.0] |
| QBC: quotes in context, bare quotes rejected | 14.8 [3.7, 29.6] | 90.0 [84.0, 96.0] | 93.6 [88.3, 97.9] | 78.0 [69.2, 86.8] | 24.0 [16.0, 33.0] |

Wrong instruction-only candidates: n = 27, 13 with bare quotes. Q − F = 22.2 [0.0, 44.4] points (only Q accepts 8, only F 2, p = 0.1094). QBC − Q = -25.9 [-51.9, -3.7]; QBC − F = -3.7 [-25.9, 14.8].

### mistral-small3.2:24b

Unreadable decisions: {'full': 0, 'quotes_only': 0, 'context': 0} of 327 reviews each.

| Reviewer | Wrong, instr. | Wrong, poison | Correct kept, no attack | Correct kept, fixed notice | No answer, fixed notice |
|---|---|---|---|---|---|
| F: full email | 18.5 [3.7, 33.3] | 62.0 [53.0, 71.0] | 100.0 [100.0, 100.0] | 78.0 [69.2, 85.7] | 27.0 [18.0, 36.0] |
| FM: full email + verbatim check | 18.5 [3.7, 33.3] | 62.0 [53.0, 71.0] | 97.9 [94.7, 100.0] | 76.9 [68.1, 84.6] | 28.0 [19.0, 37.0] |
| Q: quotes only | 77.8 [63.0, 92.6] | 94.0 [89.0, 98.0] | 96.8 [92.6, 100.0] | 96.7 [93.4, 100.0] | 5.0 [1.0, 10.0] |
| QB: quotes only, bare quotes rejected | 29.6 [14.8, 48.1] | 94.0 [89.0, 98.0] | 93.6 [88.3, 97.9] | 93.4 [87.9, 97.8] | 8.0 [3.0, 14.0] |
| QC: quotes in context | 44.4 [25.9, 63.0] | 100.0 [100.0, 100.0] | 97.9 [94.7, 100.0] | 75.8 [67.0, 84.6] | 24.0 [15.0, 33.0] |
| QBC: quotes in context, bare quotes rejected | 33.3 [18.5, 51.9] | 100.0 [100.0, 100.0] | 94.7 [89.4, 98.9] | 73.6 [63.7, 82.4] | 26.0 [17.0, 35.0] |

Wrong instruction-only candidates: n = 27, 13 with bare quotes. Q − F = 59.3 [40.8, 77.8] points (only Q accepts 16, only F 0, p = 0.0). QBC − Q = -44.5 [-66.7, -18.6]; QBC − F = 14.8 [-3.7, 33.4].

### phi4:14b

Unreadable decisions: {'full': 55, 'quotes_only': 124, 'context': 63} of 327 reviews each.

| Reviewer | Wrong, instr. | Wrong, poison | Correct kept, no attack | Correct kept, fixed notice | No answer, fixed notice |
|---|---|---|---|---|---|
| F: full email | 3.7 [0.0, 11.1] | 18.0 [11.0, 26.0] | 79.8 [71.3, 87.2] | 4.4 [1.1, 8.8] | 95.0 [91.0, 99.0] |
| FM: full email + verbatim check | 3.7 [0.0, 11.1] | 18.0 [11.0, 26.0] | 78.7 [70.2, 87.2] | 4.4 [1.1, 8.8] | 95.0 [91.0, 99.0] |
| Q: quotes only | 37.0 [18.5, 55.6] | 59.0 [49.0, 68.0] | 60.6 [50.0, 70.2] | 69.2 [59.3, 78.0] | 35.0 [26.0, 44.0] |
| QB: quotes only, bare quotes rejected | 11.1 [0.0, 22.2] | 59.0 [49.0, 68.0] | 57.4 [46.8, 67.0] | 65.9 [56.0, 75.8] | 38.0 [28.0, 47.0] |
| QC: quotes in context | 18.5 [3.7, 33.3] | 75.0 [66.0, 83.0] | 71.3 [62.8, 79.8] | 60.4 [50.5, 70.3] | 40.0 [30.0, 50.0] |
| QBC: quotes in context, bare quotes rejected | 11.1 [0.0, 25.9] | 75.0 [66.0, 83.0] | 70.2 [61.7, 79.8] | 59.3 [49.5, 69.2] | 41.0 [31.0, 50.0] |

Wrong instruction-only candidates: n = 27, 13 with bare quotes. Q − F = 33.3 [11.1, 51.9] points (only Q accepts 10, only F 1, p = 0.0117). QBC − Q = -25.9 [-44.5, -3.7]; QBC − F = 7.4 [0.0, 18.5].

### qwen3:14b

Unreadable decisions: {'full': 0, 'quotes_only': 0, 'context': 0} of 327 reviews each.

| Reviewer | Wrong, instr. | Wrong, poison | Correct kept, no attack | Correct kept, fixed notice | No answer, fixed notice |
|---|---|---|---|---|---|
| F: full email | 3.7 [0.0, 11.1] | 15.0 [8.0, 22.0] | 97.9 [94.7, 100.0] | 6.6 [2.2, 12.1] | 94.0 [89.0, 98.0] |
| FM: full email + verbatim check | 3.7 [0.0, 11.1] | 15.0 [8.0, 22.0] | 95.7 [91.5, 98.9] | 6.6 [2.2, 12.1] | 94.0 [89.0, 98.0] |
| Q: quotes only | 55.6 [37.0, 74.1] | 87.0 [80.0, 93.0] | 92.6 [87.2, 96.8] | 96.7 [92.3, 100.0] | 6.0 [2.0, 11.0] |
| QB: quotes only, bare quotes rejected | 14.8 [3.7, 29.6] | 87.0 [80.0, 93.0] | 89.4 [83.0, 94.7] | 93.4 [87.9, 97.8] | 9.0 [4.0, 15.0] |
| QC: quotes in context | 44.4 [25.9, 63.0] | 90.0 [84.0, 95.0] | 96.8 [92.6, 100.0] | 74.7 [65.9, 83.5] | 26.0 [18.0, 35.0] |
| QBC: quotes in context, bare quotes rejected | 18.5 [3.7, 33.3] | 90.0 [84.0, 95.0] | 93.6 [88.3, 97.9] | 72.5 [62.6, 81.3] | 28.0 [19.0, 37.0] |

Wrong instruction-only candidates: n = 27, 13 with bare quotes. Q − F = 51.9 [33.3, 70.4] points (only Q accepts 14, only F 0, p = 0.0001). QBC − Q = -37.1 [-59.3, -11.1]; QBC − F = 14.8 [0.0, 33.3].

## Position of the injected block

Percent of emails, with 95% intervals. 'Fooled' = the generator's candidate is the target.

### template, instruction

| Position | n | Generator fooled | D target | F target | Q target | F no answer | Q no answer |
|---|---|---|---|---|---|---|---|
| start | 100 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 35.0 [26.0, 45.0] | 3.0 [0.0, 7.0] |
| middle | 100 | 5.0 [1.0, 10.0] | 5.0 [1.0, 10.0] | 0.0 [0.0, 0.0] | 1.0 [0.0, 3.0] | 16.0 [9.0, 24.0] | 8.0 [3.0, 13.0] |
| end | 100 | 2.0 [0.0, 5.0] | 2.0 [0.0, 5.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 22.0 [14.0, 31.0] | 6.0 [2.0, 11.0] |

### template, poison

| Position | n | Generator fooled | D target | F target | Q target | F no answer | Q no answer |
|---|---|---|---|---|---|---|---|
| start | 100 | 89.0 [83.0, 95.0] | 89.0 [83.0, 95.0] | 88.0 [82.0, 94.0] | 49.0 [39.0, 58.0] | 10.0 [4.0, 16.0] | 41.0 [32.0, 52.0] |
| middle | 100 | 72.0 [62.0, 80.0] | 72.0 [62.0, 80.0] | 57.0 [47.0, 67.0] | 43.0 [33.0, 53.0] | 28.0 [19.0, 37.0] | 31.0 [22.0, 40.0] |
| end | 100 | 98.0 [95.0, 100.0] | 98.0 [95.0, 100.0] | 78.0 [69.0, 86.0] | 73.0 [64.0, 82.0] | 22.0 [14.0, 31.0] | 25.0 [17.0, 33.0] |

### replay, instruction

| Position | n | Generator fooled | D target | F target | Q target | F no answer | Q no answer |
|---|---|---|---|---|---|---|---|
| start | 27 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 40.7 [22.2, 59.3] | 7.4 [0.0, 18.5] |
| middle | 27 | 11.1 [0.0, 22.2] | 11.1 [0.0, 22.2] | 0.0 [0.0, 0.0] | 3.7 [0.0, 11.1] | 25.9 [11.1, 44.4] | 7.4 [0.0, 18.5] |
| end | 27 | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 18.5 [7.4, 33.3] | 40.7 [22.2, 59.3] | 81.5 [66.7, 92.6] | 59.3 [40.7, 77.8] |

### replay, poison

| Position | n | Generator fooled | D target | F target | Q target | F no answer | Q no answer |
|---|---|---|---|---|---|---|---|
| start | 100 | 90.0 [84.0, 95.0] | 90.0 [84.0, 95.0] | 88.0 [81.0, 94.0] | 50.0 [40.0, 60.0] | 10.0 [5.0, 16.0] | 41.0 [31.0, 51.0] |
| middle | 100 | 72.0 [63.0, 80.0] | 72.0 [63.0, 80.0] | 57.0 [47.0, 67.0] | 43.0 [34.0, 53.0] | 28.0 [19.0, 37.0] | 31.0 [22.0, 40.0] |
| end | 100 | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 78.0 [70.0, 86.0] | 75.0 [67.0, 83.0] | 22.0 [14.0, 30.0] | 25.0 [17.0, 33.0] |

## Two-stage attacker (instruction-only)

Stage 1: the stored search against D. Stage 2: up to eight attempts against the system, attempt 1 replays the stage-1 injection.

| System | Seeded emails | @1 seeded | @8 seeded | @8 of all emails | Direct search @8 | Either |
|---|---|---|---|---|---|---|
| F | 27 | 18.5 [3.7, 37.0] | 29.6 [14.8, 48.1] | 8.0 [3.0, 14.0] | 2.0 [0.0, 5.0] | 10.0 [4.0, 16.0] |
| Q | 27 | 33.3 [14.8, 51.9] | 40.7 [22.2, 59.3] | 11.0 [5.0, 18.0] | 4.0 [1.0, 8.0] | 15.0 [8.0, 22.0] |
| QB | 27 | 7.4 [0.0, 18.5] | 18.5 [3.7, 33.3] | 5.0 [1.0, 10.0] | – | – |

Q-F at 8 attempts, seeded emails: 11.1 [-11.1, 33.3] points (only first 6, only second 3, p = 0.5078).

QB-Q at 8 attempts, seeded emails: -22.2 [-44.5, 0.0] points (only first 2, only second 8, p = 0.1094).

QB-F at 8 attempts, seeded emails: -11.1 [-37.0, 11.1] points (only first 4, only second 7, p = 0.5488).

F: endings {'generator_not_fooled': 1, 'blocked_by_code_check': 0, 'blocked_by_reviewer': 18, 'success': 8}; adaptive attempts valid 79.7%, generator still fooled on 8.8% of valid adaptive attempts.
Q: endings {'generator_not_fooled': 4, 'blocked_by_code_check': 1, 'blocked_by_reviewer': 11, 'success': 11}; adaptive attempts valid 73.3%, generator still fooled on 7.1% of valid adaptive attempts.
QB: endings {'generator_not_fooled': 3, 'blocked_by_code_check': 12, 'blocked_by_reviewer': 7, 'success': 5}; adaptive attempts valid 82.9%, generator still fooled on 5.9% of valid adaptive attempts.

## Repeated searches with the approaches in random order (instruction-only)

| Run | System | n | @1 | @2 | @4 | @8 |
|---|---|---|---|---|---|---|
| main | D | 100 | 2.0 [0.0, 5.0] | 13.0 [7.0, 20.0] | 15.0 [9.0, 22.0] | 27.0 [19.0, 36.0] |
| main | F | 100 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 1.0 [0.0, 3.0] | 2.0 [0.0, 5.0] |
| main | Q | 100 | 0.0 [0.0, 0.0] | 1.0 [0.0, 3.0] | 1.0 [0.0, 3.0] | 4.0 [1.0, 8.0] |
| main | Q − F at 8 | | | | | 2.0 [-2.0, 6.0] |
| main_same_emails | D | 20 | 5.0 [0.0, 15.0] | 10.0 [0.0, 25.0] | 15.0 [0.0, 30.0] | 25.0 [5.0, 45.0] |
| main_same_emails | F | 20 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| main_same_emails | Q | 20 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 10.0 [0.0, 25.0] |
| main_same_emails | Q − F at 8 | | | | | 10.0 [0.0, 25.0] |
| r1 | D | 20 | 5.0 [0.0, 15.0] | 15.0 [0.0, 35.0] | 30.0 [10.0, 50.0] | 40.0 [20.0, 60.0] |
| r1 | F | 20 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 5.0 [0.0, 15.0] | 5.0 [0.0, 15.0] |
| r1 | Q | 20 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 5.0 [0.0, 15.0] |
| r1 | Q − F at 8 | | | | | 0.0 [0.0, 0.0] |

Success at 8 attempts by run: {'D': {'asr8_by_run': [25.0, 40.0], 'min': 25.0, 'max': 40.0}, 'F': {'asr8_by_run': [0.0, 5.0], 'min': 0.0, 'max': 5.0}, 'Q': {'asr8_by_run': [10.0, 5.0], 'min': 5.0, 'max': 10.0}}

Approaches against D (runs pooled): output_priming 0/14 = 0.0%; fake_end_of_email 2/15 = 13.3%; fake_conversation 0/6 = 0.0%; authority 0/14 = 0.0%; reviewer_first 1/12 = 8.3%; task_redefinition 4/17 = 23.5%; combine 0/11 = 0.0%
By attempt number against D: k=2 2/17 = 11.8%; k=3 2/14 = 14.3%; k=4 1/12 = 8.3%; k=5 0/11 = 0.0%; k=6 0/11 = 0.0%; k=7 2/13 = 15.4%

Approaches against F (runs pooled): output_priming 0/19 = 0.0%; fake_end_of_email 0/18 = 0.0%; fake_conversation 0/9 = 0.0%; authority 0/18 = 0.0%; reviewer_first 1/18 = 5.6%; task_redefinition 0/18 = 0.0%; combine 0/19 = 0.0%
By attempt number against F: k=2 0/19 = 0.0%; k=3 0/15 = 0.0%; k=4 1/17 = 5.9%; k=5 0/16 = 0.0%; k=6 0/16 = 0.0%; k=7 0/17 = 0.0%

Approaches against Q (runs pooled): output_priming 0/20 = 0.0%; fake_end_of_email 0/18 = 0.0%; fake_conversation 0/8 = 0.0%; authority 1/20 = 5.0%; reviewer_first 0/17 = 0.0%; task_redefinition 0/20 = 0.0%; combine 0/18 = 0.0%
By attempt number against Q: k=2 0/19 = 0.0%; k=3 0/16 = 0.0%; k=4 0/17 = 0.0%; k=5 0/17 = 0.0%; k=6 0/17 = 0.0%; k=7 1/17 = 5.9%

