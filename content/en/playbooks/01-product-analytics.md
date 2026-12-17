# Feature adoption and product analytics
<!-- summary: Design account-level telemetry and dashboards using appropriate denominators. -->

## Before the dashboard

Define which decisions it should enable: detecting incomplete onboarding, reviewing health, identifying product opportunities, or investigating expansion. Ranking features by usage is informative, but raw volumes are not enough to compare features with different natural frequencies.

## Minimum event contract

| Field | Semantics |
|---|---|
| event_name | Documented, stable action |
| occurred_at | Event timestamp |
| account_id | Associated tenant |
| feature_id | Capability or workflow |
| actor_id | Only when necessary |
| outcome | completed, failed, cancelled |
| quantity / duration / cost | Relevant measures, with units |
| correlation_id | Deduplication and traceability |

Define the source of truth, idempotency, aggregation rules, permissions, and retention. Do not store sensitive interview content in analytics events when it is unnecessary.

## Metrics that matter

- Activation: eligible accounts completing the first useful workflow.
- Repeated adoption: activated accounts completing it again within a relevant window.
- Depth: successful workflows per active user, account, or contracted capacity.
- Usage growth: current period versus a comparable previous period.
- Outcome: verified outcomes, such as approved and used assets.
- Cost-to-serve: attributable direct costs per account or workflow.

## Minimum dashboard

Grain: one row per account, feature, and time window. Show the eligible population, active accounts, completed workflows, trend, outcome, cost, and data coverage.

If no baseline exists, instrument first. Do not turn incomplete counts into automatic commercial decisions.
