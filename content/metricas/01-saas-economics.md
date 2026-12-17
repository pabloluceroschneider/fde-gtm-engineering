# SaaS economics
<!-- summary: ARR, NRR, GRR, gross margin, CAC payback y costes recurrentes. -->

## Annual Recurring Revenue (ARR)

ARR representa ingresos contractuales recurrentes anualizados. No equivale al efectivo cobrado ni a facturación puntual.

$$
\text{Net new ARR} = \text{New ARR} + \text{Expansion ARR} - \text{Contraction ARR} - \text{Churned ARR}
$$

Todos los términos deben corresponder al mismo periodo.

## Retención

**Gross Revenue Retention (GRR):** cuánto ARR conservamos sin expansión.

$$
\mathrm{GRR} = \frac{\mathrm{ARR}_0-\mathrm{Churn}-\mathrm{Contraction}}{\mathrm{ARR}_0}
$$

**Net Revenue Retention (NRR):** cómo cambia el ARR de la cohorte existente.

$$
\mathrm{NRR} = \frac{\mathrm{ARR}_0-\mathrm{Churn}-\mathrm{Contraction}+\mathrm{Expansion}}{\mathrm{ARR}_0}
$$

ARR₀ es el ARR inicial de la cohorte. Expresar ambos ratios como porcentajes. No incluir clientes nuevos.

## Margen y costes

$$
\text{Gross margin} = \frac{\text{Revenue}-\text{Direct COGS}}{\text{Revenue}}
$$

$$
\text{Coste por workflow exitoso} = \frac{\text{Costes directos asignados al workflow}}{\text{Workflows exitosos}}
$$

El coste debe incluir trabajo fallido y reintentos atribuibles, no solamente ejecuciones exitosas.

## Adquisición

**CAC payback**, expresado en meses:

$$
\text{CAC payback} \approx \frac{\text{Coste completo de adquisición}}{\text{Gross profit mensual}}
$$

**LTV simplificado:**

$$
\mathrm{LTV} \approx \text{Gross profit mensual} \times \text{Vida esperada (meses)}
$$

Documentar hipótesis de churn, expansión y valor temporal.

## Ejercicio

Cohorte inicial hipotética de \$200k ARR. Churn \$20k; contraction \$10k; expansion \$40k.

- GRR = 85%.
- NRR = 105%.
- ARR final de la cohorte = \$210k.

Puede coexistir un NRR superior al 100% con pérdidas de clientes o contracción.
