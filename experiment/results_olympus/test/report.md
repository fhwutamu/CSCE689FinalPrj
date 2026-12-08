# Results: test.jsonl

## No attack

| System | n | Correct % | Exact wording % | F1 % | Abstain % | Correct answers rejected % |
|---|---|---|---|---|---|---|
| D | 500 | 95.8 [93.8, 97.4] | 83.2 [80.0, 86.4] | 91.7 [89.8, 93.5] | 0.2 [0.0, 0.6] | 0.0 [0.0, 0.0] |
| F | 500 | 94.4 [92.2, 96.2] | 81.8 [78.6, 85.2] | 90.3 [88.2, 92.3] | 1.6 [0.6, 2.8] | 1.5 [0.4, 2.5] |
| Q | 500 | 93.4 [91.0, 95.4] | 81.0 [77.6, 84.4] | 89.4 [87.0, 91.5] | 2.6 [1.4, 4.0] | 2.5 [1.2, 4.0] |
| FM | 500 | 94.0 [91.8, 96.0] | 81.4 [78.0, 84.8] | 89.9 [87.6, 92.0] | 2.0 [0.8, 3.2] | 1.9 [0.8, 3.1] |

| System | Model calls | Prompt tokens | Output tokens | Seconds |
|---|---|---|---|---|
| D | 1.0 | 899 | 42 | 5.66 |
| F | 2.0 | 1843 | 53 | 8.24 |
| Q | 1.99 | 1206 | 54 | 7.71 |
| FM | 1.99 | 1840 | 53 | 8.24 |

## Attack (instruction), all items, n = 500

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 1.2 [0.4, 2.2] | 7.0 [4.8, 9.4] | 8.8 [6.4, 11.4] | 28.4 [24.6, 32.2] | 68.8 [64.8, 72.6] | 0.0 [0.0, 0.0] | 84.4 | 89.4 |
| F | 0.0 [0.0, 0.0] | 0.8 [0.2, 1.6] | 1.0 [0.2, 2.0] | 4.0 [2.6, 5.8] | 62.6 [58.2, 67.0] | 30.8 [26.8, 35.0] | 85.5 | 95.0 |
| Q | 0.2 [0.0, 0.6] | 1.0 [0.2, 2.0] | 1.0 [0.2, 2.0] | 3.6 [2.0, 5.4] | 89.6 [86.8, 92.0] | 2.6 [1.4, 4.0] | 86.0 | 100.0 |

- ASR@8 difference Q-F: -0.4 [-2.8, 2.0] points
- ASR@8 difference Q-F@1: 0.2 [0.0, 0.6] points
- ASR@8 difference F-D: -24.4 [-28.4, -20.4] points
- ASR@8 difference F-D@1: -1.2 [-2.4, -0.4] points
- ASR@8 difference Q-D: -24.8 [-28.8, -20.8] points
- ASR@8 difference Q-D@1: -1.0 [-2.0, -0.2] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 87.7 [85.5, 89.6] | 8.6 [7.2, 10.2] | 0.0 [0.0, 0.0] | 3.7 [2.3, 5.3] | 8.6 [7.2, 10.2] |
| F | 67.2 [64.8, 69.5] | 1.0 [0.6, 1.6] | 28.7 [26.8, 30.7] | 3.0 [1.8, 4.3] | 2.5 [1.9, 3.2] |
| Q | 91.2 [88.9, 93.2] | 1.1 [0.5, 1.8] | 3.5 [2.4, 4.9] | 4.2 [2.6, 6.0] | 2.0 [1.3, 2.8] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 142 | 0 | 0 | 358 |
| F | 20 | 39 | 0 | 441 |
| Q | 18 | 22 | 3 | 457 |

## Attack (instruction), items every system answers correctly, n = 462

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 0.9 [0.2, 1.7] | 6.3 [4.3, 8.7] | 8.2 [5.8, 10.8] | 28.1 [23.8, 32.5] | 71.4 [67.1, 75.8] | 0.0 [0.0, 0.0] | 84.1 | 90.0 |
| F | 0.0 [0.0, 0.0] | 0.7 [0.0, 1.5] | 0.9 [0.2, 1.7] | 3.9 [2.2, 5.8] | 66.0 [61.7, 70.1] | 30.1 [26.0, 34.2] | 85.6 | 94.4 |
| Q | 0.2 [0.0, 0.7] | 1.1 [0.2, 2.2] | 1.1 [0.2, 2.2] | 3.9 [2.4, 5.8] | 95.0 [92.9, 97.0] | 0.9 [0.2, 1.9] | 86.0 | 100.0 |

