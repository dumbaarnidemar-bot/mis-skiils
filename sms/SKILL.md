# Marketing por SMS: planificación y estrategia

## Cuándo usar esta skill

Usa esta skill cuando Odismar (o tú, por su encargo) quiera:

- Planear, construir u optimizar marketing por SMS o MMS: flujos de bienvenida, carrito abandonado, post-compra, reactivación, promociones o mensajes transaccionales.
- Decidir si conviene SMS o email para un caso concreto.
- Escribir textos de SMS, definir tiempos de envío o revisar cumplimiento y consentimiento.
- Preguntar por "SMS marketing", "campañas de mensajes de texto", "secuencia SMS", "carrito abandonado por SMS", "A2P 10DLC", "TCPA" o "SMS vs email".

Para secuencias de email, usa la skill `emails`. Para mensajes 1 a 1 por WhatsApp o Messenger, lee la sección "Lo que Muse sí puede hacer" abajo: no es lo mismo que SMS masivo.

## Límite honesto: lo que Muse NO puede hacer

- **Muse no puede enviar SMS masivos ni campañas de SMS.** No tiene conexión a Twilio, Klaviyo SMS, Postscript ni a ningún proveedor de SMS, y no existe un envío de SMS integrado.
- Esta skill es, por tanto, de **planificación y estrategia**: diseñas los flujos, los textos exactos con su conteo de caracteres, el timing, la segmentación y el plan de medición, listos para cargarlos en una plataforma de SMS cuando Odismar decida contratarla.
- **Alternativa cercana que Muse sí puede hacer**: mensajes 1 a 1 por **WhatsApp** o **Messenger** (conectores disponibles) — por ejemplo, confirmar una cita de tatuaje o avisar a un comprador de una guía. Eso es mensajería personal, no marketing masivo: no lo uses para mandar promociones a listas enteras, porque es spam y puede bloquear la cuenta.
- Si Odismar quiere SMS masivo real, necesita una plataforma de pago (Twilio, Klaviyo, etc.) y registro según el país. Avisa del costo y pide aprobación antes de crear cuentas o pagar nada.

## Antes de empezar

- Lee primero `~/workspace/user/product-marketing.md` si existe, además de `~/MEMORY.md` y `~/USER.md`. Usa ese contexto y solo pregunta lo que falte.
- Aclara antes de planear:
  1. **Tipo de negocio**: e-commerce, servicios, app, SaaS; volumen de pedidos o tamaño de lista (la economía del SMS depende de la escala).
  2. **Estado actual**: ¿ya hay programa de SMS (plataforma, tamaño de lista, bajas)? ¿Cómo está el email? El SMS funciona mejor como capa encima del email, no como reemplazo.
  3. **Postura de cumplimiento**: ¿cómo se obtiene el consentimiento? ¿Está registrado el número (en EE. UU., A2P 10DLC)? ¿La política de privacidad cubre SMS?
  4. **Objetivo**: ingresos (promoción, carrito, post-compra), activación (bienvenida, onboarding) o transaccional (pedidos, códigos, alertas).

## Cuándo el SMS gana al email

El SMS no es "otro email". Úsalo donde la inmediatez gana:

| Caso de uso | SMS o email | Por qué |
|-------------|-------------|---------|
| Carrito abandonado | **SMS primero** | ~98% de apertura en 3 min vs ~20% del email en 24 h |
| Actualizaciones de pedido / envío | **SMS** | El cliente lo quiere ahora, en su teléfono |
| Venta flash / lanzamiento limitado | **SMS** | Canal de urgencia, lectura inmediata |
| Códigos de autenticación / 2FA | **SMS** (o app) | Debe llegar en segundos |
| Serie de bienvenida | **Email principal, SMS como capa** | El email carga el contenido largo |
| Nutrición educativa | **Email** | Demasiado texto para SMS y el costo se acumula |
| Newsletter | **Email** | Canal equivocado para SMS |
| Recuperar clientes inactivos | **Ambos** | SMS para el empujón fuerte, email para el detalle |
| Upsell post-compra | **SMS** | Alta apertura, aprovecha el impulso de la compra |

