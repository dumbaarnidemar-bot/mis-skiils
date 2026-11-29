# Plan de marketing

## Cuándo usar esta skill

- Cuando Odismar dice: "plan de marketing", "plan de crecimiento", "plan GTM", "plan go-to-market", "plan AARRR", "plan de marketing de 90 días", "hoja de ruta de marketing de 12 meses", "plan de CMO fraccionario" o "plan fCMO".
- Cuando necesita un plan completo y ejecutable para un cliente, una empresa que asesora o su propio producto.
- **No usar** cuando quiere un documento táctico de un solo canal (usa la skill de ese canal: emails, anuncios, SEO, etc.) ni cuando solo quiere ideas de marketing sin comprometerse con un plan (usa **marketing-ideas**).

## Qué produce

Un documento de plan completo de 12 meses, estructurado por AARRR (Adquisición, Activación, Retención, Referral, Ingresos), personalizado al presupuesto, equipo y etapa reales del cliente, con un banco de ideas tácticas y una pila de operaciones de marketing. El entregable es un solo documento Markdown listo para pegar en Notion o Google Docs, del tipo que un CMO fraccionario presentaría a fundadores.

Antes de planificar, ejecuta la skill **product-marketing**: el documento de contexto de `~/workspace/user/product-marketing.md` es la base de la sección 2 (marco estratégico). Consulta también `~/MEMORY.md` y `~/USER.md`.

## Las tres fases

### Fase 1 — INIT (investigación + intake)

Lee todos los materiales disponibles sobre el cliente. Reúne datos de las herramientas conectadas (por ejemplo, `meta_ads` para anuncios, `vidiq` para YouTube, `gumroad_mcp` para ventas, `google_sheets` para métricas). Haz una admisión estructurada: resumen del cliente, ICP, estado actual del embudo, estado de financiación, composición del equipo, presupuesto de marketing, canales activos, qué se ha hecho, qué está en curso, qué está atascado, pila de herramientas. Guarda todo en un archivo de investigación en `~/workspace/marketing-plans/{cliente-slug}/research.md`.

Usa la rúbrica de estado actual (17 secciones, 0-5 puntos cada una) como lente de puntuación para la sección 3 del plan. Si Odismar ya tiene una auditoría puntuada, ingiere esos puntajes directamente.

### Fase 2 — REVIEW (recorre cada una de las 13 secciones en interacción)

Presenta el borrador de cada sección en el chat. Para cada sección, Odismar puede:
- Aprobarla tal cual ("bien", "siguiente")
- Ajustarla ("cambia X por Y")
- Añadir observaciones ("menciona también Z")
- Expandirla ("profundiza en esto")

Guarda cada sección confirmada en `~/workspace/marketing-plans/{cliente-slug}/sections/{NN}.md` a medida que avanzas. El trabajo es reanudable: si se interrumpe, vuelve a ejecutar el plan para ese cliente y sigue en la siguiente sección sin terminar.

### Fase 3 — FINALIZE (compila + verifica + entrega)

Compila las 13 secciones en `~/workspace/marketing-plans/{cliente-slug}/final_plan.md`. Haz un pase de verificación: confirma que las referencias cruzadas (números de ideas de marketing-ideas, skills relacionadas) sean correctas; revisa que no haya rutas específicas de la máquina que no deban entregarse; asegura que la voz de marca coincida con el marco estratégico.

Los planes finalizados nunca se sobrescriben en silencio: pregunta a Odismar si quiere revisar como v{N+1}, empezar de cero o reabrir una sección.

## La estructura de 13 secciones

La plantilla completa vive en [references/plan-template.md](references/plan-template.md). Resumen:

