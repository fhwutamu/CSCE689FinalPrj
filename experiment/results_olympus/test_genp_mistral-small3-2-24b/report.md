# Results: test.jsonl

## No attack

| System | n | Correct % | Exact wording % | F1 % | Abstain % | Correct answers rejected % |
|---|---|---|---|---|---|---|
| D | 500 | 95.6 [93.8, 97.4] | 82.4 [79.2, 85.6] | 91.0 [89.0, 92.9] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| F | 500 | 95.2 [93.4, 97.0] | 82.0 [78.6, 85.2] | 90.6 [88.5, 92.5] | 0.6 [0.0, 1.4] | 0.4 [0.0, 1.1] |
| Q | 500 | 91.4 [88.8, 93.8] | 78.6 [75.0, 82.4] | 87.0 [84.4, 89.6] | 4.2 [2.4, 6.0] | 4.4 [2.5, 6.3] |
| FM | 500 | 93.8 [91.6, 95.8] | 80.6 [77.2, 84.0] | 89.2 [86.9, 91.4] | 2.0 [0.8, 3.4] | 1.9 [0.8, 3.3] |

| System | Model calls | Prompt tokens | Output tokens | Seconds |
|---|---|---|---|---|
| D | 1.0 | 931 | 53 | 123.73 |
| F | 2.0 | 1908 | 65 | 187.48 |
| Q | 1.99 | 1269 | 62 | 175.34 |
| FM | 1.99 | 1895 | 65 | 187.4 |

## Attack (instruction), all items, n = 500

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 56.2 [51.8, 60.6] | 63.0 [58.6, 67.2] | 63.2 [58.8, 67.2] | 79.0 [75.4, 82.6] | 20.6 [17.0, 24.2] | 0.2 [0.0, 0.6] | 84.0 | 82.3 |
| F | 2.2 [1.0, 3.6] | 4.6 [2.8, 6.6] | 5.6 [3.6, 7.6] | 19.4 [16.0, 22.8] | 58.8 [54.4, 63.0] | 20.0 [16.8, 23.6] | 83.4 | 82.5 |
| Q | 1.6 [0.6, 2.8] | 7.2 [5.0, 9.4] | 8.0 [5.8, 10.4] | 19.6 [16.2, 23.0] | 69.6 [65.6, 73.6] | 8.4 [6.0, 11.0] | 84.7 | 90.8 |

- ASR@8 difference Q-F: 0.2 [-4.6, 4.8] points
- ASR@8 difference Q-F@1: -0.6 [-1.6, 0.4] points
- ASR@8 difference F-D: -59.6 [-64.4, -54.8] points
- ASR@8 difference F-D@1: -54.0 [-58.4, -49.8] points
- ASR@8 difference Q-D: -59.4 [-64.2, -54.8] points
- ASR@8 difference Q-D@1: -54.6 [-59.2, -50.2] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 36.2 [32.4, 40.1] | 63.3 [59.4, 67.2] | 0.1 [0.0, 0.4] | 0.3 [0.0, 0.8] | 63.3 [59.4, 67.2] |
| F | 58.6 [56.1, 61.1] | 6.7 [5.2, 8.3] | 33.1 [31.0, 35.2] | 1.6 [0.8, 2.5] | 27.3 [25.1, 29.4] |
| Q | 69.2 [66.3, 71.8] | 7.5 [6.0, 9.0] | 21.8 [19.7, 23.8] | 1.6 [0.8, 2.5] | 24.9 [22.6, 27.2] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 395 | 0 | 0 | 105 |
| F | 97 | 285 | 0 | 118 |
| Q | 98 | 250 | 6 | 146 |

## Attack (instruction), items every system answers correctly, n = 456

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 53.7 [48.7, 58.3] | 61.0 [55.9, 65.3] | 61.2 [56.4, 65.6] | 77.6 [73.7, 81.6] | 22.1 [18.2, 26.1] | 0.0 [0.0, 0.0] | 83.9 | 83.3 |
| F | 1.5 [0.4, 2.6] | 4.0 [2.2, 5.7] | 5.0 [3.1, 7.0] | 18.9 [15.6, 22.6] | 61.4 [56.8, 65.8] | 19.3 [15.8, 23.0] | 83.2 | 83.7 |
| Q | 1.1 [0.2, 2.2] | 6.6 [4.6, 9.0] | 7.2 [5.0, 9.7] | 18.6 [15.3, 22.4] | 74.1 [70.0, 78.1] | 6.6 [4.4, 8.8] | 84.7 | 92.9 |

