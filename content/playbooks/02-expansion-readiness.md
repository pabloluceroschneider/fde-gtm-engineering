# Account health y expansion readiness
<!-- summary: Construir señales de expansión interpretables sin confundir salud, uso y probabilidad de cierre. -->

## Dos scores, dos decisiones

**Health score:** riesgo de no renovación o necesidad de intervención de Customer Success.

**Expansion readiness:** evidencia de valor realizado, necesidad adicional y capacidad de compra. Una cuenta sana no necesariamente tiene oportunidad de expansión. Baja adopción puede indicar fricción, no una oportunidad de upsell.

## Heurística inicial

Ejemplo provisional, no calibrado:

| Señal normalizada (0–100) | Peso |
|---|---:|
| ROI realizado | 25% |
| Adopción | 20% |
| Crecimiento de uso | 20% |
| Saturación de capacidad contratada | 15% |
| Satisfacción | 10% |
| Necesidad adicional validada | 10% |

$$
S = \sum_{i=1}^{6}w_i s_i
$$

Cada señal $s_i$ se normaliza entre 0 y 100 y los pesos $w_i$ suman 1. Documentar denominadores y ventanas. Reportar cobertura y confianza. No convertir datos faltantes en ceros. Buying readiness, margen y riesgo pueden actuar como condiciones para avanzar.

**Importante:** 80/100 en esta heurística no significa 80% de probabilidad de cierre.

## De señal a acción

Un cliente utiliza de forma sostenida gran parte de su capacidad, obtiene un resultado verificado y tiene una necesidad nueva. Customer Success o Account Management revisa la evidencia, valida el problema con el cliente y, si corresponde, abre una oportunidad.

Calibrar la heurística con expansiones exitosas y fallidas, holdouts temporales, precisión, recall y calibración. Mantener revisión humana.