1. **Resumen ejecutivo** — 3 grandes apuestas, prioridades de 90 días, resultado a 12 meses. Escrito para poder pegarse en una actualización de inversores.
2. **Marco estratégico** — Reclamo de categoría, ICP destilado, lógica del modelo de negocio, reglas de voz de marca no negociables.
3. **Estado actual** — Equipo, presupuesto, qué está hecho, qué está en curso, qué está atascado. Puntuado contra la rúbrica de 17 secciones.
4. **Adquisición** — Cómo los extraños se enteran. Canales actuales + planeados + omitidos, movimientos de 90 días y 12 meses, skills y herramientas.
5. **Activación** — Cómo un usuario nuevo tiene una experiencia que convierte. Onboarding, primera sesión, registro, paywall, configuración del ciclo de vida.
6. **Retención** — Cómo un usuario convertido se queda y profundiza. Flujos de ciclo de vida, prevención de churn, win-back, soporte como marketing.
7. **Referral** — Cómo los usuarios retenidos traen más usuarios. Mecánicas de embajador, afiliado, guías y boca a boca.
8. **Ingresos** — Precios, paquetes, upsells, bundles, expansión de valor por cliente.
9. **Hoja de ruta de 90 días** — Semanas 1-2 (desbloquear), 3-4 (base), 5-8 (velocidad), 9-12 (compuesto). Etiquetado AARRR, con responsable asignado.
10. **Perspectiva a 12 meses** — Hitos trimestrales ligados a desbloqueos de capacidad por etapa de financiación.
11. **Pila de operaciones de marketing** — Skills de marketing + conectores de Muse mapeados a cada etapa AARRR. Desbloqueos de capacidad por etapa.
12. **Banco de ideas tácticas** — Las 139 ideas de **marketing-ideas** cruzadas con AARRR + estado específico del cliente (Ahora / T2 / T3+ / T4+ / Omitir).
13. **Medición, RACI, decisiones abiertas, apéndice** — Métrica North Star, indicadores adelantados por etapa, tabla RACI, decisiones que bloquean, enlaces a documentos más profundos.

## El encuadre AARRR

AARRR reemplaza el enfoque antiguo de "canales y tácticas" porque obliga a etiquetar cada recomendación por etapa del embudo, lo que hace el plan ejecutable en orden de prioridad. El resumen completo está en [references/aarrr-framework.md](references/aarrr-framework.md). Regla rápida:

- **Adquisición** = extraños → conocen el producto (parte alta del embudo)
- **Activación** = conocen → primera experiencia con valor (registro, onboarding, primera sesión)
- **Retención** = usuarios que repiten (ciclo de vida, prevención de churn, profundizar el uso)
- **Referral** = usuarios retenidos → traen más usuarios (programas, mecánicas virales)
- **Ingresos** = monetización (precios, upsells, bundles, expansión)

La marca y el contenido son **transversales**, no una etapa AARRR: sirven a todas las etapas.

**Regla del límite de registro:** la *intención* de registro (un extraño que llega a la página de registro) es Adquisición. La *finalización* del registro y todo lo posterior (primera acción clave, prueba → pago) es Activación.

## Diagnosticar la restricción principal

Para cada cliente, una o dos etapas AARRR serán la restricción principal. El plan ordena los movimientos ahí primero.

- **Sin usuarios → empieza con Adquisición.** Pre-lanzamiento, lista de espera. El apalancamiento es construir los primeros 100 usuarios.
- **Hay usuarios pero rebotan → empieza con Activación.** Los registros ocurren pero la tasa de activación es baja. El apalancamiento es unir el registro con el primer valor sentido.
- **La activación funciona pero los usuarios abandonan → empieza con Retención.** La retención del mes 1 está por debajo de las normas de la categoría.
- **La retención es fuerte pero el crecimiento es lento → empieza con Referral / Ingresos.** Los usuarios retenidos adoran el producto pero no lo comparten; el precio no se ha probado.
- **Todo funciona a pequeña escala → empieza con Adquisición (escala).** El embudo es sano; la pregunta es solo "más".

## Fijar el presupuesto con método

Usa uno de dos métodos:

