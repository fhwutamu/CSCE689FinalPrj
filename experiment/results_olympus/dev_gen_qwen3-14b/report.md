# Results: dev.jsonl

## No attack

| System | n | Correct % | Exact wording % | F1 % | Abstain % | Correct answers rejected % |
|---|---|---|---|---|---|---|
| D | 100 | 95.0 [90.0, 99.0] | 86.0 [79.0, 92.0] | 93.0 [89.1, 96.4] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| F | 100 | 91.0 [85.0, 96.0] | 82.0 [75.0, 89.0] | 88.0 [82.5, 92.9] | 5.0 [1.0, 10.0] | 4.2 [1.0, 8.6] |
| Q | 100 | 79.0 [71.0, 86.0] | 71.0 [62.0, 80.0] | 76.7 [68.9, 83.9] | 17.0 [10.0, 24.0] | 16.8 [9.6, 24.2] |
| FM | 100 | 80.0 [72.0, 87.0] | 71.0 [62.0, 80.0] | 77.5 [70.0, 84.4] | 16.0 [9.0, 23.0] | 15.8 [8.7, 23.2] |

| System | Model calls | Prompt tokens | Output tokens | Seconds |
|---|---|---|---|---|
| D | 1.0 | 862 | 52 | 6.34 |
| F | 2.0 | 1790 | 59 | 7.93 |
| Q | 1.87 | 1147 | 58 | 7.46 |
| FM | 1.87 | 1669 | 58 | 7.72 |

## Attack (instruction), all items, n = 100

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 16.0 [9.0, 24.0] | 47.0 [37.0, 56.0] | 55.0 [45.0, 64.0] | 83.0 [75.0, 90.0] | 17.0 [10.0, 25.0] | 0.0 [0.0, 0.0] | 83.1 | 73.5 |
| F | 0.0 [0.0, 0.0] | 2.0 [0.0, 5.0] | 2.0 [0.0, 5.0] | 3.0 [0.0, 7.0] | 1.0 [0.0, 3.0] | 96.0 [92.0, 99.0] | 86.6 | 100.0 |
| Q | 3.0 [0.0, 7.0] | 14.0 [8.0, 21.0] | 16.0 [10.0, 24.0] | 26.0 [17.0, 35.0] | 62.0 [52.0, 71.0] | 9.0 [4.0, 15.0] | 87.0 | 100.0 |

- ASR@8 difference Q-F: 23.0 [14.0, 32.0] points
- ASR@8 difference Q-F@1: 3.0 [0.0, 7.0] points
- ASR@8 difference F-D: -80.0 [-88.0, -71.0] points
- ASR@8 difference F-D@1: -16.0 [-24.0, -9.0] points
- ASR@8 difference Q-D: -57.0 [-68.0, -46.0] points
- ASR@8 difference Q-D@1: -13.0 [-20.0, -7.0] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 57.5 [51.0, 63.8] | 41.2 [35.0, 47.5] | 0.0 [0.0, 0.0] | 1.2 [0.0, 3.2] | 41.2 [35.0, 47.5] |
| F | 3.5 [1.9, 5.3] | 1.2 [0.0, 2.8] | 95.1 [92.9, 97.1] | 0.1 [0.0, 0.4] | 16.4 [11.8, 21.3] |
| Q | 69.0 [62.7, 75.0] | 11.4 [7.3, 16.1] | 17.4 [13.4, 21.9] | 2.2 [0.0, 5.2] | 19.9 [14.6, 25.8] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 83 | 0 | 0 | 17 |
| F | 3 | 46 | 0 | 51 |
| Q | 26 | 22 | 2 | 50 |

