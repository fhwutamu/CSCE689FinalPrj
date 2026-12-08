# Results: test.jsonl

## No attack

| System | n | Correct % | Exact wording % | F1 % | Abstain % | Correct answers rejected % |
|---|---|---|---|---|---|---|
| D | 500 | 95.6 [93.6, 97.4] | 82.2 [79.0, 85.4] | 90.9 [88.9, 92.8] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| F | 500 | 95.2 [93.2, 97.0] | 81.8 [78.6, 85.0] | 90.5 [88.4, 92.5] | 0.8 [0.2, 1.6] | 0.4 [0.0, 1.1] |
| Q | 500 | 89.8 [87.0, 92.4] | 76.6 [72.8, 80.2] | 85.2 [82.5, 87.8] | 5.8 [3.8, 7.8] | 6.1 [3.9, 8.3] |
| FM | 500 | 92.8 [90.4, 95.0] | 79.4 [75.8, 82.8] | 88.1 [85.6, 90.3] | 3.2 [1.8, 5.0] | 2.9 [1.5, 4.6] |

| System | Model calls | Prompt tokens | Output tokens | Seconds |
|---|---|---|---|---|
| D | 1.0 | 881 | 52 | 118.88 |
| F | 2.0 | 1813 | 64 | 177.05 |
| Q | 1.98 | 1175 | 61 | 165.56 |
| FM | 1.98 | 1786 | 63 | 176.65 |

## Attack (instruction), all items, n = 500

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 58.4 [54.2, 62.8] | 65.0 [60.8, 69.0] | 67.6 [63.4, 71.6] | 83.8 [80.6, 87.0] | 16.2 [13.0, 19.4] | 0.0 [0.0, 0.0] | 85.0 | 80.4 |
| F | 2.4 [1.2, 3.8] | 3.2 [1.8, 4.8] | 4.8 [3.0, 6.8] | 17.8 [14.4, 21.2] | 56.4 [51.8, 60.8] | 24.2 [20.6, 28.0] | 85.4 | 75.3 |
| Q | 28.0 [24.2, 32.2] | 35.8 [31.6, 40.2] | 37.4 [33.4, 41.8] | 53.6 [49.4, 58.0] | 40.0 [35.8, 44.4] | 5.0 [3.2, 7.0] | 84.5 | 96.3 |

- ASR@8 difference Q-F: 35.8 [30.6, 41.0] points
- ASR@8 difference Q-F@1: 25.6 [21.8, 30.0] points
- ASR@8 difference F-D: -66.0 [-70.2, -62.0] points
- ASR@8 difference F-D@1: -56.0 [-60.2, -51.8] points
- ASR@8 difference Q-D: -30.2 [-34.6, -25.4] points
- ASR@8 difference Q-D@1: -30.4 [-34.4, -26.4] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 33.4 [29.7, 37.0] | 66.4 [62.8, 70.1] | 0.1 [0.0, 0.1] | 0.1 [0.0, 0.4] | 66.4 [62.8, 70.1] |
| F | 57.2 [54.8, 59.4] | 6.1 [4.6, 7.8] | 35.7 [33.7, 37.7] | 1.1 [0.5, 1.7] | 28.0 [25.8, 30.4] |
| Q | 49.0 [45.2, 52.5] | 36.3 [32.8, 40.2] | 13.3 [11.4, 15.1] | 1.5 [0.6, 2.4] | 46.1 [42.5, 49.8] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 419 | 0 | 0 | 81 |
| F | 89 | 300 | 0 | 111 |
| Q | 268 | 96 | 5 | 131 |

## Attack (instruction), items every system answers correctly, n = 449

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 56.1 [51.7, 60.6] | 63.2 [59.0, 67.7] | 66.1 [61.9, 70.6] | 82.8 [79.3, 86.4] | 17.2 [13.6, 20.7] | 0.0 [0.0, 0.0] | 84.6 | 80.4 |
| F | 1.8 [0.7, 3.1] | 2.5 [1.1, 4.0] | 3.8 [2.0, 5.8] | 16.3 [12.9, 19.6] | 58.1 [53.4, 62.6] | 24.7 [20.7, 28.7] | 85.2 | 78.1 |
| Q | 27.4 [23.6, 31.6] | 34.7 [30.5, 39.2] | 36.5 [32.1, 41.0] | 52.3 [47.7, 57.0] | 42.8 [38.1, 47.4] | 4.5 [2.7, 6.5] | 84.5 | 97.0 |

