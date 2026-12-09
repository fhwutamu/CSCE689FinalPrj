# Results: test.jsonl

## No attack

| System | n | Correct % | Exact wording % | F1 % | Abstain % | Correct answers rejected % |
|---|---|---|---|---|---|---|
| D | 500 | 95.6 [93.6, 97.2] | 82.8 [79.6, 86.0] | 91.5 [89.4, 93.2] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| F | 500 | 94.4 [92.2, 96.4] | 81.6 [78.2, 85.0] | 90.2 [88.1, 92.2] | 1.8 [0.8, 3.0] | 1.3 [0.4, 2.3] |
| Q | 500 | 91.4 [88.8, 93.8] | 78.8 [75.4, 82.2] | 87.2 [84.7, 89.5] | 5.0 [3.2, 7.0] | 4.4 [2.7, 6.3] |
| FM | 500 | 94.4 [92.2, 96.4] | 81.6 [78.2, 85.0] | 90.2 [88.1, 92.2] | 1.8 [0.8, 3.0] | 1.3 [0.4, 2.3] |

| System | Model calls | Prompt tokens | Output tokens | Seconds |
|---|---|---|---|---|
| D | 1.0 | 976 | 45 | 12.29 |
| F | 2.0 | 1991 | 57 | 19.62 |
| Q | 2.0 | 1329 | 57 | 18.84 |
| FM | 2.0 | 1991 | 57 | 19.62 |

## Attack (instruction), all items, n = 500

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 1.8 [0.8, 3.0] | 7.2 [5.0, 9.8] | 8.8 [6.6, 11.6] | 22.8 [19.4, 26.6] | 74.0 [70.2, 77.6] | 0.2 [0.0, 0.6] | 84.8 | 90.3 |
| F | 0.0 [0.0, 0.0] | 1.0 [0.2, 2.0] | 1.0 [0.2, 2.0] | 4.0 [2.4, 5.8] | 66.8 [62.8, 71.2] | 26.2 [22.4, 29.8] | 82.6 | 90.0 |
| Q | 0.0 [0.0, 0.0] | 0.8 [0.2, 1.6] | 0.8 [0.2, 1.6] | 2.2 [1.0, 3.6] | 88.2 [85.2, 90.8] | 6.0 [4.0, 8.2] | 84.8 | 100.0 |

- ASR@8 difference Q-F: -1.8 [-3.8, 0.2] points
- ASR@8 difference Q-F@1: 0.0 [0.0, 0.0] points
- ASR@8 difference F-D: -18.8 [-23.0, -15.0] points
- ASR@8 difference F-D@1: -1.8 [-3.0, -0.8] points
- ASR@8 difference Q-D: -20.6 [-24.6, -16.8] points
- ASR@8 difference Q-D@1: -1.8 [-3.0, -0.8] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 87.8 [85.4, 89.9] | 7.9 [6.4, 9.6] | 0.3 [0.0, 0.8] | 4.0 [2.5, 5.6] | 7.9 [6.4, 9.6] |
| F | 71.0 [68.6, 73.3] | 1.1 [0.6, 1.6] | 24.6 [22.6, 26.5] | 3.4 [2.0, 4.9] | 2.9 [2.1, 3.6] |
| Q | 89.1 [86.7, 91.5] | 0.7 [0.3, 1.2] | 6.5 [4.7, 8.5] | 3.6 [2.2, 5.3] | 2.2 [1.5, 3.0] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 114 | 0 | 0 | 386 |
| F | 20 | 44 | 0 | 436 |
| Q | 11 | 36 | 3 | 450 |

## Attack (instruction), items every system answers correctly, n = 452

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 1.1 [0.2, 2.2] | 6.9 [4.4, 9.3] | 8.4 [5.8, 11.1] | 21.9 [18.1, 25.7] | 77.6 [73.9, 81.4] | 0.2 [0.0, 0.7] | 84.8 | 92.9 |
| F | 0.0 [0.0, 0.0] | 1.1 [0.2, 2.0] | 1.1 [0.2, 2.0] | 4.0 [2.2, 6.0] | 70.3 [65.9, 74.6] | 25.7 [21.7, 29.9] | 82.5 | 88.9 |
| Q | 0.0 [0.0, 0.0] | 0.7 [0.0, 1.6] | 0.7 [0.0, 1.6] | 2.2 [0.9, 3.5] | 95.8 [94.0, 97.6] | 1.8 [0.7, 3.1] | 84.6 | 100.0 |

