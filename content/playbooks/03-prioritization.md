# Expected value y resource allocation
<!-- summary: Priorizar oportunidades según valor esperado, coste, confianza y capacidad de ingeniería. -->

## Valor esperado

$$
\mathbb{E}[\Delta\mathrm{ARR}] = P(\text{cierre en la ventana})\times\Delta\mathrm{ARR}_{\text{si cierra}}
$$

La probabilidad debe provenir de cohortes calibradas o de escenarios explícitamente hipotéticos. No sustituirla por un expansion score.

## Caso trabajado

Tres oportunidades hipotéticas:

| Cliente | Prob. | ARR adicional | Expected ARR | Horas | Exp. ARR/h |
|---|---:|---:|---:|---:|---:|
| A | 90% | \$10k | \$9k | 2 | \$4.500 |
| B | 60% | \$50k | \$30k | 10 | \$3.000 |
| C | 30% | \$150k | \$45k | 40 | \$1.125 |

$$
\text{ARR esperado por hora} = \frac{\mathbb{E}[\Delta\mathrm{ARR}]}{\text{Horas requeridas}}
$$

C maximiza el ARR esperado individual. A maximiza el ARR por hora. La decisión cambia según la capacidad y las restricciones: con 12h disponibles, A + B es factible y suma \$39k de ARR esperado.

## Ir más allá de ARR/h

Comparar contribution margin esperada dentro del mismo horizonte temporal menos costes incrementales de ventas, implementación y soporte. Considerar dependencias, deadlines, riesgo, cuentas estratégicas y oportunidades indivisibles.

No multiplicar nuevamente por confianza si el cálculo de probabilidad ya la incorpora.

## Qué falta saber

- Probabilidad y horizonte de cierre.
- Coste de desarrollo, mantenimiento, soporte y operación.
- Reusabilidad y alcance del cambio.
- Coste de oportunidad de dedicar tiempo a esa cuenta.
- Evidencia que podría modificar la decisión.

Si no conocemos estos datos, usar rangos o escenarios low/base/high y buscar primero la información de mayor valor.
