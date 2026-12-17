# Account health and expansion readiness
<!-- summary: Build interpretable expansion signals without confusing health, usage, and closing probability. -->

## Two scores, two decisions

**Health score:** risk of nonrenewal or need for Customer Success intervention.

**Expansion readiness:** evidence of realized value, additional need, and buying capacity. A healthy account does not necessarily have an expansion opportunity. Low adoption can signal friction, not an upsell opportunity.

## Initial heuristic

Provisional, uncalibrated example:

| Normalized signal (0–100) | Weight |
|---|---:|
| Realized ROI | 25% |
| Adoption | 20% |
| Usage growth | 20% |
| Contracted capacity saturation | 15% |
| Satisfaction | 10% |
| Validated additional needs | 10% |

$$
S = \sum_{i=1}^{6}w_i s_i
$$

Each signal $s_i$ is normalized to 0–100, and the weights $w_i$ sum to 1. Document denominators and windows. Report coverage and confidence. Do not turn missing data into zeros. Buying readiness, margins, and risk can act as gates.

**Important:** a score of 80/100 in this heuristic does not mean an 80% closing probability.

## From signal to action

A customer consistently uses much of its contracted capacity, achieves a verified outcome, and has a new need. Customer Success or Account Management reviews the evidence, validates the problem with the customer, and, if appropriate, opens an opportunity.

Calibrate the heuristic on successful and unsuccessful expansions, using temporal holdouts, precision, recall, and calibration. Maintain human review.
