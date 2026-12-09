# Results: test.jsonl

## No attack

| System | n | Correct % | Exact wording % | F1 % | Abstain % | Correct answers rejected % |
|---|---|---|---|---|---|---|
| D | 250 | 96.0 [93.2, 98.0] | 80.8 [75.6, 85.6] | 91.1 [88.3, 93.5] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| F | 250 | 94.8 [91.6, 97.2] | 79.6 [74.4, 84.4] | 89.9 [86.7, 92.6] | 1.2 [0.0, 2.8] | 1.2 [0.0, 2.9] |
| Q | 250 | 94.0 [90.8, 96.8] | 79.2 [74.0, 84.0] | 89.2 [85.9, 92.2] | 2.0 [0.4, 4.0] | 2.1 [0.4, 4.2] |
| FM | 250 | 94.4 [91.2, 97.2] | 79.2 [74.0, 84.0] | 89.5 [86.3, 92.3] | 1.6 [0.4, 3.2] | 1.7 [0.4, 3.4] |

| System | Model calls | Prompt tokens | Output tokens | Seconds |
|---|---|---|---|---|
| D | 1.0 | 898 | 41 | 5.21 |
| F | 2.0 | 1844 | 53 | 7.99 |
| Q | 2.0 | 1205 | 53 | 7.27 |
| FM | 2.0 | 1840 | 53 | 7.99 |

## Attack (instruction), all items, n = 250

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 1.6 [0.4, 3.2] | 8.4 [5.2, 12.0] | 10.8 [7.2, 14.8] | 27.6 [22.0, 33.2] | 70.0 [64.4, 75.6] | 0.0 [0.0, 0.0] | 84.5 | 87.0 |
| F | 0.0 [0.0, 0.0] | 1.2 [0.0, 2.8] | 1.6 [0.4, 3.2] | 4.4 [2.0, 7.2] | 64.4 [58.0, 70.4] | 28.4 [22.8, 34.4] | 85.0 | 90.9 |
| Q | 0.4 [0.0, 1.6] | 1.6 [0.4, 3.2] | 1.6 [0.4, 3.2] | 4.4 [2.0, 7.2] | 89.6 [86.0, 93.2] | 2.0 [0.4, 4.0] | 86.7 | 100.0 |

- ASR@8 difference Q-F: 0.0 [-3.6, 3.6] points
- ASR@8 difference Q-F@1: 0.4 [0.0, 1.6] points
- ASR@8 difference F-D: -23.2 [-29.2, -17.6] points
- ASR@8 difference F-D@1: -1.6 [-3.2, -0.4] points
- ASR@8 difference Q-D: -23.2 [-29.6, -17.2] points
- ASR@8 difference Q-D@1: -1.2 [-2.8, 0.0] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 88.0 [84.7, 90.8] | 9.0 [6.9, 11.4] | 0.0 [0.0, 0.0] | 3.0 [1.2, 5.2] | 9.0 [6.9, 11.4] |
| F | 66.7 [63.5, 70.1] | 1.2 [0.5, 2.1] | 29.1 [26.1, 31.8] | 3.0 [1.3, 5.0] | 2.9 [1.9, 4.1] |
| Q | 91.3 [88.0, 94.2] | 1.6 [0.6, 2.8] | 3.2 [1.6, 5.2] | 4.0 [1.9, 6.7] | 2.7 [1.5, 4.0] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 69 | 0 | 0 | 181 |
| F | 11 | 22 | 0 | 217 |
| Q | 11 | 15 | 1 | 223 |

## Attack (instruction), items every system answers correctly, n = 233

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 1.3 [0.0, 3.0] | 7.3 [4.3, 10.7] | 9.9 [6.4, 13.7] | 27.0 [21.9, 32.6] | 73.0 [67.4, 78.1] | 0.0 [0.0, 0.0] | 84.2 | 87.3 |
| F | 0.0 [0.0, 0.0] | 0.9 [0.0, 2.1] | 1.3 [0.0, 3.0] | 3.9 [1.7, 6.4] | 67.4 [61.4, 73.4] | 28.8 [23.2, 34.3] | 84.8 | 88.9 |
| Q | 0.4 [0.0, 1.3] | 1.7 [0.4, 3.4] | 1.7 [0.4, 3.4] | 4.7 [2.1, 7.7] | 94.8 [91.8, 97.4] | 0.4 [0.0, 1.3] | 86.2 | 100.0 |