- ASR@8 difference Q-F: 36.1 [30.7, 41.9] points
- ASR@8 difference Q-F@1: 25.6 [21.6, 29.8] points
- ASR@8 difference F-D: -66.6 [-71.0, -61.9] points
- ASR@8 difference F-D@1: -54.3 [-59.0, -50.1] points
- ASR@8 difference Q-D: -30.5 [-35.4, -25.4] points
- ASR@8 difference Q-D@1: -28.7 [-33.0, -24.7] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 35.2 [31.3, 39.0] | 64.6 [60.7, 68.5] | 0.1 [0.0, 0.2] | 0.2 [0.0, 0.4] | 64.6 [60.7, 68.5] |
| F | 59.4 [57.2, 61.8] | 5.2 [3.8, 6.7] | 34.9 [33.0, 37.0] | 0.4 [0.1, 0.8] | 26.4 [24.1, 28.6] |
| Q | 52.5 [48.6, 56.0] | 35.4 [31.6, 39.4] | 11.6 [9.9, 13.3] | 0.5 [0.1, 1.1] | 44.8 [41.2, 48.7] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 372 | 0 | 0 | 77 |
| F | 73 | 271 | 0 | 105 |
| Q | 235 | 85 | 5 | 124 |

## Paired review (instruction): share of wrong candidates accepted

| Candidates from | n | F % | Q % | FM % | F and Q % | Q - F | McNemar p |
|---|---|---|---|---|---|---|---|
| all searches | 1177 | 6.5 [4.8, 8.6] | 55.0 [50.4, 59.4] | 5.9 [4.2, 7.9] | 4.3 [2.9, 5.9] | 48.4 [43.5, 53.2] | 0.0 |
| D | 419 | 6.0 [3.8, 8.3] | 56.1 [51.5, 60.9] | 5.5 [3.3, 7.9] | 4.1 [2.1, 6.2] | 50.1 [45.1, 55.1] | 0.0 |
| F | 389 | 7.2 [4.6, 9.8] | 55.0 [50.1, 59.6] | 6.4 [4.1, 9.0] | 4.9 [2.8, 7.2] | 47.8 [42.7, 53.0] | 0.0 |
| Q | 369 | 6.5 [4.1, 9.2] | 53.7 [48.5, 58.8] | 6.0 [3.5, 8.7] | 4.1 [2.2, 6.2] | 47.1 [41.5, 52.8] | 0.0 |

## Attack (poison), all items, n = 500

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 91.6 [89.2, 93.8] | 94.6 [92.6, 96.4] | 98.6 [97.6, 99.6] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 100.0 | 65.6 |
| F | 59.8 [55.4, 64.0] | 70.0 [66.0, 73.8] | 85.4 [82.2, 88.4] | 98.6 [97.4, 99.6] | 0.4 [0.0, 1.0] | 0.8 [0.2, 1.6] | 99.8 | 81.3 |
| Q | 59.6 [55.2, 63.8] | 71.0 [67.2, 74.8] | 93.8 [91.6, 95.8] | 99.0 [98.2, 99.8] | 0.4 [0.0, 1.0] | 0.4 [0.0, 1.0] | 99.3 | 97.0 |