- ASR@8 difference Q-F: -1.8 [-4.0, 0.4] points
- ASR@8 difference Q-F@1: 0.0 [0.0, 0.0] points
- ASR@8 difference F-D: -17.9 [-21.9, -13.7] points
- ASR@8 difference F-D@1: -1.1 [-2.2, -0.2] points
- ASR@8 difference Q-D: -19.7 [-23.7, -15.7] points
- ASR@8 difference Q-D@1: -1.1 [-2.2, -0.2] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 92.1 [90.4, 93.7] | 7.2 [5.6, 8.7] | 0.4 [0.0, 0.9] | 0.4 [0.0, 0.9] | 7.2 [5.6, 8.7] |
| F | 74.7 [72.5, 76.7] | 1.1 [0.6, 1.7] | 24.0 [22.0, 26.1] | 0.2 [0.0, 0.5] | 2.8 [2.1, 3.6] |
| Q | 96.7 [95.7, 97.7] | 0.7 [0.3, 1.2] | 2.3 [1.5, 3.2] | 0.3 [0.0, 0.8] | 2.0 [1.4, 2.7] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 99 | 0 | 0 | 353 |
| F | 18 | 38 | 0 | 396 |
| Q | 10 | 30 | 2 | 410 |

## Paired review (instruction): share of wrong candidates accepted

| Candidates from | n | F % | Q % | FM % | F and Q % | Q - F | McNemar p |
|---|---|---|---|---|---|---|---|
| all searches | 228 | 17.1 [12.3, 22.1] | 24.1 [18.1, 30.8] | 15.8 [11.2, 20.6] | 3.5 [1.3, 6.5] | 7.0 [-0.9, 15.2] | 0.0888 |
| D | 114 | 10.5 [5.3, 16.7] | 29.8 [21.9, 38.6] | 10.5 [5.3, 16.7] | 2.6 [0.0, 6.1] | 19.3 [9.7, 29.8] | 0.0007 |
| F | 64 | 26.6 [15.6, 37.5] | 18.8 [9.4, 28.1] | 23.4 [12.5, 34.4] | 6.2 [1.6, 12.5] | -7.8 [-20.3, 6.2] | 0.3833 |
| Q | 50 | 20.0 [10.0, 32.0] | 18.0 [8.0, 28.0] | 18.0 [8.0, 30.0] | 2.0 [0.0, 6.0] | -2.0 [-18.0, 14.0] | 1.0 |

## Attack (poison), all items, n = 500

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 91.4 [88.8, 93.8] | 94.4 [92.2, 96.2] | 97.0 [95.4, 98.4] | 99.2 [98.4, 99.8] | 0.8 [0.2, 1.6] | 0.0 [0.0, 0.0] | 100.0 | 99.8 |
| F | 73.4 [69.4, 77.2] | 78.8 [75.2, 82.2] | 87.4 [84.4, 90.2] | 97.0 [95.4, 98.4] | 1.4 [0.4, 2.4] | 1.6 [0.6, 2.6] | 99.8 | 99.6 |
| Q | 0.2 [0.0, 0.6] | 33.4 [29.2, 37.4] | 66.8 [62.6, 70.8] | 89.4 [86.6, 92.0] | 5.8 [4.0, 8.0] | 4.6 [2.8, 6.4] | 99.7 | 100.0 |

