# AI Interviews: de feature a business outcome
<!-- summary: Un caso práctico de instrumentación, ROI y adopción para entrevistas asistidas por IA. -->

Caso hipotético inspirado en workflows B2B SaaS, sin datos de una empresa concreta.

## Hipótesis

Si se automatizan partes de las entrevistas sin perder calidad, el equipo del cliente podría realizar más entrevistas útiles con menos esfuerzo humano por entrevista.

## Medición

| Métrica | Definición |
|---|---|
| Primaria | Minutos humanos por entrevista completada y válida |
| Leading | Tasa de finalización, uso repetido, assets aprobados |
| Guardrails | Calidad evaluada, latencia, fallos y reintentos |
| Coste | Coste directo por entrevista exitosa, incluyendo fallos |
| Downstream | Assets usados, outcomes verificados, vínculos a oportunidades |

Establecer una baseline con entrevistas comparables. Definir los criterios de calidad, ventana, cohortes y responsables.

## Plan de ingeniería

1. Registrar resultados, duración, coste atribuido y correlación.
2. Medir tiempo humano asistido versus manual mediante muestra de workflows.
3. Generar un reporte por cuenta de capacidad liberada y calidad.
4. Validar junto al cliente si esa capacidad realmente genera valor.
5. Evaluar adopción y oportunidades sin atribuir causalidad a simples asociaciones.

## Criterio de decisión

Continuar si la mejora en tiempo humano es consistente, mantiene calidad y coste aceptable y el cliente tiene evidencia de valor. Si no, iterar en el cuello de botella antes de escalar.