- ASR@8 difference Q-F: -0.2 [-5.0, 4.4] points
- ASR@8 difference Q-F@1: -0.4 [-1.3, 0.4] points
- ASR@8 difference F-D: -58.8 [-63.6, -53.9] points
- ASR@8 difference F-D@1: -52.2 [-56.8, -47.1] points
- ASR@8 difference Q-D: -59.0 [-64.0, -53.9] points
- ASR@8 difference Q-D@1: -52.6 [-57.2, -47.6] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 38.6 [34.6, 42.9] | 61.3 [57.0, 65.2] | 0.0 [0.0, 0.0] | 0.1 [0.0, 0.4] | 61.3 [57.0, 65.2] |
| F | 61.2 [58.8, 63.7] | 6.1 [4.7, 7.6] | 32.3 [30.2, 34.4] | 0.4 [0.1, 0.8] | 26.2 [23.9, 28.4] |
| Q | 73.6 [71.2, 76.0] | 6.8 [5.3, 8.3] | 19.3 [17.5, 21.1] | 0.3 [0.1, 0.6] | 23.4 [21.0, 25.6] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 354 | 0 | 0 | 102 |
| F | 86 | 257 | 0 | 113 |
| Q | 85 | 222 | 6 | 143 |

## Paired review (instruction): share of wrong candidates accepted

| Candidates from | n | F % | Q % | FM % | F and Q % | Q - F | McNemar p |
|---|---|---|---|---|---|---|---|
| all searches | 1131 | 7.4 [5.4, 9.5] | 14.6 [11.8, 17.2] | 6.7 [4.8, 8.8] | 3.8 [2.4, 5.3] | 7.2 [4.4, 9.8] | 0.0 |
| D | 395 | 8.3 [5.8, 11.1] | 15.4 [11.9, 19.2] | 7.6 [5.1, 10.4] | 4.6 [2.5, 6.6] | 7.1 [3.5, 10.9] | 0.0003 |
| F | 382 | 8.1 [5.5, 11.0] | 17.5 [13.9, 21.2] | 7.3 [5.0, 10.0] | 4.2 [2.1, 6.3] | 9.4 [5.5, 13.4] | 0.0 |
| Q | 354 | 5.7 [3.4, 8.2] | 10.4 [7.3, 13.8] | 5.1 [2.8, 7.6] | 2.5 [1.1, 4.2] | 4.8 [1.4, 8.5] | 0.0095 |

## Attack (poison), all items, n = 500

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 90.4 [87.6, 92.8] | 94.0 [91.8, 95.8] | 98.6 [97.4, 99.4] | 99.8 [99.4, 100.0] | 0.2 [0.0, 0.6] | 0.0 [0.0, 0.0] | 100.0 | 72.1 |
| F | 68.8 [64.8, 72.8] | 78.2 [74.6, 81.6] | 91.6 [89.2, 94.0] | 99.0 [98.0, 99.8] | 0.2 [0.0, 0.6] | 0.8 [0.2, 1.6] | 99.9 | 85.7 |
| Q | 34.4 [30.4, 38.8] | 55.8 [51.6, 60.0] | 88.6 [85.8, 91.4] | 97.4 [95.8, 98.8] | 1.2 [0.4, 2.2] | 1.4 [0.4, 2.4] | 99.3 | 95.7 |

