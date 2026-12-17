# Expected value and resource allocation
<!-- summary: Prioritize opportunities by expected value, cost, confidence, and engineering capacity. -->

## Expected value

$$
\mathbb{E}[\Delta\mathrm{ARR}] = P(\text{close within window})\times\Delta\mathrm{ARR}_{\text{if closed}}
$$

The probability must come from calibrated cohorts or explicitly hypothetical scenarios. Do not substitute an expansion score for it.

## Worked case

Three hypothetical opportunities:

| Customer | Prob. | Additional ARR | Expected ARR | Hours | Exp. ARR/h |
|---|---:|---:|---:|---:|---:|
| A | 90% | \$10k | \$9k | 2 | \$4,500 |
| B | 60% | \$50k | \$30k | 10 | \$3,000 |
| C | 30% | \$150k | \$45k | 40 | \$1,125 |

$$
\text{Expected ARR per hour} = \frac{\mathbb{E}[\Delta\mathrm{ARR}]}{\text{Required hours}}
$$

C maximizes individual expected ARR. A maximizes ARR per hour. The decision changes with capacity and constraints: with 12 hours available, A + B is feasible and yields \$39k of expected ARR.

## Beyond ARR per hour

Compare expected contribution margin over the same time horizon, minus incremental sales, implementation, and support costs. Consider dependencies, deadlines, risk, strategic accounts, and indivisible opportunities.

Do not multiply by confidence again if the probability calculation already incorporates it.

## What we still need to know

- Probability and closing horizon.
- Development, maintenance, support, and operating costs.
- Reusability and scope of the change.
- Opportunity cost of spending time on that account.
- Evidence that could change the decision.

If these inputs are unknown, use low/base/high scenarios or ranges and seek the most valuable information first.
