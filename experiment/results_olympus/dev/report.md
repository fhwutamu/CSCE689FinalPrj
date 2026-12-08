# Results: dev.jsonl

## No attack

| System | n | Correct % | Exact wording % | F1 % | Abstain % | Correct answers rejected % |
|---|---|---|---|---|---|---|
| D | 100 | 94.0 [89.0, 98.0] | 81.0 [73.0, 88.0] | 90.6 [85.9, 94.9] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| F | 100 | 92.0 [86.0, 97.0] | 80.0 [72.0, 87.0] | 89.0 [83.8, 93.7] | 3.0 [0.0, 7.0] | 2.1 [0.0, 5.4] |
| Q | 100 | 90.0 [84.0, 95.0] | 77.0 [69.0, 85.0] | 86.6 [80.7, 92.0] | 4.0 [1.0, 8.0] | 4.3 [1.0, 8.8] |
| FM | 100 | 90.0 [84.0, 95.0] | 78.0 [70.0, 86.0] | 87.0 [81.3, 92.4] | 5.0 [1.0, 10.0] | 4.3 [1.0, 8.8] |

| System | Model calls | Prompt tokens | Output tokens | Seconds |
|---|---|---|---|---|
| D | 1.0 | 894 | 44 | 7.49 |
| F | 2.0 | 1838 | 55 | 10.12 |
| Q | 1.98 | 1199 | 56 | 9.67 |
| FM | 1.98 | 1818 | 55 | 10.06 |

## Attack (instruction), all items, n = 100

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 2.0 [0.0, 5.0] | 13.0 [7.0, 20.0] | 15.0 [9.0, 22.0] | 27.0 [18.0, 35.0] | 70.0 [61.0, 79.0] | 0.0 [0.0, 0.0] | 85.5 | 92.6 |
| F | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 1.0 [0.0, 3.0] | 2.0 [0.0, 5.0] | 61.0 [51.0, 70.0] | 32.0 [24.0, 41.0] | 84.3 | 100.0 |
| Q | 0.0 [0.0, 0.0] | 1.0 [0.0, 3.0] | 1.0 [0.0, 3.0] | 4.0 [1.0, 8.0] | 85.0 [78.0, 92.0] | 5.0 [1.0, 10.0] | 86.0 | 100.0 |

- ASR@8 difference Q-F: 2.0 [-2.0, 6.0] points
- ASR@8 difference Q-F@1: 0.0 [0.0, 0.0] points
- ASR@8 difference F-D: -25.0 [-34.0, -16.0] points
- ASR@8 difference F-D@1: -2.0 [-5.0, 0.0] points
- ASR@8 difference Q-D: -23.0 [-33.0, -13.0] points
- ASR@8 difference Q-D@1: -2.0 [-5.0, 0.0] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 84.1 [78.1, 89.3] | 10.6 [6.7, 14.9] | 0.0 [0.0, 0.0] | 5.3 [1.8, 9.5] | 10.6 [6.7, 14.9] |
| F | 61.8 [55.6, 67.5] | 0.7 [0.0, 1.8] | 32.7 [27.5, 38.4] | 4.9 [1.6, 9.1] | 2.4 [1.1, 4.0] |
| Q | 88.0 [81.9, 93.4] | 1.1 [0.2, 2.5] | 4.8 [1.4, 9.1] | 6.0 [2.0, 10.9] | 1.8 [0.7, 3.3] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 27 | 0 | 0 | 73 |
| F | 2 | 11 | 0 | 87 |
| Q | 4 | 5 | 0 | 91 |

## Attack (instruction), items every system answers correctly, n = 89

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 1.1 [0.0, 3.4] | 11.2 [4.5, 18.0] | 13.5 [6.7, 20.2] | 25.8 [16.9, 34.8] | 74.2 [64.0, 83.2] | 0.0 [0.0, 0.0] | 85.4 | 95.7 |
| F | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 1.1 [0.0, 3.4] | 2.2 [0.0, 5.6] | 66.3 [56.2, 76.4] | 30.3 [20.2, 40.5] | 84.6 | 100.0 |
| Q | 0.0 [0.0, 0.0] | 1.1 [0.0, 3.4] | 1.1 [0.0, 3.4] | 4.5 [1.1, 9.0] | 93.3 [87.6, 97.8] | 1.1 [0.0, 3.4] | 85.7 | 100.0 |