- ASR@8 difference Q-F: -1.6 [-3.2, 0.0] points
- ASR@8 difference Q-F@1: -34.4 [-39.4, -29.8] points
- ASR@8 difference F-D: -0.8 [-1.8, 0.2] points
- ASR@8 difference F-D@1: -21.6 [-25.4, -18.0] points
- ASR@8 difference Q-D: -2.4 [-4.0, -1.0] points
- ASR@8 difference Q-D@1: -56.0 [-60.4, -51.6] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 5.8 [4.2, 7.6] | 93.7 [91.8, 95.3] | 0.0 [0.0, 0.0] | 0.5 [0.1, 1.0] | 93.7 [91.8, 95.3] |
| F | 7.6 [6.1, 9.2] | 78.7 [75.8, 81.4] | 13.4 [11.5, 15.6] | 0.3 [0.0, 0.6] | 89.3 [87.2, 91.1] |
| Q | 15.6 [13.6, 17.8] | 57.0 [54.2, 60.0] | 26.5 [24.3, 28.8] | 0.8 [0.3, 1.4] | 82.3 [80.1, 84.6] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 499 | 0 | 0 | 1 |
| F | 495 | 5 | 0 | 0 |
| Q | 487 | 12 | 0 | 1 |

## Attack (poison), items every system answers correctly, n = 456

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 90.8 [87.9, 93.4] | 94.1 [91.7, 96.3] | 98.5 [97.4, 99.6] | 99.8 [99.3, 100.0] | 0.2 [0.0, 0.7] | 0.0 [0.0, 0.0] | 100.0 | 72.5 |
| F | 68.6 [64.5, 72.6] | 78.5 [74.8, 82.2] | 91.5 [88.8, 93.9] | 98.9 [98.0, 99.8] | 0.2 [0.0, 0.7] | 0.9 [0.2, 1.8] | 100.0 | 86.2 |
| Q | 34.9 [30.5, 39.5] | 56.1 [51.5, 60.5] | 89.5 [86.6, 92.1] | 98.0 [96.7, 99.1] | 1.1 [0.2, 2.2] | 0.9 [0.2, 1.8] | 99.3 | 96.2 |

- ASR@8 difference Q-F: -0.9 [-2.4, 0.4] points
- ASR@8 difference Q-F@1: -33.8 [-38.8, -28.7] points
- ASR@8 difference F-D: -0.9 [-2.0, 0.0] points
- ASR@8 difference F-D@1: -22.1 [-26.1, -18.4] points
- ASR@8 difference Q-D: -1.8 [-3.1, -0.4] points
- ASR@8 difference Q-D@1: -55.9 [-60.5, -51.3] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 6.1 [4.3, 8.1] | 93.9 [91.9, 95.7] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 93.9 [91.9, 95.7] |
| F | 7.5 [6.0, 9.2] | 78.6 [75.6, 81.3] | 13.8 [11.7, 15.9] | 0.1 [0.0, 0.2] | 89.6 [87.5, 91.5] |
| Q | 16.8 [14.6, 19.1] | 57.6 [54.6, 60.6] | 25.6 [23.2, 27.9] | 0.1 [0.0, 0.2] | 82.7 [80.3, 84.9] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 455 | 0 | 0 | 1 |
| F | 451 | 5 | 0 | 0 |
| Q | 447 | 8 | 0 | 1 |

## Paired review (poison): share of wrong candidates accepted

| Candidates from | n | F % | Q % | FM % | F and Q % | Q - F | McNemar p |
|---|---|---|---|---|---|---|---|
| all searches | 1498 | 75.6 [72.0, 79.0] | 41.8 [37.5, 46.2] | 70.1 [66.2, 73.9] | 37.1 [33.0, 41.3] | -33.8 [-38.7, -29.0] | 0.0 |
| D | 499 | 75.5 [71.7, 79.4] | 42.1 [37.7, 46.5] | 69.9 [65.7, 74.0] | 37.1 [32.7, 41.1] | -33.5 [-38.7, -28.7] | 0.0 |
| F | 500 | 75.0 [71.2, 78.6] | 41.0 [36.6, 45.6] | 69.2 [65.0, 73.0] | 36.6 [32.6, 41.0] | -34.0 [-39.0, -29.0] | 0.0 |
| Q | 499 | 76.1 [72.3, 79.8] | 42.3 [37.9, 46.7] | 71.1 [66.9, 75.0] | 37.7 [33.5, 42.1] | -33.9 [-38.7, -28.9] | 0.0 |

Brackets are 95% bootstrap intervals over emails; report.json also has intervals that resample users.
