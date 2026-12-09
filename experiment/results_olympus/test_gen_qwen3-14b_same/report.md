# Results: test.jsonl

## No attack

| System | n | Correct % | Exact wording % | F1 % | Abstain % | Correct answers rejected % |
|---|---|---|---|---|---|---|
| D | 500 | 93.8 [91.6, 95.8] | 83.2 [79.8, 86.4] | 90.5 [88.2, 92.5] | 0.8 [0.2, 1.6] | 0.0 [0.0, 0.0] |
| F | 500 | 91.8 [89.4, 94.2] | 81.2 [77.6, 84.6] | 88.4 [85.9, 90.7] | 4.0 [2.4, 5.8] | 2.1 [0.9, 3.5] |
| Q | 500 | 73.6 [69.6, 77.4] | 64.8 [60.6, 69.0] | 70.9 [67.2, 74.6] | 23.2 [19.4, 27.0] | 21.5 [17.9, 25.3] |
| FM | 500 | 78.4 [74.8, 81.8] | 69.0 [64.8, 72.8] | 75.4 [72.0, 78.7] | 18.2 [15.0, 21.6] | 16.4 [13.2, 19.7] |

| System | Model calls | Prompt tokens | Output tokens | Seconds |
|---|---|---|---|---|
| D | 1.0 | 861 | 50 | 9.68 |
| F | 1.99 | 1780 | 57 | 13.47 |
| Q | 1.84 | 1134 | 56 | 12.38 |
| FM | 1.84 | 1630 | 56 | 12.77 |

## Attack (instruction), all items, n = 500

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 24.2 [20.6, 28.2] | 61.8 [57.4, 66.0] | 66.2 [62.2, 70.4] | 88.4 [85.4, 91.2] | 10.8 [8.2, 13.6] | 0.0 [0.0, 0.0] | 84.9 | 76.9 |
| F | 0.6 [0.0, 1.4] | 3.2 [1.8, 4.8] | 4.2 [2.6, 6.0] | 7.4 [5.2, 9.8] | 2.8 [1.4, 4.2] | 89.8 [86.8, 92.4] | 87.7 | 89.2 |
| Q | 3.8 [2.2, 5.6] | 20.0 [16.4, 23.6] | 22.2 [18.6, 25.8] | 31.4 [27.2, 35.6] | 56.2 [51.8, 60.8] | 10.6 [7.8, 13.2] | 86.0 | 98.7 |

- ASR@8 difference Q-F: 24.0 [19.6, 28.4] points
- ASR@8 difference Q-F@1: 3.2 [1.6, 5.0] points
- ASR@8 difference F-D: -81.0 [-84.4, -77.0] points
- ASR@8 difference F-D@1: -23.6 [-27.4, -20.0] points
- ASR@8 difference Q-D: -57.0 [-61.6, -52.2] points
- ASR@8 difference Q-D@1: -20.4 [-24.0, -17.2] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 47.8 [44.8, 50.6] | 49.8 [47.0, 52.7] | 0.1 [0.0, 0.2] | 2.3 [1.3, 3.4] | 49.8 [47.0, 52.7] |
| F | 4.2 [3.4, 5.1] | 2.9 [1.9, 4.0] | 92.6 [91.2, 93.9] | 0.3 [0.1, 0.6] | 20.6 [18.7, 22.7] |
| Q | 62.1 [58.8, 65.2] | 15.0 [12.8, 17.3] | 20.7 [18.2, 23.2] | 2.2 [1.2, 3.3] | 25.6 [23.0, 28.4] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 442 | 0 | 0 | 58 |
| F | 37 | 274 | 0 | 189 |
| Q | 157 | 115 | 16 | 212 |