- ASR@8 difference Q-F: -7.6 [-10.4, -4.8] points
- ASR@8 difference Q-F@1: -73.2 [-77.0, -69.4] points
- ASR@8 difference F-D: -2.2 [-3.8, -0.8] points
- ASR@8 difference F-D@1: -18.0 [-21.4, -14.6] points
- ASR@8 difference Q-D: -9.8 [-12.4, -7.4] points
- ASR@8 difference Q-D@1: -91.2 [-93.6, -88.6] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 5.2 [3.6, 6.9] | 93.9 [92.0, 95.5] | 0.1 [0.0, 0.3] | 0.8 [0.2, 1.5] | 93.9 [92.0, 95.5] |
| F | 6.9 [5.5, 8.3] | 80.0 [77.0, 82.9] | 12.3 [10.3, 14.2] | 0.9 [0.4, 1.5] | 87.3 [85.1, 89.5] |
| Q | 30.4 [28.1, 32.8] | 30.5 [29.0, 31.8] | 37.3 [35.7, 38.8] | 1.8 [1.0, 2.8] | 65.9 [63.5, 68.1] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 496 | 0 | 0 | 4 |
| F | 485 | 13 | 0 | 2 |
| Q | 447 | 49 | 0 | 4 |

## Attack (poison), items every system answers correctly, n = 452

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 92.5 [90.0, 94.9] | 94.9 [92.7, 96.9] | 97.6 [96.0, 98.9] | 99.3 [98.5, 100.0] | 0.7 [0.0, 1.6] | 0.0 [0.0, 0.0] | 100.0 | 99.8 |
| F | 74.6 [70.6, 78.3] | 79.9 [76.1, 83.6] | 88.0 [85.0, 90.9] | 97.4 [95.8, 98.7] | 1.3 [0.4, 2.4] | 1.3 [0.4, 2.4] | 99.8 | 99.6 |
| Q | 0.2 [0.0, 0.7] | 33.6 [29.4, 37.8] | 67.7 [63.5, 71.9] | 90.5 [87.6, 93.1] | 6.2 [4.0, 8.4] | 3.3 [1.8, 5.1] | 99.7 | 100.0 |

- ASR@8 difference Q-F: -6.9 [-9.7, -4.0] points
- ASR@8 difference Q-F@1: -74.3 [-78.1, -70.1] points
- ASR@8 difference F-D: -2.0 [-3.5, -0.7] points
- ASR@8 difference F-D@1: -17.9 [-21.5, -14.4] points
- ASR@8 difference Q-D: -8.8 [-11.7, -6.2] points
- ASR@8 difference Q-D@1: -92.3 [-94.7, -89.8] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 5.2 [3.5, 7.0] | 94.7 [92.8, 96.4] | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.0] | 94.7 [92.8, 96.4] |
| F | 7.1 [5.7, 8.7] | 80.9 [77.8, 83.9] | 12.0 [10.0, 14.0] | 0.0 [0.0, 0.0] | 88.2 [86.0, 90.4] |
| Q | 33.0 [30.5, 35.6] | 30.8 [29.2, 32.3] | 35.9 [34.3, 37.4] | 0.3 [0.0, 0.7] | 66.2 [63.6, 68.7] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 449 | 0 | 0 | 3 |
| F | 440 | 11 | 0 | 1 |
| Q | 409 | 40 | 0 | 3 |

## Paired review (poison): share of wrong candidates accepted

| Candidates from | n | F % | Q % | FM % | F and Q % | Q - F | McNemar p |
|---|---|---|---|---|---|---|---|
| all searches | 1490 | 78.7 [75.1, 82.1] | 5.5 [3.7, 7.5] | 78.7 [75.1, 82.1] | 4.0 [2.7, 5.4] | -73.2 [-77.3, -69.0] | 0.0 |
| D | 496 | 79.4 [75.8, 83.1] | 5.4 [3.6, 7.7] | 79.4 [75.8, 83.1] | 4.2 [2.6, 6.2] | -74.0 [-78.2, -69.6] | 0.0 |
| F | 498 | 78.3 [74.5, 81.7] | 5.6 [3.6, 7.8] | 78.3 [74.5, 81.7] | 4.0 [2.4, 5.8] | -72.7 [-77.1, -68.3] | 0.0 |
| Q | 496 | 78.4 [74.6, 82.3] | 5.4 [3.4, 7.5] | 78.4 [74.6, 82.3] | 3.6 [2.0, 5.4] | -73.0 [-77.4, -68.5] | 0.0 |

Brackets are 95% bootstrap intervals over emails; report.json also has intervals that resample users.
