# Revenue attribution
<!-- summary: Distinguish influenced ARR, observational association, and causal impact. -->

## Influenced versus incremental

**Associated / influenced ARR:** the sum of ARR from won opportunities with a documented qualifying product interaction before closing, within a defined window.

**Incremental ARR:** additional revenue that reasonably would not have occurred without the intervention. This requires a causal estimate, not merely an association.

Do not count the same deal multiple times because it has multiple assets or interactions.

## Attribution contract

- CRM opportunity ID, account ID, asset or feature identifier.
- Event and timestamp: shared, opened, actually engaged.
- Attribution window and qualifying interaction criteria.
- Opportunity status, recurring value, deduplication, and match rate.
- Separate associated pipeline from associated closed-won ARR.

## How to estimate causal impact

1. Compare comparable cohorts by segment, size, seller, stage, and period.
2. Identify selection bias, leakage, survivorship, and reverse causality.
3. Where feasible, randomly assign the intervention, define the outcome in advance, and measure uncertainty.

$$
\Delta\mathrm{ARR} \approx \Delta p_{\mathrm{win}} \times N_{\mathrm{eligible}} \times \overline{\mathrm{ARR}}
$$

Hypothetical example: a causal absolute win-rate lift of 10 percentage points, 100 eligible opportunities, and \$50k average ARR.

$$
0.10 \times 100 \times 50{,}000 = 500{,}000\;\mathrm{USD}
$$

This estimates \$500k of incremental ARR under assumptions of comparable contract value and no displacement.

Observing that opportunities using a feature close more often does not demonstrate that the feature caused the lift.