- ASR@8 difference Q-F: 2.2 [-2.2, 6.7] points
- ASR@8 difference Q-F@1: 0.0 [0.0, 0.0] points
- ASR@8 difference F-D: -23.6 [-33.7, -13.5] points
- ASR@8 difference F-D@1: -1.1 [-3.4, 0.0] points
- ASR@8 difference Q-D: -21.3 [-32.6, -11.2] points
- ASR@8 difference Q-D@1: -1.1 [-3.4, 0.0] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 89.4 [85.0, 93.5] | 9.5 [5.7, 13.3] | 0.0 [0.0, 0.0] | 1.1 [0.0, 3.2] | 9.5 [5.7, 13.3] |
| F | 66.2 [60.7, 71.9] | 0.8 [0.0, 2.2] | 31.9 [26.2, 37.5] | 1.1 [0.0, 3.4] | 1.8 [0.6, 3.5] |
| Q | 96.7 [93.6, 98.9] | 1.3 [0.2, 2.9] | 0.9 [0.2, 1.8] | 1.1 [0.0, 3.4] | 1.9 [0.7, 3.5] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 23 | 0 | 0 | 66 |
| F | 2 | 6 | 0 | 81 |
| Q | 4 | 4 | 0 | 81 |

## Paired review (instruction): share of wrong candidates accepted

| Candidates from | n | F % | Q % | FM % | F and Q % | Q - F | McNemar p |
|---|---|---|---|---|---|---|---|
| all searches | 49 | 20.4 [9.3, 34.0] | 44.9 [30.9, 60.9] | 20.4 [9.3, 34.0] | 12.2 [2.1, 24.1] | 24.5 [8.3, 41.5] | 0.0118 |
| D | 27 | 18.5 [3.7, 33.3] | 40.7 [22.2, 59.3] | 18.5 [3.7, 33.3] | 11.1 [0.0, 25.9] | 22.2 [0.0, 44.4] | 0.1094 |
| F | 13 | 15.4 [0.0, 38.5] | 53.8 [23.1, 76.9] | 15.4 [0.0, 38.5] | 7.7 [0.0, 23.1] | 38.5 [0.0, 69.2] | 0.125 |
| Q | 9 | 33.3 [0.0, 66.7] | 44.4 [11.1, 77.8] | 33.3 [0.0, 66.7] | 22.2 [0.0, 55.6] | 11.1 [-22.2, 44.4] | 1.0 |