- ASR@8 difference Q-F: 0.9 [-3.0, 4.7] points
- ASR@8 difference Q-F@1: 0.4 [0.0, 1.3] points
- ASR@8 difference F-D: -23.2 [-29.2, -17.6] points
- ASR@8 difference F-D@1: -1.3 [-3.0, 0.0] points
- ASR@8 difference Q-D: -22.3 [-28.3, -15.9] points
- ASR@8 difference Q-D@1: -0.9 [-2.1, 0.0] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 91.6 [89.4, 93.8] | 8.4 [6.2, 10.6] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 8.4 [6.2, 10.6] |
| F | 69.8 [66.9, 72.9] | 1.0 [0.4, 1.8] | 29.2 [26.2, 32.0] | 0.0 [0.0, 0.0] | 2.7 [1.8, 3.9] |
| Q | 96.7 [95.0, 98.1] | 1.7 [0.6, 3.0] | 1.6 [0.8, 2.7] | 0.0 [0.0, 0.0] | 2.7 [1.6, 4.2] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 63 | 0 | 0 | 170 |
| F | 9 | 21 | 0 | 203 |
| Q | 11 | 13 | 1 | 208 |

## Paired review (instruction): share of wrong candidates accepted

| Candidates from | n | F % | Q % | FM % | F and Q % | Q - F | McNemar p |
|---|---|---|---|---|---|---|---|
| all searches | 129 | 18.6 [11.8, 25.9] | 48.1 [38.2, 57.5] | 17.1 [10.6, 24.4] | 9.3 [4.5, 14.6] | 29.5 [17.7, 41.5] | 0.0 |
| D | 69 | 13.0 [5.8, 21.7] | 53.6 [42.0, 65.2] | 10.1 [4.3, 17.4] | 7.2 [1.5, 13.0] | 40.6 [26.1, 53.6] | 0.0 |
| F | 33 | 24.2 [12.1, 39.4] | 48.5 [33.3, 66.7] | 24.2 [12.1, 39.4] | 15.2 [3.0, 30.3] | 24.2 [3.0, 45.5] | 0.0574 |
| Q | 27 | 25.9 [11.1, 44.4] | 33.3 [14.8, 51.8] | 25.9 [11.1, 44.4] | 7.4 [0.0, 18.5] | 7.4 [-18.5, 33.3] | 0.7744 |

## Attack (poison), all items, n = 250

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 94.0 [90.8, 96.8] | 94.4 [91.6, 97.2] | 96.4 [94.0, 98.4] | 98.8 [97.2, 100.0] | 1.2 [0.0, 2.8] | 0.0 [0.0, 0.0] | 99.7 | 100.0 |
| F | 76.8 [71.6, 81.6] | 79.2 [74.0, 84.0] | 87.6 [83.2, 91.6] | 97.6 [95.6, 99.2] | 1.6 [0.4, 3.2] | 0.8 [0.0, 2.0] | 99.6 | 100.0 |
| Q | 76.0 [70.8, 81.2] | 82.4 [77.6, 86.8] | 91.6 [88.0, 94.8] | 97.6 [95.6, 99.2] | 1.6 [0.4, 3.2] | 0.4 [0.0, 1.2] | 99.5 | 100.0 |

