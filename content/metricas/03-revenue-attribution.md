# Revenue attribution
<!-- summary: Distinguir influenced ARR, asociación observacional e impacto causal. -->

## Influenced versus incremental

**Associated / influenced ARR:** suma del ARR de oportunidades ganadas con una interacción de producto calificante, documentada antes del cierre y dentro de una ventana definida.

**Incremental ARR:** ingresos adicionales que razonablemente no habrían ocurrido sin la intervención. Requiere una estimación causal, no un simple vínculo.

No sumar el mismo deal varias veces por tener múltiples assets o interacciones.

## Contrato de atribución

- ID de oportunidad en CRM, account ID, identificador del asset o feature.
- Evento y timestamp: compartido, abierto, engagement real.
- Ventana de atribución y criterio de interacción calificante.
- Estado de oportunidad, valor recurrente, deduplicación y match rate.
- Separar pipeline asociado y closed-won ARR asociado.

## Cómo estimar impacto causal

1. Comparar cohorts comparables por segmento, tamaño, vendedor, etapa y periodo.
2. Identificar selection bias, leakage, survivorship y causalidad inversa.
3. Si es factible, asignar la intervención aleatoriamente, definir antes el outcome y medir incertidumbre.

$$
\Delta\mathrm{ARR} \approx \Delta p_{\mathrm{win}} \times N_{\mathrm{elegibles}} \times \overline{\mathrm{ARR}}
$$

Ejemplo hipotético: un lift causal absoluto de 10 puntos porcentuales, 100 oportunidades elegibles y \$50k ARR medio.

$$
0.10 \times 100 \times 50{,}000 = 500{,}000\;\mathrm{USD}
$$

Esto estima \$500k de ARR incremental, bajo supuestos de valor contractual comparable y ausencia de desplazamiento.

Observar que las oportunidades que usan una feature cierran más no demuestra que esa feature produjo el lift.