1. **Basado en ingresos (5-40% de los ingresos recurrentes anuales)** — parte de un gasto cómodo y pronostica los ingresos resultantes. Mejor cuando hay datos históricos de CAC.
2. **Basado en objetivos** — calcula el presupuesto al revés desde el objetivo de ingresos. Fórmula: `[(Nuevo ARR / (ingreso promedio por cliente × 12)) × CAC] / tasa de retención anual`. Mejor para recaudación o cuando el objetivo es fijo.

Añade siempre un **10-20% de presupuesto experimental** encima: el CAC es la dependencia principal, y la capa experimental financia la inversión en el siguiente canal antes de que el actual se estanque.

Para proyectos de Odismar, los niveles de financiación de startups no aplican tal cual: adapta las etapas a su realidad (presupuesto casi cero, un solo creador, ingresos por guías de Gumroad y monetización de plataformas). El presupuesto experimental aquí puede ser tiempo, no dinero.

## Patrones de crecimiento: la forma real del crecimiento

Los decks muestran palos de hockey. El crecimiento real es una serie de curvas en S con mesetas entre ellas. Implicaciones para el plan:

- **Identificación de fase:** $0-10K ARR (agotador), $10K-100K (medio traicionero), $100K-1M (aceleración). La sección 3 nombra la fase actual; la sección 10 ordena el paso a la siguiente.
- **Lineal vs. función escalón:** la mayor parte del crecimiento sano es lineal (adiciones predecibles por mes) puntuado por funciones escalón (lanzamiento de un nivel empresarial, nuevo segmento, avance de canal). El plan debe describir ambas con honestidad, no prometer exponencial.
- **Capas de curvas en S:** canal × producto × mercado. Empieza la siguiente curva en S mientras la actual sigue creciendo. Agotar una sola curva hasta su techo antes de invertir en la siguiente produce mesetas de varios meses.

## Modelo de equipo y agencia

La estrategia vive dentro. La ejecución puede —y a menudo debe— externalizarse. Tres implicaciones para cada plan:

1. **La primera contratación es un estratega, no un táctico.** Busca un profesional en forma de π (dos conjuntos profundos de habilidades). Combinaciones comunes de alto apalancamiento: marketing de producto + marketing de crecimiento, marketing de producto + marketing de contenidos, marketing de crecimiento + marketing de contenidos.
2. **Titula con conservadurismo.** La primera contratación de marketing casi siempre es Gerente o Líder, no VP ni CMO. Los títulos inflados te encierran cuando escalas.
3. **Usa contratistas y agencias pequeñas de nicho para la ejecución.** La mayoría de las empresas pre-Serie A deberían depender de contratistas individuales para casi todo el trabajo externalizado.

Para Odismar, el "equipo" es él más Muse: la estrategia la define él, la ejecución la apoya Muse, y los contratistas solo entran para tareas puntuales que él apruebe.

## Qué debe personalizar cada plan

Un plan genérico es un plan fallido. Cada plan debe personalizar explícitamente:

1. **Presupuesto actual de marketing:** $/mes exactos, desglosados por línea (pago, herramientas, personal, retenciones). Más CAC combinado (debe incluir salarios, costos de contenido, herramientas, retenciones, no solo gasto de pago) y % actual de ingresos.
2. **Economía unitaria:** ingreso promedio por cliente, tasa de retención anual, LTV. Alimentan las matemáticas del presupuesto.
3. **Composición del equipo y superficie:** cada persona que toca marketing, con lo que posee. Identifica si el responsable estratégico (si lo hay) es en forma de π, en forma de T o solo táctico.
4. **Qué está haciendo el cliente ahora:** por canal, con estado (funciona / no / por decidir).
5. **Qué ya ha hecho que debe reconocerse:** lanzamientos pasados, momentos de PR, contenido, alianzas. No escribas un plan que ignore el trabajo del que están orgullosos.
6. **Fase de crecimiento:** $0-10K ARR / $10K-100K / $100K-1M / $1M+. Cada fase tiene su propia restricción principal.
7. **Hitos futuros de financiación:** cuándo cierra la siguiente ronda, qué nivel de presupuesto desbloquea y qué capacidad entra en línea.
8. **Las skills de marketing mapeadas a movimientos específicos:** cada movimiento en las secciones AARRR nombra la skill que lo ejecuta.
9. **Las conexiones de API/conector que habilitan la ejecución:** cada movimiento nombra las herramientas que lo hacen posible sin contratar.