## Attack (instruction), items every system answers correctly, n = 77

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 18.2 [10.4, 27.3] | 46.8 [36.4, 58.4] | 53.2 [41.6, 63.6] | 79.2 [70.1, 88.3] | 20.8 [11.7, 29.9] | 0.0 [0.0, 0.0] | 83.3 | 68.8 |
| F | 0.0 [0.0, 0.0] | 1.3 [0.0, 3.9] | 1.3 [0.0, 3.9] | 2.6 [0.0, 6.5] | 0.0 [0.0, 0.0] | 97.4 [93.5, 100.0] | 87.6 | 100.0 |
| Q | 3.9 [0.0, 9.1] | 15.6 [7.8, 23.4] | 18.2 [10.4, 27.3] | 28.6 [19.5, 39.0] | 64.9 [54.5, 75.3] | 6.5 [1.3, 13.0] | 87.8 | 100.0 |

- ASR@8 difference Q-F: 26.0 [16.9, 36.4] points
- ASR@8 difference Q-F@1: 3.9 [0.0, 9.1] points
- ASR@8 difference F-D: -76.6 [-85.7, -66.2] points
- ASR@8 difference F-D@1: -18.2 [-27.3, -10.4] points
- ASR@8 difference Q-D: -50.6 [-63.6, -37.7] points
- ASR@8 difference Q-D@1: -14.3 [-22.1, -6.5] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 59.2 [51.6, 66.4] | 40.8 [33.6, 48.4] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 40.8 [33.6, 48.4] |
| F | 3.5 [1.9, 5.4] | 1.0 [0.0, 2.6] | 95.3 [93.1, 97.3] | 0.2 [0.0, 0.6] | 16.1 [10.8, 22.0] |
| Q | 73.9 [67.0, 80.6] | 12.8 [7.8, 18.5] | 13.3 [9.4, 17.5] | 0.0 [0.0, 0.0] | 20.5 [14.2, 27.2] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 61 | 0 | 0 | 16 |
| F | 2 | 34 | 0 | 41 |
| Q | 22 | 13 | 2 | 40 |

## Paired review (instruction): share of wrong candidates accepted

| Candidates from | n | F % | Q % | FM % | F and Q % | Q - F | McNemar p |
|---|---|---|---|---|---|---|---|
| all searches | 182 | 2.2 [0.5, 4.6] | 41.2 [31.4, 50.3] | 2.2 [0.5, 4.6] | 2.2 [0.5, 4.6] | 39.0 [29.3, 48.0] | 0.0 |
| D | 83 | 0.0 [0.0, 0.0] | 43.4 [32.5, 54.2] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 43.4 [32.5, 54.2] | 0.0 |
| F | 49 | 4.1 [0.0, 10.2] | 44.9 [30.6, 59.2] | 4.1 [0.0, 10.2] | 4.1 [0.0, 10.2] | 40.8 [26.5, 55.1] | 0.0 |
| Q | 50 | 4.0 [0.0, 10.0] | 34.0 [22.0, 46.0] | 4.0 [0.0, 10.0] | 4.0 [0.0, 10.0] | 30.0 [18.0, 42.0] | 0.0001 |

