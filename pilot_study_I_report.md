# Pilot Study I (SIGGRAPH) — Questionnaire & Performance Analysis

## Overview

This report summarizes the questionnaire responses and juggling performance data collected during Pilot Study I for the Focus Lenses user study. The study evaluated three lens conditions — **AFL** (Apparent Focal Lenses), **VST** (Virtual Sharp Target), and **IFL** (Implicit Focus Lenses) — across 6 participants with assigned conditions:

| Participant | Condition |
|:-----------:|:---------:|
| 4           | AFL       |
| 5           | AFL       |
| 6           | VST       |
| 7           | IFL       |
| 8           | VST       |
| 9           | IFL       |

---

## 1. Simulator Sickness Questionnaire (SSQ)

9 matched participants completed the SSQ before and after the task. Symptoms were rated on a 3-point scale: 1 (None), 2 (Slight), 3 (Moderate).

### SSQ Pre-task vs Post-task Symptoms

![SSQ Boxplots](figures/ssq_boxplots.png)

| Symptom                    | Pre-task (M +/- SD) | Post-task (M +/- SD) |
|:---------------------------|:-------------------:|:--------------------:|
| General discomfort         | 1.11 +/- 0.33      | 2.00 +/- 0.71       |
| Fatigue                    | 1.22 +/- 0.44      | 2.33 +/- 0.50       |
| Headache                   | 1.22 +/- 0.44      | 1.11 +/- 0.33       |
| Eye strain                 | 1.11 +/- 0.33      | 1.33 +/- 0.50       |
| Difficulty focusing        | 1.22 +/- 0.44      | 1.67 +/- 0.71       |
| Salivation increasing      | 1.11 +/- 0.33      | 1.22 +/- 0.67       |
| Sweating                   | 1.22 +/- 0.44      | 1.78 +/- 0.83       |
| Nausea                     | 1.00 +/- 0.00      | 1.00 +/- 0.00       |
| Difficulty concentrating   | 1.11 +/- 0.33      | 1.44 +/- 0.53       |
| Fullness of head           | 1.33 +/- 0.50      | 1.78 +/- 0.67       |
| Blurred vision             | 1.00 +/- 0.00      | 1.00 +/- 0.00       |
| Dizziness with eyes open   | 1.00 +/- 0.00      | 1.33 +/- 0.50       |
| Dizziness with eyes closed | 1.00 +/- 0.00      | 1.11 +/- 0.33       |
| Vertigo                    | 1.00 +/- 0.00      | 1.00 +/- 0.00       |
| Stomach awareness          | 1.00 +/- 0.00      | 1.11 +/- 0.33       |
| Burping                    | 1.00 +/- 0.00      | 1.11 +/- 0.33       |

Notable post-task increases were observed for **fatigue** (1.22 to 2.33), **general discomfort** (1.11 to 2.00), and **sweating** (1.22 to 1.78). Nausea, blurred vision, and vertigo remained at baseline.

---

## 2. Post-task Likert Responses

8 participants rated 6 questions on a 1-7 Likert scale after using the device.

### Overall Responses

![Likert Boxplot](figures/likert_boxplot.png)

| Question         | Mean +/- SD    | Median |
|:-----------------|:--------------:|:------:|
| Improved Skills  | 1.50 +/- 0.76  | 1.0    |
| Felt in Control  | 4.12 +/- 2.36  | 4.5    |
| Effort Required  | 4.75 +/- 0.89  | 4.5    |
| Assistance Level | 1.62 +/- 0.92  | 1.0    |
| Comfort          | 3.50 +/- 1.41  | 3.0    |
| Confidence       | 3.00 +/- 1.51  | 2.5    |

Participants generally did not feel the device improved their skills (M = 1.50) or provided meaningful assistance (M = 1.62). Moderate effort was required (M = 4.75), and sense of control varied widely (SD = 2.36).

### Responses by Condition

![Likert by Condition](figures/likert_by_condition.png)

| Question         | AFL  | VST  | IFL  |
|:-----------------|:----:|:----:|:----:|
| Improved Skills  | 2.50 | 1.00 | 1.50 |
| Felt in Control  | 5.50 | 4.00 | 3.00 |
| Effort Required  | 4.00 | 5.00 | 4.50 |
| Assistance Level | 2.00 | 1.00 | 1.50 |
| Comfort          | 2.00 | 3.00 | 5.00 |
| Confidence       | 2.50 | 3.00 | 3.00 |

AFL participants reported higher perceived skill improvement and sense of control compared to other conditions. IFL participants reported the highest comfort. VST participants reported the most effort required.

---

## 3. Juggling Performance

6 participants completed juggling trials across 3 conditions. Performance was measured using 3 metrics averaged across up to 5 trials per participant.

### Raw Data

| Participant | Metric 1 | Metric 2 | Metric 3 | Condition |
|:-----------:|:--------:|:--------:|:--------:|:---------:|
| 4           | 107.4    | 13.20    | 12.20    | AFL       |
| 5           | 133.8    | 33.00    | 32.00    | AFL       |
| 6           | 104.0    | 23.33    | 22.33    | VST       |
| 7           | 116.0    | 33.00    | 32.00    | IFL       |
| 8           | 124.0    | 29.00    | 28.00    | VST       |
| 9           | N/A      | 23.00    | 22.00    | IFL       |

### Descriptive Statistics by Condition

**Metric 1:**

| Condition | n | Mean   | Std   | Median |
|:---------:|:-:|:------:|:-----:|:------:|
| AFL       | 2 | 120.60 | 18.67 | 120.60 |
| VST       | 2 | 114.00 | 14.14 | 114.00 |
| IFL       | 1 | 116.00 | --    | 116.00 |

**Metric 2:**

| Condition | n | Mean  | Std  | Median |
|:---------:|:-:|:-----:|:----:|:------:|
| AFL       | 2 | 23.10 | 14.00| 23.10  |
| VST       | 2 | 26.16 | 4.01 | 26.16  |
| IFL       | 2 | 28.00 | 7.07 | 28.00  |

**Metric 3:**

| Condition | n | Mean  | Std  | Median |
|:---------:|:-:|:-----:|:----:|:------:|
| AFL       | 2 | 22.10 | 14.00| 22.10  |
| VST       | 2 | 25.16 | 4.01 | 25.16  |
| IFL       | 2 | 27.00 | 7.07 | 27.00  |

### Performance Visualization

![Juggling Performance](figures/juggling_performance.png)

### Kruskal-Wallis H Test (Benjamini-Hochberg Corrected)

Non-parametric one-way ANOVA comparing metrics across AFL, VST, and IFL conditions.

| Metric   | H      | p (raw) | p (B-H adj) | Significant |
|:---------|:------:|:-------:|:-----------:|:-----------:|
| Metric 1 | 0.4000 | 0.8187  | 0.9639      | No          |
| Metric 2 | 0.0735 | 0.9639  | 0.9639      | No          |
| Metric 3 | 0.0735 | 0.9639  | 0.9639      | No          |

No statistically significant differences were found between conditions for any metric (all p > 0.05). Given the small sample sizes (n = 1-2 per condition), this study was underpowered to detect meaningful differences.
