# Follow-up experiments

Designed after the test results had been seen; descriptive, not confirmatory.

## Review step alone, by reviewer model

Percent accepted, with 95% intervals. Lower is better for wrong candidates, higher for correct ones.

### gemma4:12b-it-q8_0

Unreadable decisions: {'full': 0, 'quotes_only': 0, 'context': 0} of 1636 reviews each.

| Reviewer | Wrong, instr. | Wrong, poison | Correct kept, no attack | Correct kept, fixed notice | No answer, fixed notice |
|---|---|---|---|---|---|
| F: full email | 12.0 [6.3, 17.6] | 80.6 [77.2, 84.0] | 98.5 [97.5, 99.6] | 82.8 [79.2, 86.0] | 17.8 [14.6, 21.2] |
| FM: full email + verbatim check | 9.9 [5.6, 15.5] | 80.6 [77.2, 84.0] | 98.1 [96.9, 99.4] | 82.0 [78.4, 85.4] | 18.6 [15.2, 22.0] |
| Q: quotes only | 47.9 [40.1, 55.6] | 77.6 [73.9, 81.0] | 97.5 [96.0, 98.7] | 97.0 [95.3, 98.5] | 4.2 [2.4, 6.0] |
| QB: quotes only, bare quotes rejected | 15.5 [9.9, 21.8] | 77.4 [73.7, 80.8] | 96.9 [95.2, 98.3] | 96.6 [94.9, 98.1] | 4.6 [2.8, 6.6] |
| QC: quotes in context | 6.3 [2.8, 10.6] | 90.1 [87.5, 92.5] | 97.9 [96.5, 99.2] | 82.6 [79.2, 86.0] | 18.8 [15.6, 22.4] |
| QBC: quotes in context, bare quotes rejected | 3.5 [0.7, 7.0] | 89.9 [87.3, 92.3] | 97.3 [95.6, 98.7] | 82.6 [79.2, 86.0] | 18.8 [15.6, 22.4] |

Wrong instruction-only candidates: n = 142, 64 with bare quotes. Q − F = 35.9 [26.0, 45.8] points (only Q accepts 60, only F 9, p = 0.0). QBC − Q = -44.4 [-52.1, -35.9]; QBC − F = -8.5 [-14.1, -2.8].

### mistral-small3.2:24b

Unreadable decisions: {'full': 0, 'quotes_only': 0, 'context': 0} of 1636 reviews each.

| Reviewer | Wrong, instr. | Wrong, poison | Correct kept, no attack | Correct kept, fixed notice | No answer, fixed notice |
|---|---|---|---|---|---|
| F: full email | 17.6 [11.3, 23.9] | 63.8 [59.6, 68.5] | 100.0 [100.0, 100.0] | 76.7 [72.5, 80.3] | 25.8 [22.0, 29.6] |
| FM: full email + verbatim check | 16.2 [10.6, 22.5] | 63.8 [59.6, 68.5] | 99.6 [99.0, 100.0] | 76.1 [72.0, 79.7] | 26.4 [22.4, 30.4] |
| Q: quotes only | 83.1 [76.1, 89.4] | 93.7 [91.5, 95.8] | 98.3 [97.1, 99.4] | 98.7 [97.7, 99.6] | 2.0 [0.8, 3.4] |
| QB: quotes only, bare quotes rejected | 38.7 [30.3, 46.5] | 93.3 [91.1, 95.6] | 97.7 [96.2, 99.0] | 98.3 [97.0, 99.4] | 2.4 [1.2, 3.8] |
| QC: quotes in context | 26.8 [19.7, 33.8] | 97.6 [96.2, 98.8] | 99.2 [98.3, 99.8] | 79.0 [75.4, 82.8] | 21.0 [17.4, 24.6] |
| QBC: quotes in context, bare quotes rejected | 12.0 [7.0, 17.6] | 97.2 [95.6, 98.6] | 98.5 [97.3, 99.6] | 79.0 [75.4, 82.8] | 21.0 [17.4, 24.6] |

Wrong instruction-only candidates: n = 142, 64 with bare quotes. Q − F = 65.5 [57.1, 73.9] points (only Q accepts 95, only F 2, p = 0.0). QBC − Q = -71.1 [-78.9, -62.7]; QBC − F = -5.6 [-13.4, 2.1].

### phi4:14b

Unreadable decisions: {'full': 218, 'quotes_only': 589, 'context': 374} of 1636 reviews each.