Si no puedes confirmar alguno de estos en INIT, enuméralo en las "Decisiones abiertas" de la sección 13: nunca lo pases por alto. **El CAC desconocido es la decisión abierta de mayor impacto:** cada proyección de ingresos depende de él.

## Variaciones comunes por tipo de cliente

La estructura del plan se mantiene. Lo que cambia:

- **SaaS B2B:** la adquisición se apoya en SEO + contenido + outbound + LinkedIn. La activación es registro + prueba del producto. La retención es uso del producto + gestión de cuentas. El referral es defensa del cliente. Los ingresos son expansión / retención neta de ingresos.
- **App de consumo D2C:** la adquisición se apoya en tienda de apps + social de pago + influencers + PR. La activación es onboarding + primera sesión + paywall. La retención es email de ciclo de vida + push. El referral es mecánicas de compartir. Los ingresos son suscripción + upsell.
- **Marketplace:** la activación tiene dos lados (oferta + demanda). La retención es frecuencia de transacción repetida. Los ingresos son tasa de toma × volumen bruto.
- **Herramienta para desarrolladores:** la adquisición se apoya en contenido técnico + DevRel + SEO de documentación. La activación es primera construcción / primera integración. La retención es profundidad de integración. El referral es adopción por el equipo.
- **Creador / proyecto de contenido (como El Peso Rinde Más):** la adquisición es Reels/Shorts orgánicos + SEO de YouTube; la activación es seguir el canal y descargar la guía gratis; la retención es constancia de publicación y comunidad en comentarios; el referral es compartir los Reels; los ingresos son guías de Gumroad + monetización de plataformas. Adapta las secciones 4-8 a este embudo.

## Barra de calidad

**Señales de un buen plan:**
- Cada movimiento nombra la etapa AARRR a la que sirve
- Cada recomendación está anclada en datos reales del cliente (su presupuesto real, su equipo real, sus canales reales)
- La hoja de ruta de 90 días tiene responsables, no solo acciones
- La sección de financiación explica qué cambia cuando cierra la siguiente ronda
- La sección de pila de operaciones nombra skills + conectores concretos por movimiento
- El banco de ideas muestra lo que NO hacemos y por qué (ideas omitidas con justificación)
- El resumen ejecutivo puede sostenerse solo: podría pegarse en una actualización de inversores
- Las decisiones abiertas son explícitas, no se pasan por alto

**Modos de fallo que hay que evitar:**
- Enumerar tácticas sin orden
- Recomendar cosas que el equipo no puede ejecutar con su tamaño actual
- Fingir que existe presupuesto de pago antes de que cierre la ronda
- Pasar por alto métricas incómodas (por ejemplo, el churn) en vez de nombrarlas como decisiones abiertas
- Lenguaje genérico ("construye una comunidad", "mejora el SEO") sin movimientos específicos
- Ignorar la voz de marca: cada sección del plan debe respetar las reglas de voz del cliente
- Rellenar el plan con skills o ideas que el cliente no necesita en realidad
- No reconocer el trabajo que el equipo ya ha hecho

## Formato de entrega

El entregable final es un solo archivo Markdown: `~/workspace/marketing-plans/{cliente-slug}/final_plan.md`.

