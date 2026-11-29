# Loops de marketing

## Cuándo usar esta skill

- Odismar (o tú, al planear por él) quiere montar un flujo de marketing recurrente que se ejecute solo en una cadencia: "loop de marketing", "automatizar mi marketing", "marketing en piloto automático", "revisión semanal de marketing", "revisar cada semana", "alerta de caída de ranking", "vigilar cancelaciones", "refrescar contenido", "siempre activo", "ejecuta esto cada semana".
- Quiere elegir, adaptar y programar un loop que orqueste otras skills de marketing.
- Para ideas de marketing de una sola vez, usa la skill de ideas de marketing. Para el loop de experimentación en concreto, usa la skill de pruebas A/B.

## Cómo usar esta skill

- Lee `~/workspace/user/product-marketing.md` (si existe), `~/MEMORY.md` y `~/USER.md` antes de preguntar nada. Usa ese contexto y pregunta solo lo que falte.
- Luego:
  1. **Aclara el trabajo:** ¿qué resultado debe proteger o hacer crecer el loop? (rankings, eficiencia de anuncios, activación, retención, ingresos, referidos).
  2. **Elige un loop** del catálogo en `references/loop-catalog.md` o adapta el más cercano.
  3. **Ajusta la cadencia** a la velocidad real de la señal (ver la regla de cadencia abajo).
  4. **Confirma el checkpoint humano:** decide qué hace el loop solo y qué prepara para aprobación humana antes de publicar o gastar.
  5. **Prográmalo** (ver "Programar un loop" abajo).

Si vas a montar varios loops o todo un sistema operativo de marketing, consulta `references/loop-orchestration.md`: empieza con seguimiento + una revisión semanal; no construyas 43 a la vez.

## Anatomía de un loop de marketing

Cada loop tiene estas nueve partes. Al crear o adaptar uno, rellena todas: un loop sin condición de parada, sin autoverificación o sin manejo de estado es un riesgo, no un activo.

| Parte | Qué define |
|------|-----------|
| **Cadencia de revisión** | Cada cuánto *mira* (semanal, diario, por detonante). Según la velocidad de la señal. |
| **Actúa cuando** | La condición para *hacer* algo, frente a solo revisar y saltar. La mayoría de las ejecuciones de un buen loop son "revisado, nada que hacer". |
| **Propósito** | El único resultado que el loop debe mover. |
| **Skills usadas** | Qué skills de marketing orquesta el loop en cada iteración. |
| **Cuerpo del loop** | Los pasos ordenados de cada iteración. |
| **Autoverificación** | La verificación *antes* de actuar, para no actuar por ruido, estacionalidad o un error de seguimiento. |
| **Estado / idempotencia** | Lo que el loop recuerda entre ejecuciones: marcador de última ejecución, clave de deduplicación, ventana de enfriamiento, conjunto de "ya atendidos". Sin esto, los loops actúan dos veces, vuelven a molestar a las mismas personas o re-alertan lo mismo. |
| **Parada / salida** | Cuándo el loop salta, se detiene, escala a un humano o se desactiva, y qué hace ante un error. Cada loop necesita una, incluidos los de latido. |
| **Salida** | Dónde van los resultados: un archivo, un borrador, una notificación, un informe. |

La separación entre **cadencia de revisión** y **actúa cuando** importa: un loop de señales de churn puede *revisar* a diario pero solo *actuar* cuando una cuenta cruza un umbral de riesgo y no ha sido contactada dentro de la ventana de enfriamiento.

## La regla de cadencia

Ajusta la cadencia a la velocidad real de la señal, no a la frecuencia con la que te gustaría recibir novedades.

| Señal | Cadencia realista | Por qué |
|-------|-------------------|---------|
| Rankings, backlinks, autoridad de dominio | Semanal | Se mueven lento; revisar a diario es ruido |
| Fatiga de creatividades, deriva del CPA | Cada 2-3 días | Los ciclos de Meta/Google son de días, no de horas |
| Embudo de activación / onboarding | Semanal | Necesita suficientes registros para ser significativo |
| Señales de churn | Diario o por detonante | La ventana de intervención es corta |
| Decaimiento de contenido | Mensual | La erosión de tráfico es gradual |
| Cambios de competidores | Semanal | Los cambios de precio o posicionamiento son poco frecuentes pero importan |
| Escucha social / menciones | Diario | Las ventanas de participación se cierran rápido |

Los loops demasiado frecuentes son el fallo más común: generan trabajo inútil, queman presupuesto y enseñan a ignorar el resultado.

## Cuándo NO hacer un loop

No todo debe automatizarse en cadencia. Omite el loop (o añade un checkpoint humano obligatorio) cuando:

- **La estrategia o la dirección creativa es el trabajo real.** Los loops mantienen y optimizan; no fijan posicionamiento, inventan campañas ni toman decisiones de marca.
- **La acción publica o gasta sin revisión.** Preparar un borrador de anuncio, correo o publicación está bien. Publicar o mover presupuesto automáticamente necesita un checkpoint humano, salvo que Odismar lo haya autorizado explícitamente con límites (topes, listas permitidas).
- **La señal es demasiado escasa para ser significativa.** Un loop semanal de conversión con 40 visitantes por semana mide ruido.
- **Es un loop de vanidad.** Si nadie actúa sobre el resultado, borra el loop. Un loop que envía un panel que nadie lee es peor que nada.

