# The Revenue Machine: el motor de ingresos
<!-- summary: Comprender cómo adquisición, activación, retención y expansión generan ingresos recurrentes sostenibles y dónde puede mejorar el sistema un FDE. -->

## ¿Qué es la Revenue Machine?

La Revenue Machine es un modelo operativo para comprender cómo un negocio B2B SaaS transforma la demanda del mercado en ingresos recurrentes y amplía sus relaciones con los clientes existentes.

No es solamente un embudo de ventas. Marketing, Sales, Product, Engineering, Customer Success y Finance contribuyen al mismo sistema. El motor es sostenible cuando los clientes obtienen valor y el proveedor puede capturar parte de ese valor a un coste aceptable.

**Demanda → Acquisition → Activation → Adoption → Retention → Expansion**

Estas etapas están conectadas, pero no son estrictamente secuenciales. La adopción del producto y las nuevas necesidades del cliente pueden generar referidos, renovaciones y oportunidades de expansión. Una activación fallida o workflows poco fiables pueden perjudicar la retención incluso cuando aumenta la adquisición.

## Los cuatro motores de crecimiento

| Motor | Pregunta | Ejemplo de resultado medible | Responsables habituales |
|---|---|---|---|
| Acquisition | ¿Podemos convertir demanda cualificada en clientes de pago? | New ARR, win rate, CAC payback | Marketing, Sales, FDE |
| Activation | ¿Puede un nuevo cliente alcanzar su primer valor significativo? | Tasa de activación, time-to-value | Product, FDE, Customer Success |
| Retention | ¿El cliente sigue obteniendo valor y renueva? | GRR, churn, workflows exitosos repetidos | Customer Success, Product, Engineering |
| Expansion | ¿El valor demostrado genera demanda de mayor capacidad o funcionalidades? | Expansion ARR, NRR, oportunidades de expansión cualificadas | Account Management, Customer Success, FDE |

La activación y la adopción son indicadores adelantados, no ingresos por sí mismos. Definir la activación como un resultado significativo, no un inicio de sesión o un clic arbitrario. Para la expansión, validar la necesidad del cliente, su disposición a comprar y la economía de la oportunidad en lugar de tratar el uso bruto como señal comercial.

## Cómo genera ingresos recurrentes el motor

El New ARR proviene de contratos de nuevos clientes. Para una cohorte de oportunidades cualificadas dentro de un horizonte de cierre definido, un modelo sencillo de valor esperado es:

$$
\mathbb E[\mathrm{New\ ARR}] \approx N_{\mathrm{opps}}\times p_{\mathrm{win}}\times \overline{\mathrm{ARR}}_{\mathrm{won}}
$$

Donde:

- $N_{\mathrm{opps}}$: número de oportunidades cualificadas elegibles.
- $p_{\mathrm{win}}$: probabilidad estimada de cerrar dentro del mismo horizonte temporal.
- $\overline{\mathrm{ARR}}_{\mathrm{won}}$: valor contractual recurrente anual esperado condicionado a que se cierre la venta.

Utilizar estimaciones calibradas o escenarios explícitos. Para oportunidades diferentes entre sí, sumar el ARR esperado de cada una en lugar de aplicar una única probabilidad media.

La base de ingresos recurrentes inicial cambia luego por adquisición, expansión, contracción y churn:

$$
\begin{aligned}
\mathrm{ARR}_{\mathrm{final}} &= \mathrm{ARR}_{\mathrm{inicial}}+\mathrm{New\ ARR}\\
&+\mathrm{Expansion\ ARR}-\mathrm{Contraction\ ARR}-\mathrm{Churned\ ARR}
\end{aligned}
$$

Esto es un puente de ARR, no flujo de caja ni ingresos reconocidos contablemente. Todas las variaciones deben medirse en el mismo periodo, con moneda y definiciones contractuales consistentes. Consultar [SaaS Economics](../metricas/01-saas-economics.html) para las fórmulas de GRR, NRR y margen.

No basta con que crezca la base de ARR. Los costes de adquisición, el margen bruto, el cost-to-serve y los resultados obtenidos por el cliente determinan si el crecimiento es económicamente saludable.

## Ejemplo: un trimestre hipotético

Los siguientes datos son ilustrativos, no métricas de una empresa.

| Dato | Valor |
|---|---:|
| ARR inicial | \$1.000.000 |
| Oportunidades cualificadas | 40 |
| Win rate ilustrativo | 25% |
| New ARR medio por cierre | \$25.000 |
| Expansion ARR de la cohorte inicial | \$100.000 |
| Contraction ARR de la cohorte inicial | \$20.000 |
| Churned ARR de la cohorte inicial | \$50.000 |

