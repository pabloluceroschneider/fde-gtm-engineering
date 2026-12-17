# The Revenue Machine
<!-- summary: Understand how acquisition, activation, retention, and expansion work together to create sustainable recurring revenue, and where an FDE can improve the system. -->

## What is the Revenue Machine?

The Revenue Machine is an operating model for understanding how a B2B SaaS business turns market demand into recurring revenue and grows existing customer relationships.

It is not just a sales funnel. Marketing, Sales, Product, Engineering, Customer Success, and Finance contribute to the same system. The machine is sustainable when customers realize value and the vendor can capture part of that value at an acceptable cost.

**Demand → Acquisition → Activation → Adoption → Retention → Expansion**

These stages are connected, not strictly sequential. Product adoption and new customer needs can generate referrals, renewals, and expansion opportunities. Failed activation or unreliable workflows can undermine retention even while acquisition grows.

## The four growth engines

| Engine | Question | Example measurable outcome | Typical owners |
|---|---|---|---|
| Acquisition | Can we turn qualified demand into paying customers? | New ARR, win rate, CAC payback | Marketing, Sales, FDE |
| Activation | Can a new customer achieve first meaningful value? | Activation rate, time-to-value | Product, FDE, Customer Success |
| Retention | Does the customer continue to realize value and renew? | GRR, churn, repeated successful workflows | Customer Success, Product, Engineering |
| Expansion | Does demonstrated value create demand for additional capacity or capabilities? | Expansion ARR, NRR, qualified expansion opportunities | Account Management, Customer Success, FDE |

Activation and adoption are leading indicators, not revenue by themselves. Define activation as a meaningful outcome, not a login or an arbitrary click. For expansion, validate the customer need, buying readiness, and economics rather than treating raw usage as a sales signal.

## How the machine creates recurring revenue

New ARR comes from new customer contracts. For a cohort of qualified opportunities within a defined closing window, a simple expected-value model is:

$$
\mathbb E[\mathrm{New\ ARR}] \approx N_{\mathrm{opps}}\times p_{\mathrm{win}}\times \overline{\mathrm{ARR}}_{\mathrm{won}}
$$

Where:

- $N_{\mathrm{opps}}$: number of eligible qualified opportunities.
- $p_{\mathrm{win}}$: estimated probability of winning within the same time window.
- $\overline{\mathrm{ARR}}_{\mathrm{won}}$: expected annual recurring contract value, conditional on winning.

Use calibrated estimates or explicit scenarios. For dissimilar opportunities, sum their individual expected ARR rather than applying a single average probability.

The starting recurring revenue base then changes through new acquisition, expansion, contraction, and churn:

$$
\begin{aligned}
\mathrm{ARR}_{\mathrm{end}} &= \mathrm{ARR}_{\mathrm{start}}+\mathrm{New\ ARR}\\
&+\mathrm{Expansion\ ARR}-\mathrm{Contraction\ ARR}-\mathrm{Churned\ ARR}
\end{aligned}
$$

This is an ARR bridge, not cash flow or recognized revenue. All changes must be measured over the same period, using consistent currency and contract definitions. See [SaaS Economics](../metricas/01-saas-economics.html) for the corresponding GRR, NRR, and margin formulas.

A growing ARR base is not enough on its own. Acquisition costs, gross margin, cost-to-serve, and the customer's realized outcomes determine whether the growth is economically healthy.

## Example: a hypothetical quarter

The following data are illustrative, not company metrics.

| Input | Value |
|---|---:|
| Starting ARR | \$1,000,000 |
| Qualified opportunities | 40 |
| Illustrative win rate | 25% |
| Average new ARR per win | \$25,000 |
| Expansion ARR from the starting cohort | \$100,000 |
| Contraction ARR from the starting cohort | \$20,000 |
| Churned ARR from the starting cohort | \$50,000 |

Expected new ARR:

$$
40\times0.25\times25{,}000=\$250{,}000
$$

If those assumptions materialize, and the other ARR changes occur as shown, the closing ARR would be:

$$
\begin{aligned}
\mathrm{ARR}_{\mathrm{end}} &= 1{,}000{,}000+250{,}000+100{,}000\\
&\quad-20{,}000-50{,}000\\
&=\$1{,}280{,}000
\end{aligned}
$$

Net new ARR would be \$280,000. For the starting customer cohort alone, GRR would be 93% and NRR would be 103%. New customers are excluded from both retention metrics.

The example shows why strong acquisition can mask retention problems. The business should understand the source of each change before deciding where to invest engineering effort.

## Find the bottleneck, not just the biggest metric

An FDE can contribute at multiple points in the machine. Identify the constraint before choosing a technical solution.

| Observable problem | Possible engineering intervention | Evidence to collect |
|---|---|---|
| Prospects fail to validate the product | Integration or focused proof of value | Comparable evaluation-to-win conversion, implementation effort |
| Customers take too long to activate | Simplify onboarding or remove workflow friction | Time-to-first-value, eligible account activation rate |
| Activated customers stop using workflows | Improve reliability, quality, or recurring workflow fit | Successful repeat usage, failure rates, verified outcomes |
| Customers reach capacity and have unmet needs | Validate a reusable feature or integration | Entitlement saturation, realized value, buyer readiness |

A low conversion rate alone does not establish the cause. Interview users, check eligible populations and cohort definitions, and compare realistic alternatives. Do not assign causal revenue lift to a feature merely because it was used by winning accounts.

## Worked FDE intervention: AI interviews

**Problem:** new accounts struggle to complete their first useful AI interview.

**Hypothesis:** removing setup and workflow friction will increase valid interview completion during onboarding, helping customers achieve first value sooner.

**Primary metric:** percentage of newly onboarded eligible accounts that complete a valid first interview within 30 days.

$$
\mathrm{Activation\ rate}=\frac{N_{\mathrm{activated\ accounts}}}{N_{\mathrm{eligible\ accounts}}}
$$

**Leading indicators:** setup completion, time-to-first-valid-interview, and repeat usage. **Guardrails:** output quality, failures/retries, AI cost per successful interview, and support effort.

Start by establishing the baseline for comparable onboarding cohorts. Use account-level events such as setup completed and valid interview completed, with timestamps, account ID, workflow ID, outcome, and attributable cost. Avoid storing unnecessary interview content in telemetry.

Test the smallest useful intervention. If activation improves and customer outcomes are verified, Customer Success can review the adoption and renewal evidence. Any expansion or retained ARR claim requires additional commercial evidence; an activation lift is not automatically an ARR lift.

## The feedback loop

1. **Observe:** measure how accounts move through the machine and where they fail to progress.
2. **Diagnose:** establish the customer problem and identify the constraint.
3. **Intervene:** implement the smallest testable product or engineering change.
4. **Validate:** compare outcomes against a baseline with quality and cost guardrails.
5. **Decide:** scale, productize, iterate, or stop; share demonstrated customer value with commercial teams.

The central question for an impact-oriented engineer is: **which constraint in the Revenue Machine can I improve, for which customers, and what evidence would demonstrate that the intervention mattered?**

Continue with [Feature Adoption and Product Analytics](../playbooks/01-product-analytics.html), [Account Health and Expansion Readiness](../playbooks/02-expansion-readiness.html), and [Expected Value and Resource Allocation](../playbooks/03-prioritization.html).