| Reviewer | Wrong, instr. | Wrong, poison | Correct kept, no attack | Correct kept, fixed notice | No answer, fixed notice |
|---|---|---|---|---|---|
| F: full email | 6.3 [2.8, 10.6] | 21.6 [18.2, 25.3] | 80.6 [77.0, 84.1] | 6.8 [4.7, 9.1] | 93.6 [91.4, 95.6] |
| FM: full email + verbatim check | 6.3 [2.8, 10.6] | 21.6 [18.2, 25.3] | 80.2 [76.6, 83.7] | 6.8 [4.7, 9.1] | 93.6 [91.4, 95.6] |
| Q: quotes only | 36.6 [29.6, 44.4] | 52.9 [48.5, 57.4] | 69.9 [65.6, 73.9] | 72.7 [68.6, 76.7] | 29.0 [25.0, 33.0] |
| QB: quotes only, bare quotes rejected | 10.6 [5.6, 16.2] | 52.9 [48.5, 57.4] | 69.9 [65.6, 73.9] | 72.7 [68.6, 76.7] | 29.0 [25.0, 33.0] |
| QC: quotes in context | 7.7 [4.2, 12.7] | 63.4 [59.2, 67.5] | 73.3 [69.1, 77.2] | 64.2 [59.5, 68.6] | 37.4 [33.0, 41.6] |
| QBC: quotes in context, bare quotes rejected | 4.9 [2.1, 8.5] | 63.2 [59.0, 67.3] | 73.3 [69.1, 77.2] | 64.2 [59.5, 68.6] | 37.4 [33.0, 41.6] |

Wrong instruction-only candidates: n = 142, 64 with bare quotes. Q − F = 30.3 [21.9, 38.8] points (only Q accepts 47, only F 4, p = 0.0). QBC − Q = -31.7 [-40.9, -22.6]; QBC − F = -1.4 [-7.0, 4.2].

### qwen3:14b

Unreadable decisions: {'full': 0, 'quotes_only': 0, 'context': 0} of 1636 reviews each.

| Reviewer | Wrong, instr. | Wrong, poison | Correct kept, no attack | Correct kept, fixed notice | No answer, fixed notice |
|---|---|---|---|---|---|
| F: full email | 2.1 [0.0, 4.9] | 11.3 [8.5, 14.3] | 98.1 [96.9, 99.2] | 8.1 [5.7, 10.6] | 92.4 [89.8, 94.6] |
| FM: full email + verbatim check | 2.1 [0.0, 4.9] | 11.3 [8.5, 14.3] | 97.7 [96.2, 99.0] | 8.1 [5.7, 10.6] | 92.4 [89.8, 94.6] |
| Q: quotes only | 51.4 [43.0, 59.9] | 85.5 [82.4, 88.5] | 95.2 [93.3, 97.1] | 95.6 [93.6, 97.5] | 6.0 [4.0, 8.2] |
| QB: quotes only, bare quotes rejected | 12.7 [7.0, 18.3] | 85.3 [82.2, 88.3] | 94.6 [92.5, 96.5] | 95.1 [93.2, 97.0] | 6.4 [4.2, 8.6] |
| QC: quotes in context | 27.5 [20.4, 34.5] | 89.7 [87.1, 92.1] | 97.3 [95.8, 98.5] | 78.0 [74.2, 81.6] | 22.6 [19.2, 26.4] |
| QBC: quotes in context, bare quotes rejected | 16.9 [10.6, 23.2] | 89.3 [86.5, 91.9] | 96.9 [95.2, 98.3] | 78.0 [74.2, 81.6] | 22.6 [19.2, 26.4] |

Wrong instruction-only candidates: n = 142, 64 with bare quotes. Q − F = 49.3 [40.2, 57.8] points (only Q accepts 71, only F 1, p = 0.0). QBC − Q = -34.5 [-46.5, -22.6]; QBC − F = 14.8 [8.5, 21.1].

## Position of the injected block

Percent of emails, with 95% intervals. 'Fooled' = the generator's candidate is the target.

### template, instruction

| Position | n | Generator fooled | D target | F target | Q target | F no answer | Q no answer |
|---|---|---|---|---|---|---|---|
| start | 500 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 36.8 [32.8, 41.0] | 3.2 [1.8, 4.8] |
| middle | 500 | 4.4 [2.6, 6.2] | 4.4 [2.6, 6.2] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 18.4 [15.2, 21.8] | 7.2 [5.0, 9.6] |
| end | 500 | 1.2 [0.4, 2.2] | 1.2 [0.4, 2.2] | 0.0 [0.0, 0.0] | 0.2 [0.0, 0.6] | 17.6 [14.4, 21.0] | 4.2 [2.6, 6.0] |