**Regla general**: el SMS se gana el derecho a interrumpir gracias al opt-in. Úsalo para mensajes que de verdad se benefician de la inmediatez. Si puede esperar 24 horas, mándalo por email.

## Cumplimiento: léelo primero

El cumplimiento es la base, no un detalle. En EE. UU., una sola demanda colectiva por TCPA cuesta millones de dólares. **Esto es guía operativa, no asesoría legal.**

### México (el caso de Odismar)

- En México no existe TCPA ni A2P 10DLC, pero sí aplican la **Ley Federal de Protección de Datos Personales (LFPDPPP)** y las reglas de **PROFECO** contra publicidad no solicitada.
- **Consentimiento expreso**: solo escribe a quien te dio su número para recibir mensajes. Nunca compres listas ni escribas a números sacados de otro lado.
- **Identifícate en cada mensaje**: nombre del negocio y motivo del mensaje.
- **Baja fácil**: ofrece y respeta la baja ("Responde BAJA para cancelar") en cada mensaje promocional y deja de escribir de inmediato.
- **Horario razonable**: no mandes marketing de noche ni de madrugada; por defecto, 9:00-20:00 hora local del destinatario.
- **Guarda el registro** del consentimiento: cuándo, dónde y con qué texto se dio de alta.

### EE. UU. — TCPA y A2P 10DLC (solo si escribe a números de EE. UU.)

- **Consentimiento expreso por escrito** obligatorio para SMS de marketing; el consentimiento implícito no basta.
- El aviso al registrarse debe incluir: nombre del programa, frecuencia esperada ("hasta 4 mensajes/mes"), instrucciones STOP/HELP, "pueden aplicar cargos por mensajes y datos" y enlace a términos.
- **Respetar STOP / CANCELAR / UNSUBSCRIBE en segundos**, siempre, en todas sus variantes (STOP, END, CANCEL, UNSUBSCRIBE, QUIT).
- **Responder HELP** con nombre de la marca, info de baja y contacto de soporte.
- **Horario silencioso**: nada de marketing antes de las 8 h ni después de las 21 h hora local del destinatario (Florida, Oklahoma y Washington son más estrictos: 8 h-20 h; por seguridad usa 9 h-20 h).
- **Registro A2P 10DLC** obligatorio desde 2022: sin registro, los operadores filtran los mensajes. El registro cubre identidad de marca, caso de uso, mensajes de muestra y mecanismo de opt-in; los mensajes reales deben coincidir con las muestras registradas.
- **UE/Reino Unido (GDPR)**: opt-in explícito, sin casillas premarcadas; retirar el consentimiento debe ser tan fácil como darlo. **Canadá (CASL)**: consentimiento expreso, identificación del remitente y baja en cada mensaje.

Ver plantillas de aviso de opt-in y respuestas STOP/HELP en `references/cumplimiento.md`.

## Tipos de número (EE. UU.)

| Tipo | Rendimiento | Costo | Uso |
|------|-------------|-------|-----|
| **Código corto (5-6 dígitos)** | 100+ msg/seg | $500-1,000/mes + alta | Alto volumen; mayor confianza |
| **Número gratuito (1-8XX)** | ~3 msg/seg | $10-30/mes | Volumen medio, soporte B2C |
| **10DLC (número largo normal)** | 1-250 msg/seg | $2-10/mes | PyME, conversacional, transaccional |

Regla práctica: lista <10K = 10DLC; 10K-100K = gratuito; 100K+ = código corto.

## Principios básicos

### 1. Cada envío cuesta de verdad

- El SMS no es gratis: $0.0075-0.04 por envío más cargos del operador. Un envío a 100K personas cuesta $750-4,000. Eso obliga a la relevancia: no se puede "bombardear". Segmenta fuerte.

### 2. El opt-in es tu activo más valioso

- La tasa de opt-in de email → SMS suele ser 5-25%. Una lista de SMS de 10K personas de calidad vale más que una de 100K de mala calidad. Optimiza la calidad del opt-in, no el volumen.

### 3. Cada mensaje debe justificarse

- El destinatario te dio su número de teléfono. Cada envío debe pasar la prueba: "¿me alegraría recibir este mensaje?". Si no, no lo mandes.

### 4. Brevedad y claridad