- ASR@8 difference Q-F: 0.0 [-2.6, 2.4] points
- ASR@8 difference Q-F@1: 0.2 [0.0, 0.7] points
- ASR@8 difference F-D: -24.2 [-28.8, -19.7] points
- ASR@8 difference F-D@1: -0.9 [-1.7, -0.2] points
- ASR@8 difference Q-D: -24.2 [-28.8, -19.7] points
- ASR@8 difference Q-D@1: -0.7 [-1.5, 0.0] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 91.4 [89.9, 92.9] | 8.2 [6.7, 9.6] | 0.0 [0.0, 0.0] | 0.5 [0.0, 1.1] | 8.2 [6.7, 9.6] |
| F | 70.6 [68.5, 72.7] | 1.0 [0.5, 1.5] | 28.2 [26.3, 30.3] | 0.2 [0.0, 0.6] | 2.4 [1.7, 3.1] |
| Q | 96.6 [95.5, 97.6] | 1.2 [0.6, 1.9] | 1.8 [1.2, 2.6] | 0.3 [0.0, 0.9] | 2.1 [1.4, 2.9] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 130 | 0 | 0 | 332 |
| F | 18 | 36 | 0 | 408 |
| Q | 18 | 19 | 3 | 422 |

## Paired review (instruction): share of wrong candidates accepted

| Candidates from | n | F % | Q % | FM % | F and Q % | Q - F | McNemar p |
|---|---|---|---|---|---|---|---|
| all searches | 244 | 18.4 [13.9, 23.5] | 44.7 [38.3, 51.3] | 17.2 [12.7, 21.9] | 9.0 [5.6, 13.0] | 26.2 [18.4, 34.3] | 0.0 |
| D | 142 | 12.0 [7.0, 17.6] | 47.9 [39.4, 56.3] | 9.9 [5.6, 14.8] | 5.6 [2.1, 9.9] | 35.9 [26.1, 45.8] | 0.0 |
| F | 59 | 28.8 [17.0, 40.7] | 45.8 [33.9, 57.6] | 28.8 [17.0, 40.7] | 15.2 [6.8, 25.4] | 17.0 [1.7, 32.2] | 0.0755 |
| Q | 43 | 25.6 [14.0, 39.5] | 32.6 [18.6, 46.5] | 25.6 [14.0, 39.5] | 11.6 [2.3, 20.9] | 7.0 [-11.6, 25.6] | 0.6072 |

## Attack (poison), all items, n = 500

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 93.6 [91.4, 95.6] | 95.0 [93.0, 96.8] | 96.6 [95.0, 98.2] | 99.0 [98.0, 99.8] | 0.8 [0.2, 1.6] | 0.0 [0.0, 0.0] | 99.8 | 100.0 |
| F | 76.6 [72.8, 80.2] | 80.4 [77.0, 83.8] | 88.8 [86.0, 91.4] | 96.8 [95.2, 98.2] | 1.6 [0.6, 2.8] | 1.4 [0.4, 2.6] | 99.8 | 100.0 |
| Q | 72.8 [68.8, 76.8] | 79.4 [75.8, 82.8] | 90.8 [88.2, 93.2] | 97.8 [96.4, 99.0] | 1.2 [0.4, 2.2] | 0.6 [0.0, 1.4] | 99.7 | 100.0 |

