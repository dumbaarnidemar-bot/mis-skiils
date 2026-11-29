# Operaciones de ingresos (RevOps)

## Cuándo usar esta skill

- Odismar te pide ordenar cómo llegan los clientes y las ventas: seguidores que preguntan, cotizaciones de herrería o tatuaje, compradores de guías en Gumroad.
- Te dice "los mensajes se me pierden", "no sé quién me pidió cotización", "no sé cuántos se convierten en clientes" o "¿cuándo paso de publicar a vender?".
- Quiere un sistema simple para seguir a cada interesado desde el primer mensaje hasta la venta y la recomendación.
- Quiere definir cuánto tarda en responder, qué datos pedir y cómo medir si el esfuerzo de marketing se convierte en ingresos.

## Antes de empezar

Lee primero `~/workspace/user/product-marketing.md` (si existe), `~/MEMORY.md` y `~/USER.md`. Usa ese contexto y solo pregunta lo que falte.

Reúne lo que puedas de esto (pregunta si no está):

1. **Qué se vende** — herrería (puertas, portones, estructuras), tatuajes (diseños, stencil, sesiones), guías de finanzas en Gumroad a $49 MXN, app Tinta IA.
2. **Cómo llegan hoy los interesados** — mensajes de Facebook/Instagram, WhatsApp, Messenger, comentarios en Reels, Gumroad.
3. **Cómo se les da seguimiento hoy** — ¿hay una hoja, un cuaderno, solo la memoria? ¿Qué se pierde?
4. **Objetivo** — ¿más ventas, responder más rápido, no perder cotizaciones, medir qué canal vende?

No bloquees el trabajo por datos que falten: usa lo que haya y anota qué lo haría mejor.

## Principios

### Una sola fuente de verdad
Un solo lugar registra a cada interesado. Si los datos viven en la cabeza, en WhatsApp y en un cuaderno, se contradicen y se pierden. En la escala de Odismar ese lugar es una hoja de Google Sheets (ver `references/ciclo-de-vida.md`) respaldada por Google Tasks para los seguimientos.

### Define antes de automatizar
Primero escribe en papel las etapas, los criterios y las reglas de respuesta. Automatizar un proceso roto solo produce errores más rápido. Con Zapier puedes automatizar después (aviso por mensaje nuevo, tarea creada), nunca antes de tener las definiciones claras.

### Mide cada traspaso
Cada cambio de manos es una fuga posible: del Reel al mensaje, del mensaje a la cotización, de la cotización al pago, del pago a la recomendación. Cada traspaso necesita un responsable (casi siempre Odismar, con Pecas preparando) y un tiempo máximo de respuesta.

### Todos de acuerdo en qué significa cada cosa
Un "interesado" es lo mismo para el contenido de finanzas que para la herrería. Si el contenido llama "cliente" a alguien que solo comentó, la definición está mal.

## Ciclo de vida del interesado (adaptado a Odismar)

En el original B2B/SaaS las etapas son Subscriber → Lead → MQL → SQL → Opportunity → Customer → Evangelist. Aquí no hay equipo de ventas ni CRM empresarial: hay una persona y sus canales. Las etapas son las mismas ideas, con nombres de su mundo:

| Etapa | Entra cuando | Sale cuando | Responsable |
|-------|--------------|-------------|-------------|
| **Seguidor** | Sigue la cuenta, ve un Reel, se suscribe | Pide información o muestra interés concreto | Contenido |
| **Interesado** | Escribe por mensaje, comentario o formulario | Da datos básicos y describe lo que quiere | Odismar / Pecas |
| **Calificado** | Encaja en lo que se ofrece y tiene presupuesto y fecha aproximada | Se le envía cotización o se agenda cita | Odismar |
| **Cotización** | Recibió precio y alcance por escrito | Acepta, rechaza o queda en pausa con fecha | Odismar |
| **Cliente** | Pagó anticipo o compró la guía | Se entrega el trabajo o la guía | Odismar |
| **Recurrente** | Vuelve a comprar o pide otro trabajo | Sigue activo | Odismar |
| **Recomendador** | Recomienda, deja reseña o trae a alguien | Participación continua | Odismar |

Ejemplos concretos:

- **Guías Gumroad:** seguidor → compra en Gumroad ($49 MXN) → cliente. Si pregunta antes de comprar y no compra, queda como interesado con el motivo.
- **Tatuaje:** seguidor → mensaje con idea y zona del cuerpo → calificado (tamaño, estilo, fecha) → cotización con precio y anticipo → cliente con cita agendada.
- **Herrería:** interesado → visita o fotos y medidas → cotización por escrito (materiales, mano de obra, tiempo) → anticipo → cliente.

### Traspaso y tiempos de respuesta

- Responde el primer mensaje el mismo día; lo ideal es en menos de 1 hora en horario de trabajo. Pasadas 24 horas el interesado está prácticamente frío.
- Quien recibe una cotización y no responde en 3 días recibe un seguimiento corto y amable. A los 7 días, un segundo y último seguimiento.
- Un interesado rechazado (sin presupuesto, fuera de zona, trabajo que no se hace) se registra con el motivo y pasa a una lista de seguimiento suave, no se borra.

## Calificación (scoring) simple

No hace falta un modelo de 100 puntos empresarial. Usa una puntuación sencilla de 0 a 10 con dos mitades:

**Encaje (0–5):** ¿es lo que Odismar vende?

- Quiere herrería, tatuaje o una guía de finanzas: +3 a +5 según qué tan claro lo tiene.
- Pide algo que no se ofrece (otro servicio, otra ciudad sin forma de entregarlo): 0, se descarta con amabilidad.
- Solo curiosea sin necesidad concreta: +1.

