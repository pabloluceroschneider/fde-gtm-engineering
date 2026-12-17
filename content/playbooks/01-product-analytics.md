# Feature adoption y product analytics
<!-- summary: Diseñar telemetría y dashboards por cuenta usando denominadores adecuados. -->

## Antes del dashboard

Definir qué decisiones debe habilitar: detectar onboarding incompleto, revisar health, identificar oportunidades de producto o investigar expansión. Un ranking de usos por feature es informativo, pero el volumen bruto no basta para comparar features con distintas frecuencias naturales.

## Event contract mínimo

| Campo | Semántica |
|---|---|
| event_name | Acción documentada y estable |
| occurred_at | Momento del evento |
| account_id | Tenant al que corresponde |
| feature_id | Capacidad o workflow |
| actor_id | Solo cuando sea necesario |
| outcome | completed, failed, cancelled |
| quantity / duration / cost | Medidas relevantes, con unidades |
| correlation_id | Deduplicación y trazabilidad |

Definir fuente de verdad, idempotencia, reglas de agregación, permisos y retención. No almacenar contenido sensible de entrevistas en eventos analíticos si no es necesario.

## Métricas que importan

- Activation: cuentas elegibles que completan el primer workflow útil.
- Repeated adoption: cuentas activadas que vuelven a completarlo en una ventana relevante.
- Depth: workflows exitosos por usuario activo, cuenta o capacidad contratada.
- Usage growth: periodo actual frente a periodo previo comparable.
- Outcome: resultados verificados, como assets aprobados y utilizados.
- Cost-to-serve: costes directos atribuibles por cuenta o workflow.

## Dashboard mínimo

Grano: una fila por cuenta, feature y ventana temporal. Mostrar población elegible, cuentas activas, workflows completados, tendencia, outcome, coste y cobertura de datos.

Si no existe baseline, instrumentar primero. No transformar conteos incompletos en decisiones comerciales automáticas.
