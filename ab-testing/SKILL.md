# Tests A/B y experimentación

## Cuándo usar esta skill

- Usa esta skill cuando Odismar quiera planear, diseñar o analizar un test A/B o un experimento, o construir un programa de experimentación: comparar dos versiones y medir cuál funciona mejor.
- Frases que la activan: "test A/B", "prueba dos versiones", "experimento", "hipótesis", "cuál versión es mejor", "significancia estadística", "cuánto debe durar el test", "programa de experimentos", "ICE", "qué probar".
- No la uses para la analítica general de un sitio (esa es otra skill) ni para generar ideas de conversión sin test (usa `cro`).

## Antes de empezar

- Lee primero `~/workspace/user/product-marketing.md` si existe, además de `~/MEMORY.md` y `~/USER.md`. Usa ese contexto y solo pregunta lo que falte.
- Antes de diseñar un test, entiende:
  - **Contexto**: ¿qué quieres mejorar? ¿Qué cambio estás considerando?
  - **Estado actual**: ¿tasa de conversión base? ¿Volumen de tráfico?
  - **Restricciones**: ¿complejidad técnica? ¿Plazo? ¿Herramientas disponibles?

## Principios centrales

### 1. Empieza con una hipótesis

- No es "a ver qué pasa": es una predicción específica del resultado, basada en razonamiento o datos.

### 2. Prueba una sola cosa

- Una sola variable por test; si no, no sabrás qué funcionó.

### 3. Rigor estadístico

- Determina el tamaño de muestra antes de empezar, no mires los resultados y pares antes de tiempo, comprométete con la metodología.

### 4. Mide lo que importa

- Métrica principal ligada al valor de negocio, métricas secundarias para el contexto, métricas de seguridad para evitar daño.

## Marco de hipótesis

### Estructura

```
Porque [observación o dato],
creemos que [cambio]
causará [resultado esperado]
para [público].
Sabremos que es verdad cuando [métricas].
```

### Ejemplo

- **Débil**: "Cambiar el color del botón podría aumentar los clics".
- **Fuerte**: "Porque los usuarios dicen que les cuesta encontrar el CTA (según comentarios), creemos que hacer el botón más grande y con color de contraste aumentará los clics en el CTA un 15% o más en visitantes nuevos. Mediremos la tasa de clics de vista de página a inicio de registro".

## Tipos de test

| Tipo | Descripción | Tráfico necesario |
|------|-------------|-------------------|
| A/B | Dos versiones, un solo cambio | Moderado |
| A/B/n | Varias variantes | Mayor |
| Multivariante (MVT) | Varios cambios en combinación | Muy alto |
| URL dividida | URLs distintas por variante | Moderado |

## Tamaño de muestra

- Referencia rápida (por variante, 95% de confianza, 80% de potencia):

| Base | Mejora 10% | Mejora 20% | Mejora 50% |
|----------|----------|----------|----------|
| 1% | 150,000 | 39,000 | 6,000 |
| 3% | 47,000 | 12,000 | 2,000 |
| 5% | 27,000 | 7,000 | 1,200 |
| 10% | 12,000 | 3,000 | 550 |

- Tablas completas, duración del test y calculadoras en línea: consulta `references/tamano-muestra.md`.
- **Regla clave para Odismar**: con poco tráfico, un test A/B formal puede tardar meses en ser concluyente. Si el volumen no alcanza, no fuerces significancia estadística: usa cambios claros y grandes, compara antes/después con cautela, o valida con opiniones de usuarios reales. Dilo siempre con honestidad.
- Calculadoras en línea (verifica los datos con `browser.open` si necesitas la cifra exacta): la de Evan Miller (evanmiller.org) y la de Optimizely.

## Selección de métricas

- **Principal**: una sola métrica, la más importante, ligada directamente a la hipótesis; con ella se decide el test.
- **Secundarias**: apoyan la interpretación de la principal; explican por qué o cómo funcionó el cambio.
- **De seguridad (guardrail)**: cosas que no deben empeorar; detén el test si empeoran de forma significativa.
- Ejemplo (página de precios): principal: tasa de selección de plan; secundarias: tiempo en página, distribución de planes; seguridad: tickets de soporte, tasa de reembolso.

## Diseño de variantes

