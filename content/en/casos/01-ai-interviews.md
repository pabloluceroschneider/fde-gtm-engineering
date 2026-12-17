# AI Interviews: from feature to business outcome
<!-- summary: A practical case on instrumentation, ROI, and adoption for AI-assisted interviews. -->

A hypothetical case inspired by B2B SaaS workflows, without data from a real company.

## Hypothesis

If portions of interviews are automated without losing quality, the customer's team may conduct more useful interviews with less human effort per interview.

## Measurement

| Metric | Definition |
|---|---|
| Primary | Human minutes per valid completed interview |
| Leading | Completion rate, repeated usage, approved assets |
| Guardrails | Evaluated quality, latency, failures, and retries |
| Cost | Direct cost per successful interview, including failures |
| Downstream | Assets used, verified outcomes, opportunity links |

Establish a baseline using comparable interviews. Define quality criteria, time windows, cohorts, and owners.

## Engineering plan

1. Record outcomes, duration, attributed cost, and correlation.
2. Measure assisted versus manual human time using a sample of workflows.
3. Generate an account-level report of freed capacity and quality.
4. Validate with the customer whether that capacity actually creates value.
5. Assess adoption and opportunities without attributing causality to simple associations.

## Decision criteria

Continue if the improvement in human effort is consistent, quality and costs remain acceptable, and the customer has evidence of value. Otherwise, iterate on the bottleneck before scaling.