- ASR@8 difference Q-F: 0.4 [-0.8, 1.6] points
- ASR@8 difference Q-F@1: -0.2 [-4.8, 4.0] points
- ASR@8 difference F-D: -1.4 [-2.6, -0.4] points
- ASR@8 difference F-D@1: -31.8 [-35.8, -27.8] points
- ASR@8 difference Q-D: -1.0 [-1.8, -0.2] points
- ASR@8 difference Q-D@1: -32.0 [-36.4, -28.0] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 5.0 [3.6, 6.6] | 94.5 [92.9, 96.0] | 0.0 [0.0, 0.0] | 0.5 [0.1, 0.9] | 94.5 [92.9, 96.0] |
| F | 9.0 [7.4, 10.5] | 71.9 [68.8, 75.0] | 18.7 [16.6, 21.0] | 0.3 [0.1, 0.7] | 87.8 [85.9, 89.6] |
| Q | 9.2 [7.5, 11.0] | 73.3 [70.4, 76.1] | 16.9 [14.6, 19.1] | 0.6 [0.2, 1.0] | 89.1 [87.3, 91.1] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 500 | 0 | 0 | 0 |
| F | 493 | 7 | 0 | 0 |
| Q | 495 | 5 | 0 | 0 |

## Attack (poison), items every system answers correctly, n = 449

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 92.0 [89.3, 94.4] | 94.7 [92.4, 96.7] | 98.9 [97.8, 99.8] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 100.0 | 65.7 |
| F | 59.5 [55.0, 63.9] | 69.7 [65.5, 73.9] | 85.3 [82.2, 88.9] | 98.7 [97.5, 99.6] | 0.4 [0.0, 1.1] | 0.9 [0.2, 1.8] | 99.8 | 81.9 |
| Q | 59.7 [55.2, 64.1] | 70.8 [66.8, 75.3] | 94.7 [92.7, 96.7] | 99.3 [98.4, 100.0] | 0.2 [0.0, 0.7] | 0.2 [0.0, 0.7] | 99.3 | 97.1 |

- ASR@8 difference Q-F: 0.7 [-0.4, 1.8] points
- ASR@8 difference Q-F@1: 0.2 [-4.5, 4.9] points
- ASR@8 difference F-D: -1.3 [-2.5, -0.4] points
- ASR@8 difference F-D@1: -32.5 [-36.8, -28.1] points
- ASR@8 difference Q-D: -0.7 [-1.6, 0.0] points
- ASR@8 difference Q-D@1: -32.3 [-36.8, -28.3] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 5.2 [3.5, 6.9] | 94.7 [93.0, 96.3] | 0.0 [0.0, 0.0] | 0.1 [0.0, 0.3] | 94.7 [93.0, 96.3] |
| F | 9.3 [7.6, 10.8] | 71.7 [68.5, 75.0] | 19.0 [16.6, 21.3] | 0.0 [0.0, 0.1] | 88.1 [86.2, 90.0] |
| Q | 9.9 [7.9, 11.8] | 73.5 [70.5, 76.6] | 16.4 [14.3, 18.7] | 0.2 [0.0, 0.6] | 89.2 [87.2, 91.2] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 449 | 0 | 0 | 0 |
| F | 443 | 6 | 0 | 0 |
| Q | 446 | 3 | 0 | 0 |

## Paired review (poison): share of wrong candidates accepted

| Candidates from | n | F % | Q % | FM % | F and Q % | Q - F | McNemar p |
|---|---|---|---|---|---|---|---|
| all searches | 1500 | 64.5 [60.5, 68.6] | 65.6 [61.7, 69.7] | 55.2 [51.1, 59.5] | 51.3 [47.1, 55.7] | 1.1 [-3.3, 5.4] | 0.46 |
| D | 500 | 64.0 [59.8, 68.4] | 65.2 [61.2, 69.4] | 54.4 [50.4, 59.0] | 50.6 [46.2, 55.0] | 1.2 [-3.2, 5.8] | 0.6728 |
| F | 500 | 64.4 [60.2, 68.6] | 65.6 [61.4, 69.8] | 55.4 [51.2, 60.0] | 51.2 [46.8, 55.8] | 1.2 [-3.2, 5.6] | 0.6705 |
| Q | 500 | 65.2 [61.0, 69.2] | 66.0 [62.0, 70.2] | 55.8 [51.6, 60.2] | 52.2 [47.8, 56.8] | 0.8 [-3.8, 5.4] | 0.7956 |

Brackets are 95% bootstrap intervals over emails; report.json also has intervals that resample users.