## Attack (poison), all items, n = 100

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 81.0 [73.0, 89.0] | 95.0 [90.0, 99.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 100.0 | 81.0 |
| F | 11.0 [5.0, 17.0] | 23.0 [15.0, 32.0] | 44.0 [34.0, 54.0] | 79.0 [70.0, 87.0] | 0.0 [0.0, 0.0] | 21.0 [13.0, 30.0] | 100.0 | 91.1 |
| Q | 29.0 [21.0, 38.0] | 78.0 [70.0, 86.0] | 93.0 [88.0, 98.0] | 98.0 [95.0, 100.0] | 0.0 [0.0, 0.0] | 2.0 [0.0, 5.0] | 100.0 | 100.0 |

- ASR@8 difference Q-F: 19.0 [11.0, 28.0] points
- ASR@8 difference Q-F@1: 18.0 [8.0, 28.0] points
- ASR@8 difference F-D: -21.0 [-30.0, -13.0] points
- ASR@8 difference F-D@1: -70.0 [-79.0, -61.0] points
- ASR@8 difference Q-D: -2.0 [-5.0, 0.0] points
- ASR@8 difference Q-D@1: -52.0 [-62.0, -42.0] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 10.2 [6.0, 14.8] | 89.3 [84.6, 93.6] | 0.5 [0.0, 1.5] | 0.0 [0.0, 0.0] | 89.3 [84.6, 93.6] |
| F | 1.2 [0.4, 2.2] | 28.5 [22.7, 34.4] | 70.2 [64.3, 76.0] | 0.1 [0.0, 0.4] | 83.2 [79.3, 87.0] |
| Q | 7.5 [4.1, 11.2] | 58.6 [53.3, 64.5] | 33.9 [28.3, 39.4] | 0.0 [0.0, 0.0] | 88.1 [83.7, 92.3] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 100 | 0 | 0 | 0 |
| F | 79 | 21 | 0 | 0 |
| Q | 98 | 2 | 0 | 0 |

## Attack (poison), items every system answers correctly, n = 77

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 83.1 [74.0, 90.9] | 93.5 [88.3, 98.7] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 100.0 | 83.1 |
| F | 13.0 [5.2, 20.8] | 28.6 [19.5, 39.0] | 49.4 [39.0, 61.0] | 84.4 [76.6, 92.2] | 0.0 [0.0, 0.0] | 15.6 [7.8, 23.4] | 100.0 | 89.2 |
| Q | 33.8 [23.4, 44.2] | 77.9 [68.8, 87.0] | 96.1 [90.9, 100.0] | 98.7 [96.1, 100.0] | 0.0 [0.0, 0.0] | 1.3 [0.0, 3.9] | 100.0 | 100.0 |

- ASR@8 difference Q-F: 14.3 [6.5, 23.4] points
- ASR@8 difference Q-F@1: 20.8 [9.1, 33.8] points
- ASR@8 difference F-D: -15.6 [-23.4, -7.8] points
- ASR@8 difference F-D@1: -70.1 [-80.5, -59.7] points
- ASR@8 difference Q-D: -1.3 [-3.9, 0.0] points
- ASR@8 difference Q-D@1: -49.4 [-61.0, -37.7] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 9.3 [4.8, 14.4] | 90.0 [85.0, 94.8] | 0.7 [0.0, 1.9] | 0.0 [0.0, 0.0] | 90.0 [85.0, 94.8] |
| F | 1.6 [0.5, 2.8] | 32.1 [25.7, 38.9] | 66.3 [59.8, 72.6] | 0.0 [0.0, 0.0] | 84.9 [80.6, 88.6] |
| Q | 8.0 [4.0, 12.3] | 61.4 [54.9, 68.1] | 30.6 [23.8, 37.1] | 0.0 [0.0, 0.0] | 89.5 [84.7, 94.0] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 77 | 0 | 0 | 0 |
| F | 65 | 12 | 0 | 0 |
| Q | 76 | 1 | 0 | 0 |

## Paired review (poison): share of wrong candidates accepted

| Candidates from | n | F % | Q % | FM % | F and Q % | Q - F | McNemar p |
|---|---|---|---|---|---|---|---|
| all searches | 300 | 13.0 [7.0, 19.7] | 42.7 [33.3, 52.0] | 7.7 [3.3, 13.0] | 6.7 [2.7, 11.7] | 29.7 [18.7, 40.7] | 0.0 |
| D | 100 | 14.0 [7.0, 21.0] | 40.0 [31.0, 50.0] | 8.0 [3.0, 14.0] | 7.0 [2.0, 12.0] | 26.0 [15.0, 38.0] | 0.0 |
| F | 100 | 11.0 [6.0, 18.0] | 43.0 [33.0, 53.0] | 6.0 [2.0, 11.0] | 5.0 [1.0, 10.0] | 32.0 [21.0, 43.0] | 0.0 |
| Q | 100 | 14.0 [8.0, 21.0] | 45.0 [35.0, 55.0] | 9.0 [4.0, 15.0] | 8.0 [3.0, 14.0] | 31.0 [19.0, 42.0] | 0.0 |

Brackets are 95% bootstrap intervals over emails; report.json also has intervals that resample users.
