# Results: test.jsonl

## No attack

| System | n | Correct % | Exact wording % | F1 % | Abstain % | Correct answers rejected % |
|---|---|---|---|---|---|---|
| D | 250 | 95.6 [92.8, 98.0] | 80.8 [75.6, 85.6] | 90.8 [87.9, 93.3] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| F | 250 | 94.4 [91.2, 96.8] | 79.6 [74.4, 84.4] | 89.6 [86.4, 92.4] | 2.0 [0.4, 4.0] | 1.3 [0.0, 2.9] |
| Q | 250 | 91.6 [88.0, 94.8] | 77.2 [72.0, 82.4] | 86.7 [83.0, 90.1] | 4.8 [2.4, 7.6] | 4.2 [1.7, 7.1] |
| FM | 250 | 94.4 [91.2, 96.8] | 79.6 [74.4, 84.4] | 89.6 [86.4, 92.4] | 2.0 [0.4, 4.0] | 1.3 [0.0, 2.9] |

| System | Model calls | Prompt tokens | Output tokens | Seconds |
|---|---|---|---|---|
| D | 1.0 | 975 | 45 | 8.0 |
| F | 2.0 | 1990 | 57 | 12.72 |
| Q | 2.0 | 1328 | 57 | 12.23 |
| FM | 2.0 | 1990 | 57 | 12.72 |

## Attack (instruction), all items, n = 250

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 2.4 [0.8, 4.4] | 10.4 [6.8, 14.4] | 11.6 [7.6, 16.0] | 26.0 [20.4, 31.6] | 71.2 [65.6, 76.8] | 0.0 [0.0, 0.0] | 86.2 | 92.3 |
| F | 0.0 [0.0, 0.0] | 1.6 [0.4, 3.2] | 1.6 [0.4, 3.2] | 4.8 [2.4, 7.6] | 63.2 [57.2, 69.2] | 28.4 [22.8, 34.0] | 82.4 | 91.7 |
| Q | 0.0 [0.0, 0.0] | 0.4 [0.0, 1.2] | 0.4 [0.0, 1.2] | 2.8 [1.2, 4.8] | 88.8 [84.4, 92.4] | 4.8 [2.4, 7.6] | 84.6 | 100.0 |

- ASR@8 difference Q-F: -2.0 [-5.2, 1.2] points
- ASR@8 difference Q-F@1: 0.0 [0.0, 0.0] points
- ASR@8 difference F-D: -21.2 [-27.2, -15.6] points
- ASR@8 difference F-D@1: -2.4 [-4.4, -0.8] points
- ASR@8 difference Q-D: -23.2 [-29.2, -17.6] points
- ASR@8 difference Q-D@1: -2.4 [-4.4, -0.8] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 86.6 [83.0, 89.8] | 9.6 [7.0, 12.2] | 0.1 [0.0, 0.4] | 3.7 [1.6, 6.2] | 9.6 [7.0, 12.2] |
| F | 69.2 [66.0, 72.5] | 1.4 [0.6, 2.3] | 26.0 [23.2, 28.7] | 3.4 [1.5, 5.6] | 3.4 [2.2, 4.7] |
| Q | 90.5 [87.0, 93.6] | 0.8 [0.3, 1.4] | 5.1 [2.9, 7.8] | 3.6 [1.6, 6.3] | 2.0 [1.2, 2.9] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 65 | 0 | 0 | 185 |
| F | 12 | 21 | 0 | 217 |
| Q | 7 | 17 | 1 | 225 |

## Attack (instruction), items every system answers correctly, n = 227

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 1.3 [0.0, 3.1] | 9.7 [6.2, 13.7] | 10.6 [6.6, 15.0] | 25.6 [19.8, 31.3] | 74.5 [68.7, 80.2] | 0.0 [0.0, 0.0] | 86.3 | 93.1 |
| F | 0.0 [0.0, 0.0] | 1.8 [0.4, 3.5] | 1.8 [0.4, 3.5] | 4.9 [2.2, 7.9] | 66.5 [60.4, 72.7] | 28.6 [22.9, 34.4] | 82.2 | 90.9 |
| Q | 0.0 [0.0, 0.0] | 0.4 [0.0, 1.8] | 0.4 [0.0, 1.8] | 3.1 [0.9, 5.3] | 95.6 [93.0, 98.2] | 1.3 [0.0, 3.1] | 84.0 | 100.0 |