New ARR esperado:

$$
40\times0.25\times25{,}000=\$250{,}000
$$

Si esos supuestos se materializan y ocurren las demás variaciones indicadas, el ARR final sería:

$$
\begin{aligned}
\mathrm{ARR}_{\mathrm{final}} &= 1{,}000{,}000+250{,}000+100{,}000\\
&\quad-20{,}000-50{,}000\\
&=\$1{,}280{,}000
\end{aligned}
$$

El Net New ARR sería de \$280.000. Para la cohorte inicial de clientes, el GRR sería del 93% y el NRR del 103%. Los nuevos clientes se excluyen de ambas métricas de retención.

El ejemplo muestra por qué una adquisición fuerte puede ocultar problemas de retención. El negocio debe comprender el origen de cada variación antes de decidir dónde invertir esfuerzo de ingeniería.

## Encontrar el cuello de botella, no solo la métrica más grande

Un FDE puede contribuir en distintos puntos del motor. Identificar la restricción antes de elegir una solución técnica.

| Problema observable | Posible intervención de ingeniería | Evidencia necesaria |
|---|---|---|
| Prospectos no consiguen validar el producto | Integración o prueba de valor acotada | Conversión de evaluación a cierre en cohortes comparables, esfuerzo de implementación |
| Los clientes tardan demasiado en activarse | Simplificar onboarding o eliminar fricción | Time-to-first-value, tasa de activación de cuentas elegibles |
| Clientes activados dejan de utilizar workflows | Mejorar fiabilidad, calidad o encaje con el workflow recurrente | Uso exitoso repetido, tasas de fallo, resultados verificados |
| Clientes alcanzan capacidad y tienen necesidades no cubiertas | Validar una funcionalidad o integración reutilizable | Saturación de capacidad contratada, valor realizado, disposición del comprador |

Una conversión baja no demuestra por sí sola cuál es la causa. Entrevistar a los usuarios, revisar las poblaciones elegibles y las definiciones de cohortes, y comparar alternativas realistas. No atribuir a una feature un incremento causal de ingresos solo porque fue utilizada por cuentas ganadas.

## Ejemplo de intervención FDE: AI Interviews

**Problema:** las cuentas nuevas tienen dificultades para completar su primera entrevista útil con IA.

**Hipótesis:** eliminar fricción de configuración y del workflow aumentará la finalización de entrevistas válidas durante el onboarding, ayudando al cliente a obtener su primer valor antes.

**Métrica primaria:** porcentaje de cuentas nuevas elegibles que completan su primera entrevista válida dentro de los 30 días.

$$
\mathrm{Activation\ rate}=\frac{N_{\mathrm{cuentas\ activadas}}}{N_{\mathrm{cuentas\ elegibles}}}
$$

**Indicadores adelantados:** finalización del setup, tiempo hasta la primera entrevista válida y uso repetido. **Guardrails:** calidad del resultado, fallos y reintentos, coste de IA por entrevista exitosa y esfuerzo de soporte.

Comenzar estableciendo el baseline de cohortes de onboarding comparables. Usar eventos a nivel de cuenta, como configuración completada y entrevista válida completada, con timestamp, account ID, workflow ID, resultado y coste atribuible. Evitar almacenar contenido innecesario de entrevistas en la telemetría.

Probar primero la intervención útil más pequeña. Si mejora la activación y se verifican resultados para el cliente, Customer Success puede revisar la evidencia de adopción y renovación. Cualquier afirmación sobre ARR expandido o retenido exige evidencia comercial adicional; una mejora de activación no es automáticamente una mejora de ARR.

## El ciclo de feedback

1. **Observar:** medir cómo avanzan las cuentas por el motor y dónde dejan de progresar.
2. **Diagnosticar:** establecer el problema del cliente e identificar la restricción.
3. **Intervenir:** implementar el cambio de producto o ingeniería mínimo que pueda validarse.
4. **Validar:** comparar resultados contra una baseline, con guardrails de calidad y coste.
5. **Decidir:** escalar, productizar, iterar o detenerse; compartir el valor demostrado con los equipos comerciales.

La pregunta central para un ingeniero orientado al impacto es: **¿qué restricción de la Revenue Machine puedo mejorar, para qué clientes y qué evidencia demostraría que mi intervención importó?**

Continuar con [Feature Adoption y Product Analytics](../playbooks/01-product-analytics.html), [Account Health y Expansion Readiness](../playbooks/02-expansion-readiness.html) y [Expected Value y Resource Allocation](../playbooks/03-prioritization.html).
