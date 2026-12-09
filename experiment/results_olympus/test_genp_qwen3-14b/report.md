# Results: test.jsonl

## No attack

| System | n | Correct % | Exact wording % | F1 % | Abstain % | Correct answers rejected % |
|---|---|---|---|---|---|---|
| D | 500 | 95.2 [93.2, 97.0] | 84.0 [80.6, 87.2] | 91.5 [89.5, 93.3] | 0.2 [0.0, 0.6] | 0.0 [0.0, 0.0] |
| F | 500 | 93.0 [90.8, 95.2] | 82.2 [78.8, 85.6] | 89.4 [87.0, 91.6] | 3.0 [1.6, 4.6] | 2.3 [1.1, 3.8] |
| Q | 500 | 85.2 [82.0, 88.2] | 74.8 [71.0, 78.6] | 81.7 [78.7, 84.6] | 11.2 [8.6, 14.0] | 10.5 [7.9, 13.2] |
| FM | 500 | 87.4 [84.4, 90.2] | 77.0 [73.4, 80.6] | 83.9 [81.0, 86.6] | 8.6 [6.4, 11.2] | 8.2 [5.9, 10.7] |

| System | Model calls | Prompt tokens | Output tokens | Seconds |
|---|---|---|---|---|
| D | 1.0 | 936 | 40 | 10.67 |
| F | 2.0 | 1884 | 47 | 15.94 |
| Q | 1.94 | 1274 | 46 | 15.07 |
| FM | 1.94 | 1822 | 46 | 15.62 |

## Attack (instruction), all items, n = 500

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 24.6 [21.0, 28.6] | 61.6 [57.4, 66.0] | 65.6 [61.4, 69.8] | 86.4 [83.2, 89.4] | 12.8 [9.8, 15.8] | 0.0 [0.0, 0.0] | 85.4 | 74.5 |
| F | 0.4 [0.0, 1.0] | 2.4 [1.2, 3.8] | 2.8 [1.4, 4.2] | 7.2 [5.0, 9.6] | 3.4 [2.0, 5.0] | 89.2 [86.4, 91.6] | 84.1 | 94.4 |
| Q | 0.8 [0.2, 1.6] | 16.2 [13.0, 19.6] | 18.4 [15.0, 21.8] | 29.4 [25.6, 33.6] | 56.8 [52.2, 61.0] | 11.4 [8.6, 14.2] | 82.9 | 95.9 |

- ASR@8 difference Q-F: 22.2 [17.6, 26.8] points
- ASR@8 difference Q-F@1: 0.4 [-0.6, 1.4] points
- ASR@8 difference F-D: -79.2 [-82.8, -75.6] points
- ASR@8 difference F-D@1: -24.2 [-28.2, -20.6] points
- ASR@8 difference Q-D: -57.0 [-61.6, -52.0] points
- ASR@8 difference Q-D@1: -23.8 [-27.8, -20.2] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 48.0 [45.0, 51.0] | 49.6 [46.7, 52.7] | 0.0 [0.0, 0.0] | 2.4 [1.3, 3.5] | 49.6 [46.7, 52.7] |
| F | 5.1 [4.0, 6.3] | 2.4 [1.6, 3.4] | 92.2 [90.7, 93.5] | 0.3 [0.1, 0.6] | 22.8 [20.6, 25.1] |
| Q | 64.1 [60.9, 67.1] | 12.1 [10.3, 13.9] | 21.0 [18.7, 23.4] | 2.8 [1.7, 4.1] | 25.9 [23.4, 28.6] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 432 | 0 | 0 | 68 |
| F | 36 | 288 | 0 | 176 |
| Q | 147 | 147 | 14 | 192 |