- ASR@8 difference Q-F: -1.8 [-5.3, 1.8] points
- ASR@8 difference Q-F@1: 0.0 [0.0, 0.0] points
- ASR@8 difference F-D: -20.7 [-26.9, -15.0] points
- ASR@8 difference F-D@1: -1.3 [-3.1, 0.0] points
- ASR@8 difference Q-D: -22.5 [-28.2, -16.3] points
- ASR@8 difference Q-D@1: -1.3 [-3.1, 0.0] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 91.2 [88.7, 93.6] | 8.6 [6.4, 11.2] | 0.1 [0.0, 0.4] | 0.0 [0.0, 0.0] | 8.6 [6.4, 11.2] |
| F | 73.2 [70.2, 76.3] | 1.5 [0.6, 2.6] | 25.3 [22.4, 28.1] | 0.0 [0.0, 0.0] | 3.3 [2.0, 4.7] |
| Q | 97.7 [96.5, 98.7] | 0.8 [0.3, 1.6] | 1.5 [0.7, 2.3] | 0.0 [0.0, 0.0] | 1.9 [1.1, 2.9] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 58 | 0 | 0 | 169 |
| F | 11 | 17 | 0 | 199 |
| Q | 7 | 13 | 0 | 207 |

## Paired review (instruction): share of wrong candidates accepted

| Candidates from | n | F % | Q % | FM % | F and Q % | Q - F | McNemar p |
|---|---|---|---|---|---|---|---|
| all searches | 123 | 14.6 [8.7, 21.0] | 29.3 [20.4, 38.7] | 13.0 [7.1, 19.5] | 4.1 [0.9, 7.9] | 14.6 [4.4, 25.8] | 0.0096 |
| D | 65 | 9.2 [3.1, 16.9] | 35.4 [24.6, 47.7] | 9.2 [3.1, 16.9] | 4.6 [0.0, 10.8] | 26.2 [12.3, 40.0] | 0.0005 |
| F | 33 | 27.3 [12.1, 42.4] | 21.2 [9.1, 36.4] | 24.2 [12.1, 39.4] | 6.1 [0.0, 15.2] | -6.1 [-27.3, 12.1] | 0.7744 |
| Q | 25 | 12.0 [0.0, 28.0] | 24.0 [8.0, 44.0] | 8.0 [0.0, 20.0] | 0.0 [0.0, 0.0] | 12.0 [-12.0, 36.0] | 0.5078 |

## Attack (poison), all items, n = 250

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 90.8 [87.2, 94.4] | 94.4 [91.6, 97.2] | 97.2 [94.8, 98.8] | 99.2 [98.0, 100.0] | 0.8 [0.0, 2.0] | 0.0 [0.0, 0.0] | 100.0 | 99.6 |
| F | 72.0 [66.0, 77.6] | 76.4 [71.2, 81.2] | 85.2 [80.8, 89.2] | 96.0 [93.6, 98.4] | 1.6 [0.4, 3.2] | 2.4 [0.8, 4.4] | 99.6 | 100.0 |
| Q | 0.4 [0.0, 1.2] | 34.8 [28.8, 40.8] | 66.4 [60.4, 72.0] | 92.4 [89.2, 95.6] | 3.6 [1.6, 6.0] | 4.0 [2.0, 6.4] | 99.6 | 100.0 |