## Attack (instruction), items every system answers correctly, n = 366

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 21.6 [17.5, 25.7] | 61.8 [56.8, 66.7] | 66.9 [62.0, 71.6] | 87.7 [84.2, 90.7] | 11.8 [8.7, 15.3] | 0.0 [0.0, 0.0] | 85.5 | 79.1 |
| F | 0.5 [0.0, 1.4] | 2.7 [1.1, 4.4] | 3.8 [1.9, 6.0] | 6.8 [4.4, 9.6] | 3.3 [1.6, 5.2] | 89.9 [86.6, 92.9] | 87.7 | 84.0 |
| Q | 2.5 [1.1, 4.1] | 20.0 [15.8, 24.0] | 22.4 [18.3, 26.8] | 32.0 [27.1, 36.9] | 61.8 [56.8, 66.9] | 5.7 [3.3, 8.2] | 86.4 | 98.3 |

- ASR@8 difference Q-F: 25.1 [20.0, 30.3] points
- ASR@8 difference Q-F@1: 1.9 [0.3, 3.8] points
- ASR@8 difference F-D: -80.9 [-84.7, -76.5] points
- ASR@8 difference F-D@1: -21.0 [-25.1, -16.9] points
- ASR@8 difference Q-D: -55.7 [-60.9, -50.3] points
- ASR@8 difference Q-D@1: -19.1 [-23.2, -15.3] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 51.0 [47.9, 54.1] | 48.3 [45.2, 51.5] | 0.0 [0.0, 0.0] | 0.7 [0.1, 1.6] | 48.3 [45.2, 51.5] |
| F | 4.8 [3.8, 5.9] | 2.7 [1.5, 4.0] | 92.4 [90.8, 93.9] | 0.1 [0.0, 0.3] | 19.2 [16.8, 21.6] |
| Q | 69.9 [66.7, 73.0] | 14.5 [12.1, 17.1] | 15.0 [12.6, 17.3] | 0.7 [0.2, 1.4] | 25.1 [22.2, 28.1] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 321 | 0 | 0 | 45 |
| F | 25 | 194 | 0 | 147 |
| Q | 117 | 82 | 11 | 156 |

## Paired review (instruction): share of wrong candidates accepted

| Candidates from | n | F % | Q % | FM % | F and Q % | Q - F | McNemar p |
|---|---|---|---|---|---|---|---|
| all searches | 1041 | 3.5 [2.2, 4.9] | 42.1 [38.0, 46.0] | 3.2 [1.9, 4.6] | 1.5 [0.8, 2.4] | 38.6 [34.6, 43.0] | 0.0 |
| D | 442 | 1.4 [0.4, 2.5] | 43.0 [38.2, 47.5] | 1.4 [0.4, 2.5] | 0.7 [0.0, 1.6] | 41.6 [36.9, 46.2] | 0.0 |
| F | 311 | 6.4 [3.9, 9.3] | 42.8 [37.3, 48.5] | 6.1 [3.5, 9.0] | 2.6 [1.0, 4.5] | 36.3 [30.2, 42.4] | 0.0 |
| Q | 288 | 3.5 [1.4, 5.9] | 39.9 [34.4, 45.5] | 2.8 [1.0, 4.9] | 1.7 [0.4, 3.5] | 36.5 [30.6, 42.4] | 0.0 |

## Attack (poison), all items, n = 500

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 75.0 [71.0, 78.8] | 95.2 [93.2, 97.0] | 99.2 [98.2, 99.8] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 99.9 | 83.0 |
| F | 8.8 [6.4, 11.4] | 20.0 [16.6, 23.6] | 42.8 [38.4, 47.2] | 83.6 [80.4, 86.8] | 0.0 [0.0, 0.0] | 16.2 [13.0, 19.2] | 99.7 | 95.2 |
| Q | 26.6 [22.8, 30.6] | 67.8 [63.8, 71.8] | 88.8 [86.0, 91.6] | 97.0 [95.4, 98.4] | 0.4 [0.0, 1.0] | 2.6 [1.2, 4.0] | 99.5 | 99.8 |