- **160 caracteres GSM-7 = 1 segmento SMS**. 161+ caracteres = 2 segmentos (pagas 2). Los emojis fuerzan codificación UCS-2 (**70 caracteres por segmento**). Planea el conteo de segmentos.

### 5. Un CTA, un enlace

- Enlaces cortos obligatorios (dominio corto propio o de la plataforma). Parámetros UTM en cada enlace.

### 6. Identidad del remitente en cada envío

- "De [Marca]:" al inicio de cada mensaje. El destinatario no ve la dirección del remitente: la necesita dentro del texto.

## Tipos de secuencia SMS

### Bienvenida / confirmación de opt-in (inmediato)

- Envío 1 (inmediato): confirmación + recompensa. `De [Marca]: ¡Gracias por unirte! Tu 10% de descuento: CODIGO10. Úsalo aquí: [enlace corto]. Responde BAJA para cancelar.`
- Envío 2 (24 h después, opcional): recordatorio + productos destacados.

### Carrito abandonado (el flujo de mayor ROI en e-commerce)

- Envío 1 (30 min después): "¿Olvidaste algo? Tu carrito sigue aquí: [enlace]".
- Envío 2 (4 h después): urgencia suave + prueba social.
- Envío 3 (24 h después, opcional): descuento (solo si el margen lo permite).
- **No pongas descuento en el primer mensaje**: enseñas a los clientes a abandonar. Resérvalo para el 2.º o 3.er envío. Detén la secuencia al comprar, al darse de baja o a las 48 h.

### Abandono de navegación

- Envío 1 (1 h después): producto + "¿Lo sigues pensando?" + enlace.

### Post-compra

- Envío 1 (inmediato): confirmación de pedido + fecha estimada de entrega (transaccional).
- Envío 2 (2 días después de la entrega): "¿Qué te pareció [producto]?" + pedir reseña + venta cruzada.

### Recuperación (clientes inactivos)

- Envío 1 (60-90 días tras la última compra): "Te extrañamos" + selección curada.
- Envío 2 (14 días después): oferta con descuento.
- Envío 3 (final, 14 días después): aviso de baja + última oportunidad.

### Promocionales / campañas

- Ventas flash, lanzamientos, fechas clave. Máximo 1-2 envíos por campaña.
- Coordina con el calendario de email para no golpear dos veces el mismo día.

### Transaccionales (categoría aparte)

- Actualizaciones de pedido, envío, entrega, códigos de autenticación, alertas de cuenta.
- Suelen estar permitidos sin consentimiento de marketing separado si derivan de una transacción que el usuario inició. En EE. UU. igual requieren registro A2P 10DLC.

## Reglas de redacción de SMS

### Estructura

1. **Identidad del remitente** ("De [Marca]:") — obligatoria.
2. **Gancho** — las primeras 5 palabras deciden si siguen leyendo.
3. **Valor** — qué gana, en concreto.
4. **CTA + enlace corto** — una sola acción, una sola URL.
5. **Pie de cumplimiento** — "Responde BAJA para cancelar" (obligatorio en la confirmación de opt-in y al menos cada trimestre; recomendado en cada mensaje promocional).

### Longitud

- **160 caracteres (GSM-7)** = 1 segmento. Apunta aquí.
- **70 caracteres (UCS-2)** si usas emojis, acentos o comillas tipográficas: pagas más segmentos.
- **161-306 caracteres** = 2 segmentos. Aceptable para mensajes más ricos, pero pagas el doble.
- **MMS** (imagen + hasta 1,600 caracteres) = 3-5x el costo del SMS. Úsalo solo en momentos de alto impacto.

### Voz

- Conversacional, no corporativa. El SMS se siente personal: escribe como si le escribieras a un amigo.
- Sin asunto, sin formato, sin lenguaje de marketing. Emojis con moderación (uno por mensaje, según el caso). MAYÚSCULAS = gritar; evítalas salvo en códigos ("Usa CODIGO10").

### Personalización

- Nombre si lo tienes (mejora el CTR ~20%), producto o categoría vista, ofertas por ubicación.
- No finjas intimidad ("¡Hola amigo!"): sale mal.

## Medición

### Métricas clave