**Intención (0–5):** ¿qué tan cerca está de comprar?

- Pide precio, fecha o anticipo: +5.
- Ya vio precios o la guía y pregunta un detalle: +3.
- Solo dio "me gusta" o preguntó algo general: +1.

**Regla:** 7 o más es prioridad del día; 4–6 se atiende en orden; 3 o menos va a seguimiento suave. Revisa la puntuación cada mes: si los de 7+ no compran, el criterio está mal y hay que ajustarlo.

Errores comunes:

- Dar mucho peso a un "me gusta" o a descargar algo gratis: investigar no es intención de compra.
- No registrar los motivos de rechazo: sin ellos no se aprende por qué se pierde.
- Dejar la puntuación fija para siempre: el comportamiento cambia y el modelo debe recalibrarse.

## Pipeline: de la cotización al cobro

| Etapa | Dato obligatorio | Sale cuando |
|-------|------------------|-------------|
| **Calificado** | Nombre, contacto, qué quiere, zona | Se envía cotización |
| **Cotización enviada** | Precio, alcance, anticipo, vigencia | Acepta o rechaza |
| **Anticipo pagado** | Monto, fecha, método de pago | Se agenda o se fabrica |
| **Entregado** | Fecha de entrega, conformidad del cliente | Se pide reseña o recomendación |
| **Perdido** | Motivo (precio, tiempo, otro proveedor, sin respuesta) | Se registra y se archiva |

Higiene del pipeline:

- **Campos obligatorios por etapa:** no se avanza una cotización sin precio y vigencia por escrito.
- **Alertas de estancamiento:** una cotización sin respuesta en más de 7 días se marca para seguimiento; un trabajo sin anticipo en más de 14 días se marca como en riesgo.
- **Disciplina de fechas:** si una entrega se mueve, se registra el motivo; no se mueve en silencio.
- **Descuentos:** solo Odismar aprueba un descuento. Nunca se ofrece un descuento para cerrar rápido sin su sí explícito. Si todos piden la misma excepción, esa excepción debería volverse la regla.

## Automatizaciones que sí existen aquí

No hay HubSpot ni Salesforce. Las automatizaciones reales de Muse son:

- **Registro:** cada mensaje de interés se anota en la hoja de seguimiento (Google Sheets) con fecha, canal, qué pide y puntuación.
- **Tarea de seguimiento:** al registrar un calificado, crea una tarea en Google Tasks con fecha límite según el tiempo de respuesta.
- **Alerta de estancamiento:** revisa la hoja cada semana y marca los casos sin movimiento.
- **Resumen:** en el resumen diario de estadísticas puedes incluir cuántos interesados, cotizaciones y ventas hubo, por canal.
- **Zapier:** solo para conectar lo anterior cuando el volumen lo justifique, con aprobación de Odismar y costo claro antes de activar nada de pago.

## Métricas que importan

| Métrica | Fórmula | Para qué sirve |
|---------|---------|----------------|
| Mensajes → calificados | Calificados / mensajes recibidos | ¿Llegan personas adecuadas? |
| Calificados → cotización | Cotizaciones / calificados | ¿Se responde con propuesta? |
| Cotización → venta | Ventas / cotizaciones | ¿El precio y la propuesta cierran? |
| Tiempo de primera respuesta | Minutos del mensaje a la respuesta | La velocidad es el factor que más convierte |
| Ticket promedio | Ingresos / ventas | ¿Sube o baja lo que deja cada venta? |
| Ventas por canal | Ventas por Facebook, Instagram, WhatsApp, Gumroad | ¿Dónde conviene publicar más? |
| Recomendaciones | Clientes que refieren a alguien | La venta más barata es la recomendada |

No uses CAC ni LTV:CAC de empresa grande: con volúmenes pequeños, lo que manda es el tiempo de respuesta, la conversión por canal y el ticket promedio. Si algún día el volumen crece, entonces sí vale calcular costo por cliente.

## Formato de entrega

Cuando entregues trabajo de RevOps, da:

1. **Documento de etapas** — definiciones con criterios de entrada y salida, responsable y tiempos.
2. **Hoja de seguimiento** — Google Sheets con las columnas de `references/ciclo-de-vida.md`, lista para usar.
3. **Reglas de respuesta y seguimiento** — tiempos máximos y textos cortos de seguimiento.
4. **Tablero de métricas** — las 7 métricas de arriba, con la fuente de cada dato.

## Preguntas para afinar

1. ¿Qué canal trae más interesados hoy y cuál vende más?
2. ¿Dónde se pierden los interesados: en la respuesta, en la cotización o en el pago?
3. ¿Qué datos pides hoy antes de cotizar?
4. ¿Cuánto tardas en responder un mensaje en un día normal?

## Límites honestos

- Muse no tiene un CRM empresarial conectado ni acceso automático a los mensajes de WhatsApp, Messenger o Instagram: el registro depende de que Odismar (o Pecas, cuando él pase los mensajes) anote cada interesado en la hoja.
- No hay lead scoring automático ni enriquecimiento de datos: la puntuación es manual y simple, a propósito.
- Si el volumen crece a decenas de interesados por semana, habrá que evaluar un CRM real; hasta entonces, la hoja es suficiente.

## Skills relacionadas

- **prospecting**: para construir la lista de a quién contactar.
- **sales-enablement**: para cotizaciones, one-pagers y manejo de objeciones.
- **pricing**: para decidir precios y descuentos.
- **offers**: para armar lo que realmente se vende.

Adaptado de la skill 'revops' del repo marketingskills de Corey Haines (licencia MIT) — https://github.com/coreyhaines31/marketingskills