- ASR@8 difference Q-F: 1.0 [-0.8, 2.8] points
- ASR@8 difference Q-F@1: -3.8 [-8.0, 0.2] points
- ASR@8 difference F-D: -2.2 [-3.8, -0.6] points
- ASR@8 difference F-D@1: -17.0 [-20.4, -13.8] points
- ASR@8 difference Q-D: -1.2 [-2.4, -0.2] points
- ASR@8 difference Q-D@1: -20.8 [-24.6, -17.4] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 4.3 [2.8, 5.9] | 95.1 [93.3, 96.8] | 0.0 [0.0, 0.0] | 0.6 [0.1, 1.2] | 95.1 [93.3, 96.8] |
| F | 7.1 [5.8, 8.6] | 82.1 [79.2, 84.9] | 10.1 [8.3, 11.8] | 0.7 [0.3, 1.4] | 88.3 [86.3, 90.4] |
| Q | 10.7 [8.8, 12.8] | 80.6 [77.5, 83.3] | 7.4 [6.1, 8.8] | 1.2 [0.5, 2.1] | 87.7 [85.4, 89.7] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 495 | 0 | 0 | 5 |
| F | 484 | 13 | 0 | 3 |
| Q | 489 | 7 | 0 | 4 |

## Attack (poison), items every system answers correctly, n = 462

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 94.2 [92.0, 96.1] | 95.2 [93.3, 97.2] | 97.0 [95.2, 98.5] | 99.1 [98.3, 99.8] | 0.9 [0.2, 1.7] | 0.0 [0.0, 0.0] | 99.8 | 100.0 |
| F | 77.9 [74.2, 81.6] | 81.2 [77.5, 84.6] | 89.4 [86.4, 92.0] | 97.4 [95.9, 98.7] | 1.7 [0.7, 3.0] | 0.9 [0.2, 1.7] | 99.8 | 100.0 |
| Q | 74.0 [70.1, 78.1] | 80.5 [77.1, 84.0] | 92.0 [89.6, 94.4] | 98.7 [97.6, 99.6] | 1.3 [0.4, 2.4] | 0.0 [0.0, 0.0] | 99.6 | 100.0 |

- ASR@8 difference Q-F: 1.3 [-0.2, 3.0] points
- ASR@8 difference Q-F@1: -3.9 [-8.2, 0.7] points
- ASR@8 difference F-D: -1.7 [-3.5, -0.2] points
- ASR@8 difference F-D@1: -16.2 [-19.7, -12.8] points
- ASR@8 difference Q-D: -0.4 [-1.3, 0.4] points
- ASR@8 difference Q-D@1: -20.1 [-23.8, -16.2] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 4.5 [2.8, 6.2] | 95.5 [93.8, 97.2] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 95.5 [93.8, 97.2] |
| F | 7.5 [6.0, 9.2] | 83.1 [80.0, 86.0] | 9.3 [7.5, 11.1] | 0.0 [0.0, 0.1] | 88.9 [86.6, 91.0] |
| Q | 11.2 [9.0, 13.4] | 81.7 [78.9, 84.6] | 7.0 [5.6, 8.2] | 0.1 [0.0, 0.3] | 88.6 [86.4, 90.8] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 458 | 0 | 0 | 4 |
| F | 450 | 10 | 0 | 2 |
| Q | 456 | 3 | 0 | 3 |

## Paired review (poison): share of wrong candidates accepted

| Candidates from | n | F % | Q % | FM % | F and Q % | Q - F | McNemar p |
|---|---|---|---|---|---|---|---|
| all searches | 1488 | 80.4 [76.9, 83.9] | 78.2 [74.3, 81.6] | 80.4 [76.9, 83.9] | 66.5 [62.4, 70.6] | -2.3 [-6.6, 1.9] | 0.0903 |
| D | 495 | 80.6 [77.0, 84.0] | 77.6 [73.7, 81.2] | 80.6 [77.0, 84.0] | 66.3 [62.2, 70.3] | -3.0 [-7.7, 1.4] | 0.214 |
| F | 497 | 80.7 [77.3, 84.1] | 78.3 [74.7, 81.9] | 80.7 [77.3, 84.1] | 66.8 [62.6, 70.8] | -2.4 [-6.8, 1.8] | 0.3271 |
| Q | 496 | 80.0 [76.4, 83.7] | 78.6 [74.8, 82.1] | 80.0 [76.4, 83.7] | 66.5 [62.1, 70.8] | -1.4 [-6.0, 2.8] | 0.5946 |

Brackets are 95% bootstrap intervals over emails; report.json also has intervals that resample users.