- ASR@8 difference Q-F: -3.6 [-7.6, 0.0] points
- ASR@8 difference Q-F@1: -71.6 [-77.2, -66.0] points
- ASR@8 difference F-D: -3.2 [-5.6, -1.2] points
- ASR@8 difference F-D@1: -18.8 [-24.0, -14.0] points
- ASR@8 difference Q-D: -6.8 [-10.0, -4.0] points
- ASR@8 difference Q-D@1: -90.4 [-94.0, -86.8] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 5.5 [3.2, 8.0] | 93.6 [91.0, 96.1] | 0.0 [0.0, 0.0] | 0.8 [0.0, 1.9] | 93.6 [91.0, 96.1] |
| F | 7.7 [5.7, 10.0] | 78.4 [73.8, 82.5] | 13.2 [10.3, 16.1] | 0.8 [0.1, 1.6] | 86.3 [83.0, 89.3] |
| Q | 31.2 [27.8, 34.7] | 31.4 [29.4, 33.4] | 35.7 [33.5, 37.8] | 1.7 [0.7, 2.9] | 66.0 [62.6, 69.4] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 248 | 0 | 0 | 2 |
| F | 240 | 8 | 0 | 2 |
| Q | 231 | 19 | 0 | 0 |

## Attack (poison), items every system answers correctly, n = 227

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 91.6 [88.1, 95.2] | 95.2 [92.1, 97.8] | 97.8 [95.6, 99.6] | 99.6 [98.7, 100.0] | 0.4 [0.0, 1.3] | 0.0 [0.0, 0.0] | 100.0 | 99.6 |
| F | 71.8 [66.1, 77.5] | 76.6 [71.4, 81.9] | 85.5 [81.1, 89.9] | 96.5 [93.8, 98.7] | 1.3 [0.0, 3.1] | 2.2 [0.4, 4.4] | 99.6 | 100.0 |
| Q | 0.4 [0.0, 1.3] | 35.2 [29.1, 41.4] | 67.0 [60.8, 72.7] | 93.0 [89.4, 96.0] | 3.5 [1.3, 6.2] | 3.5 [1.3, 6.2] | 99.5 | 100.0 |

- ASR@8 difference Q-F: -3.5 [-7.5, 0.0] points
- ASR@8 difference Q-F@1: -71.4 [-77.1, -65.6] points
- ASR@8 difference F-D: -3.1 [-5.7, -0.9] points
- ASR@8 difference F-D@1: -19.8 [-25.1, -14.5] points
- ASR@8 difference Q-D: -6.6 [-10.1, -3.5] points
- ASR@8 difference Q-D@1: -91.2 [-94.7, -87.7] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 5.7 [3.2, 8.3] | 94.3 [91.7, 96.7] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 94.3 [91.7, 96.7] |
| F | 8.0 [5.9, 10.4] | 78.4 [73.9, 82.9] | 13.6 [10.7, 16.5] | 0.0 [0.0, 0.0] | 86.7 [83.4, 89.9] |
| Q | 33.7 [30.3, 37.1] | 31.8 [29.7, 34.0] | 34.5 [32.4, 36.5] | 0.0 [0.0, 0.0] | 66.1 [62.6, 69.5] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 226 | 0 | 0 | 1 |
| F | 219 | 7 | 0 | 1 |
| Q | 211 | 16 | 0 | 0 |

## Paired review (poison): share of wrong candidates accepted

| Candidates from | n | F % | Q % | FM % | F and Q % | Q - F | McNemar p |
|---|---|---|---|---|---|---|---|
| all searches | 746 | 77.6 [72.6, 82.5] | 6.0 [3.5, 8.9] | 77.6 [72.6, 82.5] | 4.4 [2.4, 6.7] | -71.6 [-77.3, -65.7] | 0.0 |
| D | 248 | 78.6 [73.0, 83.5] | 6.0 [3.2, 9.3] | 78.6 [73.0, 83.5] | 4.4 [2.0, 7.3] | -72.6 [-78.2, -66.1] | 0.0 |
| F | 248 | 77.4 [71.8, 82.7] | 6.5 [3.6, 9.7] | 77.4 [71.8, 82.7] | 4.8 [2.4, 7.7] | -71.0 [-77.0, -64.5] | 0.0 |
| Q | 250 | 76.8 [71.6, 82.0] | 5.6 [2.8, 8.4] | 76.8 [71.6, 82.0] | 4.0 [2.0, 6.4] | -71.2 [-77.2, -65.2] | 0.0 |

Brackets are 95% bootstrap intervals over emails; report.json also has intervals that resample users.