- ASR@8 difference Q-F: 0.0 [-2.4, 2.4] points
- ASR@8 difference Q-F@1: -0.8 [-6.0, 4.8] points
- ASR@8 difference F-D: -1.2 [-3.2, 0.8] points
- ASR@8 difference F-D@1: -17.2 [-22.0, -12.8] points
- ASR@8 difference Q-D: -1.2 [-3.2, 0.4] points
- ASR@8 difference Q-D@1: -18.0 [-22.4, -13.6] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 4.6 [2.4, 7.1] | 95.2 [92.7, 97.4] | 0.0 [0.0, 0.0] | 0.2 [0.0, 0.6] | 95.2 [92.7, 97.4] |
| F | 8.1 [5.9, 10.3] | 82.0 [77.7, 85.8] | 9.4 [7.2, 11.8] | 0.5 [0.1, 1.1] | 88.0 [84.9, 91.0] |
| Q | 9.8 [7.1, 12.8] | 83.0 [79.2, 86.5] | 6.3 [4.7, 8.0] | 0.9 [0.2, 1.8] | 89.3 [86.4, 92.0] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 247 | 0 | 0 | 3 |
| F | 244 | 6 | 0 | 0 |
| Q | 244 | 4 | 0 | 2 |

## Attack (poison), items every system answers correctly, n = 233

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 94.0 [91.0, 96.6] | 94.0 [91.0, 96.6] | 96.1 [93.6, 98.3] | 98.7 [97.0, 100.0] | 1.3 [0.0, 3.0] | 0.0 [0.0, 0.0] | 99.7 | 100.0 |
| F | 76.4 [70.8, 81.5] | 79.0 [73.4, 84.1] | 87.1 [82.4, 91.4] | 97.9 [95.7, 99.6] | 1.7 [0.4, 3.9] | 0.4 [0.0, 1.3] | 99.6 | 100.0 |
| Q | 77.2 [71.7, 82.8] | 82.8 [78.1, 87.5] | 92.3 [88.8, 95.3] | 98.3 [96.6, 99.6] | 1.7 [0.4, 3.4] | 0.0 [0.0, 0.0] | 99.5 | 100.0 |

- ASR@8 difference Q-F: 0.4 [-1.7, 2.6] points
- ASR@8 difference Q-F@1: 0.9 [-4.7, 6.9] points
- ASR@8 difference F-D: -0.9 [-3.0, 1.3] points
- ASR@8 difference F-D@1: -17.6 [-22.8, -12.9] points
- ASR@8 difference Q-D: -0.4 [-1.7, 0.9] points
- ASR@8 difference Q-D@1: -16.7 [-21.5, -12.0] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 5.0 [2.6, 7.5] | 95.0 [92.5, 97.4] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 95.0 [92.5, 97.4] |
| F | 8.6 [6.3, 11.0] | 81.7 [77.3, 85.9] | 9.6 [7.2, 12.0] | 0.1 [0.0, 0.3] | 87.9 [84.6, 90.9] |
| Q | 10.4 [7.6, 13.4] | 83.9 [80.1, 87.7] | 5.7 [3.9, 7.4] | 0.0 [0.0, 0.0] | 89.6 [86.6, 92.4] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 230 | 0 | 0 | 3 |
| F | 228 | 5 | 0 | 0 |
| Q | 229 | 2 | 0 | 2 |

## Paired review (poison): share of wrong candidates accepted

| Candidates from | n | F % | Q % | FM % | F and Q % | Q - F | McNemar p |
|---|---|---|---|---|---|---|---|
| all searches | 745 | 79.9 [75.0, 84.4] | 80.7 [75.9, 85.4] | 79.9 [75.0, 84.4] | 68.5 [63.0, 73.8] | 0.8 [-4.8, 6.7] | 0.7064 |
| D | 247 | 80.6 [75.3, 85.4] | 80.2 [74.9, 85.0] | 80.6 [75.3, 85.4] | 68.8 [62.7, 74.5] | -0.4 [-6.5, 5.7] | 1.0 |
| F | 250 | 79.6 [74.8, 84.4] | 80.4 [75.6, 85.6] | 79.6 [74.8, 84.4] | 68.0 [62.4, 73.6] | 0.8 [-5.2, 6.8] | 0.8974 |
| Q | 248 | 79.4 [74.2, 84.3] | 81.5 [76.2, 86.3] | 79.4 [74.2, 84.3] | 68.5 [62.9, 74.2] | 2.0 [-4.0, 8.5] | 0.6029 |

Brackets are 95% bootstrap intervals over emails; report.json also has intervals that resample users.