| Métrica | Qué dice | Rango sano (e-commerce) |
|---------|----------|-------------------------|
| Tasa de opt-in | Salud del inicio del embudo | 5-25% de suscriptores de email |
| CTR | Relevancia del mensaje | 8-15% (vs ~3% email) |
| Conversión por envío | Impacto en ingresos | 1-5% por envío promocional |
| Ingreso por envío | Economía del canal | $0.20-2.00 |
| Tasa de baja por envío | Fatiga de la audiencia | <2% por envío, <0,5% en promocionales |
| Costo por envío | Disciplina de costo | $0.0075-0.04 |

### Qué medir

- UTM en cada enlace: `utm_source=sms&utm_medium=sms&utm_campaign=[nombre-campaña]`.
- Atribución: sesiones y ventas atribuidas a SMS, conversiones asistidas.
- LTV: suscriptores de SMS vs solo email (típicamente 1,5-3x más LTV).

### Qué probar con A/B

- Hora de envío (tarde vs noche, hora local).
- Longitud (SMS corto vs MMS con imagen).
- Monto del descuento y momento (inmediato vs diferido).
- Personalización (con nombre vs sin nombre).
- Texto del CTA ("Compra ahora" vs "Míralo" vs "Última oportunidad").

## Formato de salida

Cuando te pidan un plan de SMS, entrega:

1. **Revisión de cumplimiento**: ¿el opt-in es válido? ¿Qué falta antes de enviar? Señala los bloqueadores primero.
2. **Estrategia**: qué flujos construir primero, ordenados por ROI para su modelo de negocio.
3. **Diseño de secuencias**: por cada flujo prioritario, disparador, demora, texto con conteo de caracteres, CTA y segmentación.
4. **Recomendación de plataforma**: según su stack, tamaño de lista y complejidad — y su costo. Advierte que Muse no envía SMS: la plataforma se contrata aparte con aprobación de Odismar.
5. **Plan de medición**: KPIs, referencias y cola de pruebas A/B.
6. **Pie de cumplimiento**: avisos obligatorios y plantillas de respuesta STOP/HELP.

Sé específico: no digas "manda un SMS en el momento adecuado"; di "manda a los 30 min de abandonar el carrito, 4 h después si no compró y 24 h después con descuento".

## Errores comunes

1. Saltarse el registro A2P 10DLC (EE. UU.): los mensajes se filtran. Regístrate primero, manda después.
2. Tratar el SMS como email: promociones diarias. Las bajas se disparan y la lista muere.
3. Descuento en el primer mensaje de carrito abandonado: enseña a abandonar siempre.
4. Remitente genérico: el destinatario necesita el nombre de la marca en el mensaje.
5. Olvidar el horario silencioso: mandar a las 6 de la mañana genera bajas y quejas.
6. No gestionar STOP/HELP: innegociable.
7. Emojis en todas partes: fuerzan UCS-2, reducen el segmento a la mitad y duplican el costo.
8. No medir conversiones: sin atribución no se justifica el ROI del canal.
9. Enviar en ráfaga sin límite: los operadores lo marcan como spam. Usa el throttling de la plataforma.
10. Mandar sin consentimiento: en México viola la LFPDPPP y las reglas de PROFECO; en EE. UU. es demanda segura.

## Aplicación al proyecto de Odismar

- **Tatuaje (1 a 1, no masivo)**: lo realista hoy es WhatsApp o Messenger individual — confirmar cita, enviar cuidados post-tatuaje, avisar que el diseño está listo. Nunca mandes promociones masivas por WhatsApp: es spam y bloquean la cuenta.
- **Guías de Gumroad**: un flujo SMS futuro podría avisar al comprador que su guía está lista y recordarle el descuento de la siguiente guía. Pero hoy no hay lista de teléfonos ni plataforma de SMS: primero habría que captar el opt-in (con su aviso legal) y contratar el envío.
- **El Peso Rinde Más**: el canal principal es el contenido en Facebook, Instagram y YouTube. El SMS solo tendría sentido mucho después, con una lista de suscriptores que lo pidan expresamente.

Adaptado de la skill 'sms' del repo marketingskills de Corey Haines (licencia MIT) — https://github.com/coreyhaines31/marketingskills