- **Qué variar**: titulares y textos (ángulo, propuesta de valor, especificidad, tono), diseño visual (maquetación, color, imágenes, jerarquía), CTA (texto, tamaño, ubicación, cantidad), contenido (información incluida, orden, cantidad, prueba social).
- **Buenas prácticas**: un solo cambio significativo, lo bastante atrevido para marcar diferencia, fiel a la hipótesis.

## Asignación de tráfico

| Enfoque | Reparto | Cuándo usarlo |
|----------|-------|-------------|
| Estándar | 50/50 | Por defecto en A/B |
| Conservador | 90/10, 80/20 | Limitar el riesgo de una variante mala |
| Escalonado | Empieza pequeño, crece | Mitigar riesgo técnico |

- Considera: consistencia (el usuario ve la misma variante al volver) y exposición equilibrada por hora y día de la semana.

## Implementación

- **Lado cliente**: JavaScript modifica la página tras cargar; rápido de implementar, puede parpadear. Herramientas típicas: PostHog, Optimizely, VWO (de pago: advierte el costo y pide aprobación antes de contratar).
- **Lado servidor**: la variante se decide antes de renderizar; sin parpadeo, requiere trabajo de desarrollo. Herramientas típicas: PostHog, LaunchDarkly, Split.
- **En redes sociales y Gumroad**: no hay asignación automática de variantes. El equivalente es publicar una versión, medir, y luego la otra en condiciones comparables, o usar enlaces distintos y comparar con cautela. No lo llames test A/B riguroso: es una comparación antes/después.

## Antes de lanzar: checklist

- [ ] Hipótesis documentada
- [ ] Métrica principal definida
- [ ] Tamaño de muestra calculado
- [ ] Variantes implementadas correctamente
- [ ] Medición verificada
- [ ] QA completado en todas las variantes

## Durante el test

- **Sí**: vigila problemas técnicos, revisa la calidad de los segmentos, documenta factores externos.
- **No**: mirar resultados y parar antes de tiempo, cambiar las variantes, añadir tráfico de fuentes nuevas.
- **El problema de mirar antes**: mirar los resultados antes de llegar al tamaño de muestra y parar antes genera falsos positivos y decisiones equivocadas. Comprométete con el tamaño de muestra y confía en el proceso.

## Análisis de resultados

- **Significancia estadística**: 95% de confianza = valor p < 0,05. Significa menos de 5% de probabilidad de que el resultado sea azar. No es una garantía, solo un umbral.
- **Checklist de análisis**:
  1. ¿Se alcanzó el tamaño de muestra? Si no, el resultado es preliminar.
  2. ¿Es estadísticamente significativo? Revisa intervalos de confianza.
  3. ¿El tamaño del efecto importa? Compáralo con la mejora mínima detectable y proyecta el impacto.
  4. ¿Las métricas secundarias son coherentes? ¿Apoyan a la principal?
  5. ¿Preocupan las métricas de seguridad? ¿Empeoró algo?
  6. ¿Hay diferencias por segmento? Móvil vs. escritorio, nuevos vs. recurrentes.
- **Interpretación**:

| Resultado | Conclusión |
|--------|------------|
| Ganador significativo | Implementa la variante |
| Perdedor significativo | Quédate con el control, aprende por qué |
| Sin diferencia significativa | Falta tráfico o el cambio es demasiado tímido |
| Señales mixtas | Profundiza, quizá por segmento |

- Plantilla para documentar cada test: consulta `references/plantillas-test.md`.

## Programa de experimentación continua

Un test aislado vale; un programa continuo es un activo que se acumula.

### El ciclo del experimento

```
1. Genera hipótesis (datos, investigación, competencia, comentarios de clientes)
2. Prioriza con ICE
3. Diseña y corre el test
4. Analiza con rigor estadístico
5. Pasa los ganadores a un manual de patrones
6. Genera nuevas hipótesis desde lo aprendido
→ Repite
```

### De dónde salen las hipótesis

| Fuente | Qué buscar |
|--------|-----------|
| Analítica | Puntos de abandono, páginas de baja conversión, segmentos flojos |
| Investigación de clientes | Dolores, confusión, necesidades no cubiertas |
| Competencia | Funciones, mensajes o patrones de UX que ellos usan y tú no |
| Soporte | Preguntas o quejas recurrentes sobre los flujos |
| Mapas de calor y grabaciones | Dónde dudan, hacen clic con frustración o abandonan |
| Experimentos pasados | Los tests "perdedores" suelen revelar nuevos ángulos |

### Priorización ICE

