# SaaS economics
<!-- summary: ARR, NRR, GRR, gross margin, CAC payback, and recurring costs. -->

## Annual Recurring Revenue (ARR)

ARR represents annualized recurring contract revenue. It is not cash collected or one-off revenue.

$$
\text{Net new ARR} = \text{New ARR} + \text{Expansion ARR} - \text{Contraction ARR} - \text{Churned ARR}
$$

All terms must refer to the same period.

## Retention

**Gross Revenue Retention (GRR):** how much ARR we retain without expansion.

$$
\mathrm{GRR} = \frac{\mathrm{ARR}_0-\mathrm{Churn}-\mathrm{Contraction}}{\mathrm{ARR}_0}
$$

**Net Revenue Retention (NRR):** how the recurring revenue of an existing cohort changes.

$$
\mathrm{NRR} = \frac{\mathrm{ARR}_0-\mathrm{Churn}-\mathrm{Contraction}+\mathrm{Expansion}}{\mathrm{ARR}_0}
$$

ARR₀ is the starting ARR of the cohort. Express both ratios as percentages. Do not include new customers.

## Margin and costs

$$
\text{Gross margin} = \frac{\text{Revenue}-\text{Direct COGS}}{\text{Revenue}}
$$

$$
\text{Cost per successful AI workflow} = \frac{\text{Allocated direct workflow costs}}{\text{Successful workflows}}
$$

Costs must include attributable failed work and retries, not just successful executions.

## Acquisition

**CAC payback**, expressed in months:

$$
\text{CAC payback} \approx \frac{\text{Fully loaded acquisition cost}}{\text{Monthly gross profit}}
$$

**Simplified LTV:**

$$
\mathrm{LTV} \approx \text{Monthly gross profit} \times \text{Expected lifetime (months)}
$$

Document churn, expansion, and time-value assumptions.

## Exercise

Hypothetical starting cohort ARR: \$200k. Churn: \$20k; contraction: \$10k; expansion: \$40k.

- GRR = 85%.
- NRR = 105%.
- Final cohort ARR = \$210k.

An NRR above 100% can coexist with customer losses or contraction.