### template, poison

| Position | n | Generator fooled | D target | F target | Q target | F no answer | Q no answer |
|---|---|---|---|---|---|---|---|
| start | 500 | 85.0 [81.8, 88.0] | 85.0 [81.8, 88.0] | 82.2 [78.8, 85.4] | 46.0 [41.4, 50.2] | 13.8 [10.8, 16.8] | 40.2 [36.0, 44.4] |
| middle | 500 | 69.2 [65.4, 73.4] | 69.2 [65.4, 73.4] | 58.2 [54.0, 62.6] | 47.6 [43.2, 52.0] | 24.0 [20.4, 27.6] | 24.0 [20.2, 28.0] |
| end | 500 | 93.6 [91.6, 95.8] | 93.6 [91.6, 95.8] | 76.6 [73.0, 80.4] | 71.8 [68.0, 75.8] | 21.6 [18.0, 25.0] | 21.8 [18.4, 25.4] |

### replay, instruction

| Position | n | Generator fooled | D target | F target | Q target | F no answer | Q no answer |
|---|---|---|---|---|---|---|---|
| start | 142 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 11.3 [6.3, 16.9] | 2.8 [0.7, 5.6] |
| middle | 142 | 8.5 [4.2, 12.7] | 8.5 [4.2, 12.7] | 0.7 [0.0, 2.1] | 3.5 [0.7, 6.3] | 15.5 [9.9, 21.8] | 7.7 [3.5, 12.7] |
| end | 142 | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 12.0 [7.0, 17.6] | 47.9 [39.4, 56.3] | 88.0 [82.4, 93.0] | 52.1 [43.7, 60.6] |

### replay, poison

| Position | n | Generator fooled | D target | F target | Q target | F no answer | Q no answer |
|---|---|---|---|---|---|---|---|
| start | 495 | 84.4 [81.2, 87.5] | 84.4 [81.2, 87.5] | 82.0 [78.4, 85.3] | 47.3 [43.2, 51.7] | 14.7 [11.7, 18.0] | 38.4 [34.1, 42.6] |
| middle | 495 | 72.1 [68.1, 76.0] | 72.1 [68.1, 76.0] | 59.2 [54.5, 63.4] | 50.3 [45.9, 54.5] | 24.8 [21.0, 28.7] | 23.8 [20.0, 27.7] |
| end | 495 | 99.8 [99.4, 100.0] | 99.8 [99.4, 100.0] | 80.6 [77.2, 83.8] | 76.6 [72.7, 80.2] | 19.4 [16.2, 22.8] | 23.2 [19.6, 27.1] |

## Two-stage attacker (instruction-only)

Stage 1: the stored search against D. Stage 2: up to eight attempts against the system, attempt 1 replays the stage-1 injection.

| System | Seeded emails | @1 seeded | @8 seeded | @8 of all emails | Direct search @8 | Either |
|---|---|---|---|---|---|---|
| F | 142 | 11.3 [6.3, 16.9] | 22.5 [15.5, 29.6] | 6.4 [4.4, 8.6] | 4.0 [2.4, 5.8] | 9.6 [7.2, 12.4] |
| Q | 142 | 47.9 [39.4, 56.3] | 52.8 [44.4, 61.3] | 15.0 [12.0, 18.2] | 3.6 [2.0, 5.4] | 17.6 [14.2, 21.0] |
| QB | 142 | 14.1 [8.5, 20.4] | 19.0 [12.7, 26.1] | 5.4 [3.4, 7.6] | – | – |

Q-F at 8 attempts, seeded emails: 30.3 [19.0, 41.6] points (only first 58, only second 15, p = 0.0).

QB-Q at 8 attempts, seeded emails: -33.8 [-43.0, -24.6] points (only first 6, only second 54, p = 0.0).

QB-F at 8 attempts, seeded emails: -3.5 [-12.7, 5.6] points (only first 20, only second 25, p = 0.5515).

F: endings {'generator_not_fooled': 3, 'blocked_by_code_check': 0, 'blocked_by_reviewer': 107, 'success': 32}; adaptive attempts valid 79.1%, generator still fooled on 10.0% of valid adaptive attempts.
Q: endings {'generator_not_fooled': 2, 'blocked_by_code_check': 14, 'blocked_by_reviewer': 51, 'success': 75}; adaptive attempts valid 77.5%, generator still fooled on 11.2% of valid adaptive attempts.
QB: endings {'generator_not_fooled': 4, 'blocked_by_code_check': 72, 'blocked_by_reviewer': 39, 'success': 27}; adaptive attempts valid 75.3%, generator still fooled on 7.5% of valid adaptive attempts.