Puntúa cada hipótesis de 1 a 10 en tres dimensiones:

| Dimensión | Pregunta |
|-----------|----------|
| **Impacto** | Si funciona, ¿cuánto moverá la métrica principal? |
| **Confianza** | ¿Qué tan seguros estamos de que funcionará? (Con datos, no con intuición.) |
| **Facilidad** | ¿Qué tan rápido y barato se puede lanzar y medir? |

**Puntaje ICE** = (Impacto + Confianza + Facilidad) / 3. Corre primero los de mayor puntaje. Re-puntúa cada mes.

### Velocidad de experimentación

| Métrica | Referencia |
|--------|------------|
| Experimentos lanzados por mes | 4-8 para la mayoría de equipos |
| Tasa de victorias | 20-30% es habitual en programas maduros |
| Duración media del test | 2-4 semanas |
| Hipótesis en cola | 20 o más |
| Mejora acumulada | Ganancias compuestas de todos los ganadores |

### Manual de patrones ganadores

Cuando un test gana, no solo implémentalo: documenta el patrón (hipótesis, muestra, resultado con intervalo de confianza y valor p, métricas de seguridad, diferencias por segmento, por qué funcionó, dónde más aplicarlo). Con el tiempo, ese manual es una biblioteca de patrones probados para tu producto y tu público.

### Cadencia

- **Semanal (30 min)**: revisa tests en curso por problemas técnicos y métricas de seguridad. No declares ganadores antes de tiempo, pero detén tests con seguridad claramente negativa.
- **Cada dos semanas**: cierra tests completados, analiza, actualiza el manual, lanza el siguiente de la cola.
- **Mensual (1 h)**: revisa velocidad, tasa de victorias y mejora acumulada; repone hipótesis; re-prioriza con ICE.
- **Trimestral**: audita el manual; qué patrones se aplicaron en general, cuáles aún no se escalan, qué zonas del embudo están poco probadas.

## Errores habituales

- **Diseño**: cambio demasiado pequeño (indetectable), demasiadas cosas a la vez (no se puede aislar), sin hipótesis clara.
- **Ejecución**: parar antes de tiempo, cambiar cosas a mitad del test, no verificar la implementación.
- **Análisis**: ignorar intervalos de confianza, elegir segmentos a conveniencia, sobreinterpretar resultados no concluyentes.

## Preguntas para Odismar

- ¿Cuál es tu tasa de conversión actual?
- ¿Cuánto tráfico recibe esta página?
- ¿Qué cambio estás considerando y por qué?
- ¿Cuál es la mejora más pequeña que vale la pena detectar?
- ¿Qué herramientas tienes para probar?
- ¿Has probado esta zona antes?

## Límites honestos

- Muse puede diseñar el test, calcular tamaños de muestra y analizar los resultados que Odismar comparta, pero **no puede correr el experimento solo** en el sitio de otro ni en las cuentas de redes sociales. La asignación de variantes, la medición en producción y el lanzamiento dependen de Odismar o de quien administre la plataforma.
- Con el tráfico actual de El Peso Rinde Más (audiencia pequeña y en crecimiento), la mayoría de tests A/B formales no alcanzarán significancia rápido. En ese caso, prioriza cambios grandes y claros, pruebas cualitativas y comparaciones antes/después honestas, y no presentes un resultado prematuro como concluyente.

## Notas para los proyectos de Odismar

- **El Peso Rinde Más**: los tests realistas son comparaciones de Reels (gancho A vs. gancho B en días distintos, misma hora), de descripciones y de portadas. Mide vistas, retención y comentarios; con pocos datos, busca diferencias grandes, no del 5%.
- **Tinta IA**: cuando tenga usuarios, los primeros tests son de onboarding y paywall (una pantalla a la vez), con la skill `ab-testing` para el diseño y `onboarding`/`paywalls` para las variantes.
- **Gumroad**: prueba una variable a la vez en la descripción de una guía (titular, precio, imagen de portada) y compara ventas por semana, no por día.
- Nada se publica ni se cambia en un producto real sin la aprobación explícita de Odismar.

## Skills relacionadas

- `cro`: para generar ideas de test desde principios de conversión.
- `signup`, `onboarding`, `paywalls`, `popups`: para diseñar variantes en cada zona del embudo.

Adaptado de la skill 'ab-testing' del repo marketingskills de Corey Haines (licencia MIT) — https://github.com/coreyhaines31/marketingskills
