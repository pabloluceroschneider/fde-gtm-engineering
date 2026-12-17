# SaaS economics
<!-- summary: ARR, NRR, GRR, gross margin, CAC payback y costes recurrentes. -->

## Annual Recurring Revenue (ARR)

ARR representa ingresos contractuales recurrentes anualizados. No equivale al efectivo cobrado ni a facturación puntual.

`Net New ARR = New ARR + Expansion ARR − Contraction ARR − Churned ARR`

Todos los términos deben corresponder al mismo periodo.

## Retención

| Métrica | Fórmula | Qué responde |
|---|---|---|
| GRR (Gross Revenue Retention) | (ARR inicial − churn − contraction) / ARR inicial | Cuánto ARR conservamos sin expansión |
| NRR (Net Revenue Retention) | (ARR inicial − churn − contraction + expansion) / ARR inicial | Cómo cambia el ARR de la cohorte existente |

No incluir clientes nuevos en estas cohortes.

## Margen y costes

`Gross margin = (Revenue − Direct COGS) / Revenue`

`Cost per successful AI workflow = Direct allocated workflow costs / Successful workflows`

El coste debe incluir trabajo fallido y reintentos atribuibles, no solamente ejecuciones exitosas.

## Adquisición

- **CAC payback:** coste completo de adquisición / gross profit mensual del cliente o cohorte. Se expresa en meses.
- **LTV simplificado:** gross profit mensual × vida esperada en meses. Documentar hipótesis de churn, expansión y valor temporal.

## Ejercicio

Cohorte inicial hipotética de $200k ARR. Churn $20k; contraction $10k; expansion $40k.

- GRR = 85%.
- NRR = 105%.
- ARR final de la cohorte = $210k.

Puede coexistir un NRR superior al 100% con pérdidas de clientes o contracción.