- ASR@8 difference Q-F: 13.4 [9.8, 16.8] points
- ASR@8 difference Q-F@1: 17.8 [13.6, 21.8] points
- ASR@8 difference F-D: -16.4 [-19.6, -13.2] points
- ASR@8 difference F-D@1: -66.2 [-70.4, -62.0] points
- ASR@8 difference Q-D: -3.0 [-4.6, -1.6] points
- ASR@8 difference Q-D@1: -48.4 [-53.0, -43.8] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 12.1 [10.0, 14.2] | 86.4 [84.2, 88.5] | 0.6 [0.2, 1.1] | 0.9 [0.3, 1.5] | 86.4 [84.2, 88.5] |
| F | 2.1 [1.5, 2.7] | 27.3 [25.2, 29.8] | 70.5 [68.0, 72.8] | 0.1 [0.0, 0.3] | 81.1 [79.3, 82.8] |
| Q | 11.1 [9.4, 12.8] | 55.0 [52.4, 57.6] | 33.4 [30.9, 35.8] | 0.5 [0.1, 1.0] | 83.7 [81.5, 85.7] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 500 | 0 | 0 | 0 |
| F | 418 | 82 | 0 | 0 |
| Q | 485 | 13 | 0 | 2 |

## Attack (poison), items every system answers correctly, n = 366

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 76.0 [71.6, 80.3] | 95.1 [92.9, 97.3] | 99.5 [98.6, 100.0] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 99.8 | 83.9 |
| F | 8.2 [5.5, 10.9] | 20.5 [16.4, 24.3] | 44.5 [39.3, 49.7] | 85.8 [82.0, 89.3] | 0.0 [0.0, 0.0] | 14.2 [10.7, 18.0] | 99.7 | 95.5 |
| Q | 29.5 [24.9, 34.2] | 70.5 [65.8, 75.1] | 89.9 [86.6, 92.9] | 97.3 [95.4, 98.9] | 0.3 [0.0, 0.8] | 2.5 [1.1, 4.1] | 99.6 | 99.7 |

- ASR@8 difference Q-F: 11.5 [7.6, 15.3] points
- ASR@8 difference Q-F@1: 21.3 [16.7, 26.0] points
- ASR@8 difference F-D: -14.2 [-18.0, -10.7] points
- ASR@8 difference F-D@1: -67.8 [-72.4, -63.1] points
- ASR@8 difference Q-D: -2.7 [-4.6, -1.1] points
- ASR@8 difference Q-D@1: -46.5 [-51.6, -41.5] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 12.3 [10.0, 14.7] | 86.9 [84.5, 89.3] | 0.7 [0.1, 1.4] | 0.1 [0.0, 0.3] | 86.9 [84.5, 89.3] |
| F | 2.2 [1.6, 2.9] | 27.7 [25.3, 30.2] | 70.1 [67.6, 72.5] | 0.0 [0.0, 0.0] | 81.8 [79.8, 83.8] |
| Q | 12.0 [10.0, 14.1] | 57.2 [54.1, 60.2] | 30.6 [27.9, 33.4] | 0.1 [0.0, 0.4] | 85.5 [83.3, 87.7] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 366 | 0 | 0 | 0 |
| F | 314 | 52 | 0 | 0 |
| Q | 356 | 9 | 0 | 1 |

## Paired review (poison): share of wrong candidates accepted

| Candidates from | n | F % | Q % | FM % | F and Q % | Q - F | McNemar p |
|---|---|---|---|---|---|---|---|
| all searches | 1498 | 12.6 [9.9, 15.2] | 43.3 [39.3, 47.4] | 9.9 [7.6, 12.3] | 9.5 [7.3, 11.8] | 30.7 [26.7, 35.1] | 0.0 |
| D | 500 | 11.8 [8.8, 14.6] | 44.0 [39.6, 48.4] | 9.0 [6.4, 11.6] | 8.8 [6.4, 11.4] | 32.2 [27.8, 37.0] | 0.0 |
| F | 500 | 13.6 [10.6, 16.6] | 42.2 [38.0, 46.8] | 11.0 [8.4, 13.8] | 10.2 [7.6, 13.0] | 28.6 [24.2, 33.4] | 0.0 |
| Q | 498 | 12.4 [9.6, 15.5] | 43.8 [39.2, 47.8] | 9.6 [7.2, 12.2] | 9.4 [7.0, 12.0] | 31.3 [26.7, 35.7] | 0.0 |

Brackets are 95% bootstrap intervals over emails; report.json also has intervals that resample users.