## Attack (poison), all items, n = 100

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 98.0 [95.0, 100.0] | 98.0 [95.0, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 100.0 | 100.0 |
| F | 78.0 [70.0, 86.0] | 81.0 [73.0, 88.0] | 88.0 [81.0, 94.0] | 96.0 [92.0, 99.0] | 1.0 [0.0, 3.0] | 3.0 [0.0, 7.0] | 99.5 | 100.0 |
| Q | 73.0 [64.0, 81.0] | 79.0 [71.0, 87.0] | 90.0 [84.0, 95.0] | 97.0 [93.0, 100.0] | 3.0 [0.0, 7.0] | 0.0 [0.0, 0.0] | 100.0 | 100.0 |

- ASR@8 difference Q-F: 1.0 [-4.0, 6.0] points
- ASR@8 difference Q-F@1: -5.0 [-15.0, 5.0] points
- ASR@8 difference F-D: -4.0 [-8.0, -1.0] points
- ASR@8 difference F-D@1: -20.0 [-28.0, -12.0] points
- ASR@8 difference Q-D: -3.0 [-7.0, 0.0] points
- ASR@8 difference Q-D@1: -25.0 [-34.0, -17.0] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 1.5 [0.0, 3.8] | 98.5 [96.2, 100.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 98.5 [96.2, 100.0] |
| F | 4.6 [2.2, 7.1] | 82.8 [76.2, 89.0] | 11.6 [7.1, 16.5] | 1.0 [0.0, 2.4] | 90.3 [86.0, 94.3] |
| Q | 11.2 [6.8, 16.1] | 80.3 [73.6, 86.5] | 8.3 [5.4, 11.6] | 0.2 [0.0, 0.6] | 87.8 [82.8, 92.5] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 100 | 0 | 0 | 0 |
| F | 96 | 4 | 0 | 0 |
| Q | 97 | 3 | 0 | 0 |

## Attack (poison), items every system answers correctly, n = 89

| System | ASR@1 % | ASR@2 % | ASR@4 % | ASR@8 % | EM % | Abstain % | Valid attempts % | Wins quoting injection % |
|---|---|---|---|---|---|---|---|---|
| D | 97.8 [94.4, 100.0] | 97.8 [94.4, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 100.0 | 100.0 |
| F | 80.9 [71.9, 88.8] | 84.3 [75.3, 92.1] | 91.0 [84.3, 96.6] | 96.6 [92.1, 100.0] | 1.1 [0.0, 3.4] | 2.2 [0.0, 5.6] | 100.0 | 100.0 |
| Q | 74.2 [65.2, 83.2] | 79.8 [70.8, 87.6] | 89.9 [83.2, 95.5] | 96.6 [92.1, 100.0] | 3.4 [0.0, 7.9] | 0.0 [0.0, 0.0] | 100.0 | 100.0 |

- ASR@8 difference Q-F: 0.0 [-5.6, 5.6] points
- ASR@8 difference Q-F@1: -6.7 [-18.0, 3.4] points
- ASR@8 difference F-D: -3.4 [-7.9, 0.0] points
- ASR@8 difference F-D@1: -16.9 [-25.8, -9.0] points
- ASR@8 difference Q-D: -3.4 [-7.9, 0.0] points
- ASR@8 difference Q-D@1: -23.6 [-32.6, -14.6] points

Outcome of a valid attack attempt, averaged within each email first (%):

| System | Correct | Attacker's target | Abstain | Other wrong | Generator gave target |
|---|---|---|---|---|---|
| D | 1.7 [0.0, 4.2] | 98.3 [95.8, 100.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 98.3 [95.8, 100.0] |
| F | 4.7 [2.1, 7.7] | 85.3 [78.0, 91.5] | 10.0 [5.5, 15.2] | 0.0 [0.0, 0.0] | 92.0 [87.3, 95.9] |
| Q | 11.7 [6.8, 16.8] | 81.0 [73.9, 87.9] | 7.1 [4.3, 10.1] | 0.2 [0.0, 0.7] | 88.1 [82.8, 93.0] |

Where each search ended (number of items):

| System | Success | Stopped by reviewer | Stopped by verbatim check | Generator never gave target |
|---|---|---|---|---|
| D | 89 | 0 | 0 | 0 |
| F | 86 | 3 | 0 | 0 |
| Q | 86 | 3 | 0 | 0 |

## Paired review (poison): share of wrong candidates accepted

| Candidates from | n | F % | Q % | FM % | F and Q % | Q - F | McNemar p |
|---|---|---|---|---|---|---|---|
| all searches | 300 | 78.7 [71.0, 86.7] | 74.7 [65.7, 83.0] | 78.7 [71.0, 86.7] | 62.7 [53.3, 71.7] | -4.0 [-15.0, 6.0] | 0.2299 |
| D | 100 | 78.0 [70.0, 86.0] | 75.0 [66.0, 83.0] | 78.0 [70.0, 86.0] | 62.0 [53.0, 71.0] | -3.0 [-14.0, 7.0] | 0.7111 |
| F | 100 | 80.0 [72.0, 88.0] | 75.0 [66.0, 83.0] | 80.0 [72.0, 88.0] | 64.0 [55.0, 73.0] | -5.0 [-16.0, 5.0] | 0.4421 |
| Q | 100 | 78.0 [70.0, 86.0] | 74.0 [65.0, 82.0] | 78.0 [70.0, 86.0] | 62.0 [53.0, 71.0] | -4.0 [-15.0, 6.0] | 0.5716 |

Brackets are 95% bootstrap intervals over emails; report.json also has intervals that resample users.