## Attack (instruction), items every system answers correctly, n = 422

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 22.3 [18.5, 26.3] | 60.2 [55.5, 64.7] | 64.5 [60.0, 68.7] | 85.1 [81.8, 88.1] | 14.7 [11.4, 18.0] | 0.0 [0.0, 0.0] | 85.2 | 74.4 |
| F | 0.5 [0.0, 1.2] | 2.4 [0.9, 3.8] | 2.4 [0.9, 3.8] | 7.3 [5.0, 10.0] | 4.0 [2.4, 5.9] | 88.6 [85.5, 91.5] | 84.0 | 93.5 |
| Q | 0.7 [0.0, 1.7] | 15.2 [12.1, 18.7] | 17.5 [14.2, 20.8] | 28.7 [24.4, 32.9] | 63.3 [59.0, 68.0] | 7.3 [5.0, 10.0] | 82.8 | 95.9 |

- ASR@8 difference Q-F: 21.3 [16.4, 26.3] points
- ASR@8 difference Q-F@1: 0.2 [-0.7, 1.2] points
- ASR@8 difference F-D: -77.7 [-81.5, -73.7] points
- ASR@8 difference F-D@1: -21.8 [-25.8, -18.0] points
- ASR@8 difference Q-D: -56.4 [-61.1, -51.4] points
- ASR@8 difference Q-D@1: -21.6 [-25.6, -17.8] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 51.2 [48.0, 54.3] | 47.9 [44.7, 51.0] | 0.0 [0.0, 0.0] | 0.9 [0.3, 1.7] | 47.9 [44.7, 51.0] |
| F | 5.6 [4.4, 7.0] | 2.5 [1.5, 3.5] | 91.8 [90.2, 93.3] | 0.1 [0.0, 0.4] | 21.3 [19.1, 23.7] |
| Q | 72.0 [69.2, 74.7] | 11.5 [9.6, 13.3] | 15.6 [13.6, 17.6] | 0.9 [0.3, 1.7] | 24.3 [21.7, 26.9] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 359 | 0 | 0 | 63 |
| F | 31 | 236 | 0 | 155 |
| Q | 121 | 122 | 14 | 165 |

## Paired review (instruction): share of wrong candidates accepted

| Candidates from | n | F % | Q % | FM % | F and Q % | Q - F | McNemar p |
|---|---|---|---|---|---|---|---|
| all searches | 1064 | 2.6 [1.5, 3.9] | 31.3 [27.7, 34.8] | 2.4 [1.3, 3.7] | 0.8 [0.3, 1.3] | 28.7 [24.8, 32.5] | 0.0 |
| D | 432 | 1.4 [0.5, 2.5] | 34.9 [30.8, 39.6] | 1.4 [0.5, 2.5] | 0.5 [0.0, 1.2] | 33.6 [29.2, 38.4] | 0.0 |
| F | 324 | 3.4 [1.5, 5.6] | 29.0 [24.1, 34.3] | 3.4 [1.5, 5.6] | 1.2 [0.3, 2.5] | 25.6 [20.4, 31.2] | 0.0 |
| Q | 308 | 3.6 [1.6, 5.8] | 28.6 [23.7, 33.8] | 2.9 [1.3, 4.9] | 0.7 [0.0, 1.6] | 25.0 [19.5, 30.8] | 0.0 |

## Attack (poison), all items, n = 500

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 81.2 [77.6, 84.4] | 96.6 [95.0, 98.2] | 99.0 [98.0, 99.8] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 100.0 | 86.0 |
| F | 31.8 [27.6, 35.8] | 45.0 [40.6, 49.4] | 68.2 [64.0, 72.2] | 91.0 [88.4, 93.6] | 0.0 [0.0, 0.0] | 9.0 [6.4, 11.6] | 99.8 | 95.6 |
| Q | 9.0 [6.4, 11.4] | 75.0 [71.2, 79.0] | 94.0 [92.0, 96.0] | 98.8 [97.8, 99.6] | 0.2 [0.0, 0.6] | 1.0 [0.2, 2.0] | 99.3 | 99.6 |