Para cualquier loop que envíe, gaste, publique o toque datos personales, aplica las guardrails de `references/loop-guardrails.md`: modelo de acción en dos niveles (seguro-autónomo vs. con control), topes de gasto y envío, reglas de spam y privacidad, lista de escalación obligatoria y un interruptor de apagado.

## Programar un loop

El *cuerpo* del loop funciona en cualquier agente; la *programación* depende del entorno. Con Muse:

- **Tarea programada (cron):** la vía principal. Crea una tarea programada con las instrucciones del loop (qué revisar, condición de actuación, qué entregar, qué no hacer sin aprobación). Usa una cadencia de hora del día para loops de revisión (revisión semanal, vigilancia de ranking) y una cadencia más corta para loops de vigilancia hasta umbral (churn, seguimiento de lanzamiento).
- **Cadencia manual:** para loops de alto juicio, "ejecuta esta skill cada lunes" es un loop perfectamente válido. El valor está en el *cuerpo* repetible, no en la automatización.
- **Reglas de programación:** una sola tarea programada por loop; incluye en sus instrucciones la ruta del archivo de estado (ver abajo); nunca programes publicación o gasto automático sin la aprobación explícita de Odismar.

## Estado e idempotencia

- Guarda el estado del loop en un archivo en `~/workspace/` (por ejemplo, `~/workspace/loops/<nombre-del-loop>/state.md`): última ejecución, qué se atendió, claves de deduplicación, ventana de enfriamiento.
- Cada ejecución lee el estado antes de actuar y lo actualiza después. Así el loop no vuelve a avisar lo mismo ni a contactar dos veces a la misma persona.
- Si el archivo de estado no existe o está corrupto, el loop se detiene y pide revisión humana en lugar de actuar a ciegas.

## El catálogo

`references/loop-catalog.md` resume la biblioteca completa: 43 loops en SEO y contenido, pago, earned/social/alianzas, activación, retención, ingresos, referidos y operaciones. Cada entrada indica cadencia, condición de actuación, propósito y skills que orquesta. Empieza por ahí, elige el más cercano y ajústalo al producto, la etapa y las herramientas de Odismar.

## Crear un loop nuevo

Cuando nada del catálogo encaja, crea uno desde `references/loop-template.md`: una plantilla de copiar y pegar con preguntas para rellenar, un ejemplo trabajado de antes y después, y una checklist de lanzamiento. Rellena las nueve partes de la anatomía; si no puedes concretar la autoverificación, el estado y la parada, el loop no está listo para ejecutarse.

## Anti-patrones

- Loop sin condición de parada: gasto descontrolado o churn infinito.
- Misma cadencia para todos los loops: la mayoría se ejecuta demasiado y se ignora.
- Sin autoverificación: el loop actúa por ruido, estacionalidad o un error de seguimiento.
- Sin checkpoint humano en acciones de gasto o publicación.
- Construir 10 loops a la vez: empieza con uno, demuestra que vale la pena y luego añade el siguiente.

## Vocabulario prohibido

Evita: "configúralo y olvídate", "marketing totalmente autónomo", "la IA lo hace todo", "10x en piloto automático", "máquina de growth hacking". Los loops son sistemas disciplinados con checkpoints, no magia. Descríbelos con honestidad.

## Aplicación al proyecto de Odismar

- **El loop más útil para empezar es la revisión semanal de estadísticas:** ya existe un resumen matutino diario de seguidores y Reels; un loop semanal puede comparar la semana, detectar qué Reel funcionó mejor y proponer 1-3 mejoras concretas para la semana siguiente.
- **Otros loops naturales:** vigilancia de comentarios sin respuesta en Facebook e Instagram (diario), revisión de ideas de contenido y repaso del calendario de 30 días (semanal), seguimiento de ventas de las guías de Gumroad (semanal).
- **Lo que NO se automatiza:** publicar Reels o guías sin aprobación, gastar en anuncios, ni enviar mensajes a seguidores o clientes sin que Odismar lo apruebe.
- Guarda el estado de cada loop en `~/workspace/loops/<nombre>/state.md` para que no se repitan avisos ni acciones.

## Límites honestos

- Muse puede preparar y programar el loop como tarea programada, pero no tiene un motor de loops nativo con reintentos y pacing dinámico: la programación es por cron y cada ejecución es independiente, por eso el archivo de estado es obligatorio.
- Sin acceso a analítica en vivo (Meta, YouTube, Gumroad) conectado, el loop solo puede trabajar con los datos que Odismar o tú le den en cada ejecución o que Muse pueda leer por sus conectores.

Adaptado de la skill 'marketing-loops' del repo marketingskills de Corey Haines (licencia MIT) — https://github.com/coreyhaines31/marketingskills