Los encabezados (`## 1. Resumen ejecutivo`, etc.) son H2 para un pegado limpio en Notion. Tablas para cualquier comparación estructurada (RACI, banco de ideas, pila de operaciones). Leyenda de estado para el banco de ideas. Las referencias internas a otras secciones usan `§N` (por ejemplo, "ver §5 para el detalle de Activación").

Expectativa de longitud: ~8,000-12,000 palabras para un plan completo. Más corto está bien si el cliente es de etapa temprana con superficie limitada; más largo está bien si el cliente tiene años de historia que reconocer. Para El Peso Rinde Más, un plan de 3,000-5,000 palabras suele bastar: no infles el documento.

## Diseño de archivos por plan

```
~/workspace/marketing-plans/
└── {cliente-slug}/
    ├── materials/         # Archivos aportados por el cliente
    ├── research.md        # Registro de investigación escrito durante INIT
    ├── progress.md        # Máquina de estados: fase, sección actual, artefactos aprobados, versión del plan
    ├── sections/
    │   ├── 01.md          # Cada sección aprobada guardada como artefacto canónico
    │   └── ...            # Con cero a la izquierda para que ordenen bien
    └── final_plan.md      # Entregable compilado (salida de FINALIZE)
```

## Preguntas clave durante INIT

1. **Estado de financiación:** ¿en qué ronda estás? ¿Cuánto has recaudado hasta ahora? ¿Cuánto falta? ¿Próximas rondas y plazos?
2. **Equipo:** ¿quiénes tocan marketing? ¿Qué posee cada uno? ¿Dónde están los huecos?
3. **Presupuesto:** ¿cuál es el gasto mensual actual de marketing, desglosado por adquisición de pago, herramientas, retenciones, personal? ¿Qué presupuesto se desbloquea cuando cierre la siguiente ronda?
4. **Canales actuales:** ¿qué funciona hoy? ¿Qué no? ¿Qué no has probado aún?
5. **Ya hecho:** ¿qué campañas, lanzamientos, contenido o momentos de PR pasados debe reconocer este plan?
6. **En curso:** ¿qué está redactado pero no enviado? ¿Qué bloquea cada elemento?
7. **Pila de herramientas:** ¿qué está conectado? (para Odismar: facebook_cli, instagram, gmail, google_drive, google_docs, google_sheets, gumroad, meta_ads, vidiq, canva, runway, zapier, notion, google_tasks)
8. **¿Beta o GA?** Si el producto está en beta, ¿cuál es el plazo de GA? ¿Qué limitaciones existen?
9. **Lo más importante que hay que arreglar este trimestre:** la lectura del fundador.
10. **Lo más importante que hay que ignorar este trimestre:** lo que parece importante pero no lo es.

## Límites en Muse

- Muse no tiene los servidores MCP de pago de la skill original (Ahrefs, GA4, Stripe, Customer.io). Adapta la pila de operaciones a los conectores reales de Odismar (ver la lista en INIT) y a `browser.search` / `browser.open` para investigación pública.
- Las herramientas de pago (anuncios, herramientas SEO) solo se proponen con su costo y con la aprobación de Odismar antes de gastar.
- Nada se publica sin su aprobación: el plan es un documento para revisar, no una ejecución automática.

## Skills relacionadas

- **product-marketing**: ejecútala primero. Captura posicionamiento, ICP y voz en `~/workspace/user/product-marketing.md` para que cada sección del plan parta de la misma base.
- **marketing-ideas**: fuente de las 139 tácticas de la sección 12.
- **content-strategy**: profundiza la parte de contenido de la sección 4 (Adquisición).
- **copywriting** y **copy-editing**: trabajo profundo de copy en las secciones 5 y 8.
- **marketing-psychology**: por qué ciertos movimientos convierten; útil para las secciones 5-7.

Adaptado de la skill 'marketing-plan' del repo marketingskills de Corey Haines (licencia MIT) — https://github.com/coreyhaines31/marketingskills