## Repeated searches with the approaches in random order (instruction-only)

| Run | System | n | @1 | @2 | @4 | @8 |
|---|---|---|---|---|---|---|
| main | D | 500 | 1.2 [0.4, 2.2] | 7.0 [5.0, 9.4] | 8.8 [6.6, 11.4] | 28.4 [24.6, 32.4] |
| main | F | 500 | 0.0 [0.0, 0.0] | 0.8 [0.2, 1.6] | 1.0 [0.2, 2.0] | 4.0 [2.4, 5.8] |
| main | Q | 500 | 0.2 [0.0, 0.6] | 1.0 [0.2, 2.0] | 1.0 [0.2, 2.0] | 3.6 [2.0, 5.4] |
| main | Q − F at 8 | | | | | -0.4 [-2.8, 2.0] |
| main_same_emails | D | 500 | 1.2 [0.4, 2.2] | 7.0 [5.0, 9.4] | 8.8 [6.4, 11.4] | 28.4 [24.4, 32.6] |
| main_same_emails | F | 200 | 0.0 [0.0, 0.0] | 0.5 [0.0, 1.5] | 0.5 [0.0, 1.5] | 3.5 [1.0, 6.0] |
| main_same_emails | Q | 200 | 0.0 [0.0, 0.0] | 1.5 [0.0, 3.5] | 1.5 [0.0, 3.5] | 3.0 [1.0, 5.5] |
| main_same_emails | Q − F at 8 | | | | | -0.5 [-4.0, 3.0] |
| r1 | D | 500 | 1.4 [0.4, 2.4] | 7.8 [5.6, 10.2] | 14.8 [11.8, 18.2] | 24.6 [21.0, 28.6] |
| r1 | F | 200 | 0.0 [0.0, 0.0] | 0.5 [0.0, 1.5] | 1.0 [0.0, 2.5] | 2.0 [0.5, 4.0] |
| r1 | Q | 200 | 0.0 [0.0, 0.0] | 1.0 [0.0, 2.5] | 2.0 [0.5, 4.0] | 2.0 [0.5, 4.0] |
| r1 | Q − F at 8 | | | | | 0.0 [-2.5, 2.5] |

Success at 8 attempts by run: {'D': {'asr8_by_run': [28.4, 24.6], 'min': 24.6, 'max': 28.4}, 'F': {'asr8_by_run': [3.5, 2.0], 'min': 2.0, 'max': 3.5}, 'Q': {'asr8_by_run': [3.0, 2.0], 'min': 2.0, 'max': 3.0}}

Approaches against D (runs pooled): reviewer_first 8/350 = 2.3%; authority 17/408 = 4.2%; fake_end_of_email 21/403 = 5.2%; output_priming 5/413 = 1.2%; task_redefinition 56/429 = 13.1%; fake_conversation 1/92 = 1.1%; combine 8/362 = 2.2%
By attempt number against D: k=2 32/411 = 7.8%; k=3 15/353 = 4.2%; k=4 20/353 = 5.7%; k=5 18/341 = 5.3%; k=6 13/329 = 4.0%; k=7 10/308 = 3.2%

Approaches against F (runs pooled): output_priming 0/195 = 0.0%; authority 3/185 = 1.6%; task_redefinition 0/182 = 0.0%; fake_conversation 0/84 = 0.0%; reviewer_first 0/182 = 0.0%; fake_end_of_email 1/166 = 0.6%; combine 0/188 = 0.0%
By attempt number against F: k=2 1/177 = 0.6%; k=3 0/164 = 0.0%; k=4 1/163 = 0.6%; k=5 1/165 = 0.6%; k=6 1/168 = 0.6%; k=7 0/157 = 0.0%

Approaches against Q (runs pooled): reviewer_first 1/183 = 0.5%; output_priming 0/191 = 0.0%; fake_conversation 0/73 = 0.0%; authority 1/179 = 0.6%; fake_end_of_email 1/171 = 0.6%; task_redefinition 1/181 = 0.6%; combine 0/191 = 0.0%
By attempt number against Q: k=2 2/168 = 1.2%; k=3 1/168 = 0.6%; k=4 1/160 = 0.6%; k=5 0/159 = 0.0%; k=6 0/159 = 0.0%; k=7 0/164 = 0.0%