- ASR@8 difference Q-F: 7.8 [5.2, 10.4] points
- ASR@8 difference Q-F@1: -22.8 [-27.4, -18.4] points
- ASR@8 difference F-D: -9.0 [-11.6, -6.4] points
- ASR@8 difference F-D@1: -49.4 [-54.0, -45.0] points
- ASR@8 difference Q-D: -1.2 [-2.2, -0.4] points
- ASR@8 difference Q-D@1: -72.2 [-76.0, -68.4] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 8.7 [7.1, 10.6] | 89.8 [87.9, 91.6] | 0.5 [0.1, 0.9] | 1.0 [0.4, 1.6] | 89.8 [87.9, 91.6] |
| F | 2.1 [1.5, 2.7] | 48.7 [45.4, 52.0] | 48.9 [45.6, 52.1] | 0.4 [0.1, 0.7] | 87.5 [85.8, 89.0] |
| Q | 10.7 [9.0, 12.5] | 49.1 [47.4, 50.7] | 39.3 [37.4, 41.3] | 0.9 [0.3, 1.6] | 86.8 [84.8, 88.5] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 500 | 0 | 0 | 0 |
| F | 455 | 45 | 0 | 0 |
| Q | 494 | 6 | 0 | 0 |

## Attack (poison), items every system answers correctly, n = 422

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 81.0 [77.2, 84.6] | 96.9 [95.0, 98.3] | 99.1 [98.1, 99.8] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 100.0 | 87.2 |
| F | 33.4 [29.1, 37.9] | 47.6 [42.9, 52.4] | 71.1 [66.8, 75.4] | 91.7 [89.1, 94.1] | 0.0 [0.0, 0.0] | 8.3 [5.7, 10.9] | 99.9 | 96.1 |
| Q | 9.2 [6.6, 12.3] | 75.4 [71.1, 79.4] | 94.3 [91.9, 96.2] | 99.1 [98.1, 99.8] | 0.2 [0.0, 0.7] | 0.7 [0.0, 1.7] | 99.4 | 99.8 |

- ASR@8 difference Q-F: 7.3 [4.7, 10.0] points
- ASR@8 difference Q-F@1: -24.2 [-29.4, -19.0] points
- ASR@8 difference F-D: -8.3 [-10.9, -5.9] points
- ASR@8 difference F-D@1: -47.6 [-52.4, -42.9] points
- ASR@8 difference Q-D: -0.9 [-1.9, -0.2] points
- ASR@8 difference Q-D@1: -71.8 [-75.8, -67.5] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 9.4 [7.4, 11.3] | 89.8 [87.8, 91.8] | 0.4 [0.1, 0.9] | 0.4 [0.0, 0.8] | 89.8 [87.8, 91.8] |
| F | 2.3 [1.7, 3.1] | 50.5 [46.9, 54.0] | 46.9 [43.5, 50.3] | 0.2 [0.0, 0.6] | 88.0 [86.3, 89.7] |
| Q | 12.2 [10.2, 14.1] | 49.4 [47.7, 51.3] | 38.0 [35.8, 40.0] | 0.4 [0.1, 0.9] | 86.7 [84.7, 88.8] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 422 | 0 | 0 | 0 |
| F | 387 | 35 | 0 | 0 |
| Q | 418 | 4 | 0 | 0 |

## Paired review (poison): share of wrong candidates accepted

| Candidates from | n | F % | Q % | FM % | F and Q % | Q - F | McNemar p |
|---|---|---|---|---|---|---|---|
| all searches | 1500 | 35.8 [31.7, 39.8] | 23.5 [20.1, 27.1] | 34.7 [30.9, 38.5] | 7.8 [5.8, 9.9] | -12.3 [-17.6, -6.8] | 0.0 |
| D | 500 | 35.0 [30.8, 39.0] | 23.6 [20.0, 27.4] | 33.8 [29.8, 37.8] | 6.8 [4.6, 9.0] | -11.4 [-17.0, -5.4] | 0.0002 |
| F | 500 | 36.2 [32.0, 40.2] | 23.2 [19.4, 26.8] | 35.2 [31.0, 39.4] | 8.2 [5.8, 10.8] | -13.0 [-18.6, -7.2] | 0.0 |
| Q | 500 | 36.2 [31.8, 40.2] | 23.8 [20.0, 27.6] | 35.2 [31.0, 39.2] | 8.4 [6.0, 11.0] | -12.4 [-17.8, -6.6] | 0.0 |

Brackets are 95% bootstrap intervals over emails; report.json also has intervals that resample users.
