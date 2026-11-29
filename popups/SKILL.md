# Popups, modales y banners para conversión

## Cuándo usar esta skill

- Usa esta skill cuando Odismar quiera crear u optimizar popups, modales, overlays, slide-ins o banners para convertir: captar correos, ofrecer una guía, anunciar algo, recuperar a quien se va.
- Frases que la activan: "popup", "modal", "exit intent", "banner", "captar correos con un popup", "barra de anuncio", "overlay", "slide-in", "que aparezca al salir".
- No la uses para formularios fuera de popups (usa `cro`) ni para la conversión general de la página (usa `cro`).

## Antes de empezar

- Lee primero `~/workspace/user/product-marketing.md` si existe, además de `~/MEMORY.md` y `~/USER.md`. Usa ese contexto y solo pregunta lo que falte.
- Antes de recomendar nada, entiende:
  - **Propósito del popup**: captar correos, entregar un lead magnet (guía gratis), descuento o promoción, anuncio, recuperar salida, promocionar una función, encuesta.
  - **Estado actual**: ¿rendimiento del popup actual? ¿Qué disparadores usa? ¿Quejas de usuarios? ¿Experiencia en móvil?
  - **Tráfico**: fuentes (pago, orgánico, directo), nuevos vs. recurrentes, tipos de página donde aparece.
- Puedes construir un prototipo interactivo del popup como artefacto web para que Odismar lo vea y lo pruebe antes de ponerlo en un sitio real.

## Principios centrales

### 1. El momento lo es todo

- Demasiado pronto = interrupción molesta; demasiado tarde = oportunidad perdida; momento justo = oferta útil cuando se necesita.

### 2. El valor debe ser obvio

- Beneficio claro e inmediato, relevante para el contexto de la página, que valga la interrupción.

### 3. Respeta al usuario

- Fácil de descartar, sin trampas ni engaños, recuerda sus preferencias, no arruines la experiencia.

## Estrategias de disparo

- **Por tiempo**: no recomendado "a los 5 segundos"; mejor "a los 30-60 segundos" (interacción ya demostrada). Mejor para visitantes generales.
- **Por scroll**: típico 25-50% de profundidad; indica interés en el contenido. Mejor para artículos y contenido largo. Ejemplo: "Vas por la mitad: recibe más como esto".
- **Intención de salida (exit intent)**: detecta el cursor yéndose a cerrar o salir; última oportunidad de captar valor. Mejor para tienda y captación. En móvil no funciona: usa botón atrás o scroll hacia arriba.
- **Por clic**: el usuario lo inicia (clic en botón o enlace); cero molestia. Mejor para lead magnets, contenido con acceso, demos. Ejemplo: "Descargar PDF" → popup con el formulario.
- **Por páginas visitadas o sesión**: tras X páginas; indica investigación o comparación. Ejemplo: "¿Estás comparando? Aquí tienes un resumen…".
- **Por comportamiento**: abandono de carrito, visitantes de la página de precios, visitas repetidas. Mejor para segmentos de alta intención.

## Tipos de popup

### Captura de correo

- Propuesta de valor clara (no solo "Suscríbete"), beneficio específico de suscribirse, un solo campo (correo), considera un incentivo (descuento, contenido).
- Estructura de texto: titular con beneficio o gancho de curiosidad; subtítulo con qué recibe y con qué frecuencia; CTA con acción específica ("Recibe consejos semanales").

### Lead magnet

- Muestra lo que recibe (portada, vista previa), promesa específica y tangible, campos mínimos (correo, quizá nombre), expectativa de entrega inmediata.

### Descuento o promoción

- Descuento claro (10%, $20, envío gratis), fecha límite que crea urgencia, un solo uso por visitante, código fácil de aplicar.

### Intención de salida

- Reconoce que se va, oferta distinta a la del popup de entrada, responde objeciones comunes, una última razón convincente para quedarse.
- Formatos: "¡Espera! Antes de irte…", "¿Olvidaste algo?", "10% en tu primer pedido", "¿Preguntas? Escríbenos".

### Banner de anuncio

- Arriba de la página (fijo o estático), un solo mensaje claro, descartable, enlace a más información, con límite de tiempo (no lo dejes para siempre).

### Slide-in

- Entra desde una esquina o desde abajo, no bloquea el contenido, fácil de descartar o minimizar, bueno para chat, soporte o CTA secundarios.

## Buenas prácticas de diseño

- **Jerarquía visual**: 1) titular (lo más grande, lo primero que se ve), 2) valor u oferta (beneficio claro), 3) formulario o CTA (acción obvia), 4) opción de cerrar (fácil de encontrar).
- **Tamaño**: escritorio 400-600 px de ancho típico, sin cubrir toda la pantalla; móvil: ancho completo abajo o centrado, no a pantalla completa; deja espacio para cerrar (X visible, clic fuera).
- **Botón de cierre**: siempre visible (arriba a la derecha por convención); quien no encuentra cómo cerrar, abandona la página. Lo bastante grande para tocar en móvil; enlace de texto "No, gracias" como alternativa; clic fuera para cerrar.
- **Móvil**: no hay exit intent (usa alternativas); los overlays a pantalla completa se sienten agresivos; los slide-ups desde abajo funcionan bien; objetivos táctiles grandes; gestos de descarte fáciles.
- **Imágenes**: imagen del producto o vista previa; rostro si es relevante (aumenta confianza); mínima para no ralentizar; opcional: el texto solo puede bastar.

## Fórmulas de texto

- **Titulares**: beneficio ("Consigue [resultado] en [plazo]"), pregunta ("¿Quieres [resultado]?"), orden ("No te pierdas [cosa]"), prueba social ("Únete a [X] personas que…", solo con cifras reales), curiosidad ("Lo único que [público] siempre hace mal con [tema]").
- **Subtítulos**: amplía la promesa, responde una objeción ("Sin spam, nunca"), fija expectativas ("Consejos semanales en 5 min").
- **Botones CTA**: primera persona funciona ("Quiero mi descuento" vs. "Obtén tu descuento"); específico sobre genérico ("Envíame la guía" vs. "Enviar"); orientado a valor ("Reclamar mi 10%" vs. "Suscribirse").
- **Opciones de rechazo**: educadas, sin culpa: "No, gracias", "Quizá luego", "No me interesa". Evita manipulación ("No, no quiero ahorrar dinero").

## Frecuencia y reglas

- **Límite de frecuencia**: máximo una vez por sesión; recuerda descartes (cookie o almacenamiento local); 7-30 días antes de mostrarlo de nuevo; respeta la decisión del usuario.
- **Segmentación**: nuevos vs. recurrentes (necesidades distintas), por fuente de tráfico (coincide con el mensaje del anuncio), por tipo de página (oferta según contexto), excluye a quienes ya convirtieron y a quienes descartaron hace poco.
- **Reglas de página**: excluye checkout y flujos de conversión; distingue blog vs. páginas de producto; adapta la oferta al contexto de la página.

## Cumplimiento y accesibilidad

- **Privacidad**: lenguaje de consentimiento claro, enlace a la política de privacidad, no pre-marques aceptaciones, respeta bajas y preferencias. En México, la LFPDPPP exige avisar qué datos recoges y para qué.
- **Accesibilidad**: navegable por teclado (Tab, Enter, Esc), foco atrapado mientras está abierto, compatible con lector de pantalla, contraste suficiente, no dependas solo del color.
- **Google**: los intersticiales intrusivos dañan el SEO, sobre todo en móvil. Permitidos: avisos de cookies, verificación de edad, banners razonables. Evita: pantalla completa antes del contenido en móvil.

## Medición

- **Métricas clave**: tasa de impresión (visitantes que ven el popup), tasa de conversión (impresiones → envíos), tasa de cierre (cuántos descartan de inmediato), tasa de interacción, tiempo hasta el cierre.
- **Qué registrar**: vistas del popup, enfoque en el formulario, intentos de envío, envíos exitosos, clics en cerrar, clics fuera, tecla Escape.
- **Referencias típicas**: popup de correo 2-5% de conversión; exit intent 3-10%; por clic más alto (10% o más, público autoseleccionado). Son rangos de referencia, no promesas.

## Formato de salida

### Diseño del popup

- **Tipo**, **disparador** (cuándo aparece), **segmentación** (a quién), **frecuencia**, **textos** (titular, subtítulo, CTA, rechazo), **notas de diseño** (maquetación, imágenes, móvil).

### Estrategia con varios popups

- Popup 1, 2… con propósito, disparador y público cada uno, más reglas para que no se solapen.

### Hipótesis para probar

- Ideas de A/B con resultado esperado; diseña el test con la skill `ab-testing`.

## Estrategias habituales

- **Tienda**: 1) entrada o scroll: descuento de primera compra; 2) exit intent: descuento mayor o recordatorio; 3) abandono de carrito: completa tu pedido.
- **SaaS B2B**: 1) por clic: demo o lead magnet; 2) scroll: newsletter o blog; 3) exit intent: recordatorio de prueba u oferta de contenido.
- **Contenido y medios**: 1) scroll: newsletter tras interactuar; 2) páginas visitadas: suscripción tras varias visitas; 3) exit intent: no te pierdas el próximo contenido.
- **Captación de leads**: 1) con retraso: lista general; 2) por clic: lead magnets específicos; 3) exit intent: último intento de captura.

## Ideas de experimentos

- **Formato y posición**: modal centrado vs. slide-in de esquina; pantalla completa vs. modal pequeño; barra inferior vs. popup de esquina; banner superior vs. bajo el encabezado; barra fija vs. estática; con o sin temporizador de cuenta atrás.
- **Disparadores**: exit intent vs. 30 s vs. 50% de scroll; retraso óptimo (10 s vs. 30 s vs. 60 s); profundidad de scroll (25% vs. 50% vs. 75%); páginas visitadas antes de mostrar.
- **Mensaje**: titular llamativo vs. informativo; urgencia vs. valor; longitud del titular; texto del CTA; color del botón; CTA principal + secundario vs. uno solo; texto de rechazo amable vs. neutro; con o sin imágenes; vista previa del producto vs. imagen genérica; prueba social dentro del popup.
- **Personalización**: contenido dinámico por datos del visitante, por sector, por páginas visitadas, perfilado progresivo (pedir más con el tiempo), nuevos vs. recurrentes, por fuente de tráfico, por nivel de interacción.
- **Frecuencia**: una vez por sesión vs. una vez por semana; periodo de espera tras descartar; ofertas escalonadas en visitas sucesivas.

## Preguntas para Odismar

- ¿Cuál es el objetivo principal de este popup?
- ¿Qué rendimiento tiene tu popup actual (si hay uno)?
- ¿Qué fuentes de tráfico quieres optimizar?
- ¿Qué incentivo puedes ofrecer?
- ¿Hay requisitos de cumplimiento (privacidad, etc.)?
- ¿Qué parte del tráfico es móvil vs. escritorio?

## Límites honestos

- Muse no puede instalar ni correr el popup en un sitio que Odismar no controla, ni medir su rendimiento real. El trabajo aquí es diseño, textos, reglas y prototipo interactivo como artefacto web.
- Los rangos de conversión citados son referencias del sector, no garantías para su caso.

## Notas para los proyectos de Odismar

- **El Peso Rinde Más**: el caso natural es un popup de captura de correo en la página de una guía de Gumroad o en una landing: oferta de una mini-guía gratis a cambio del correo, disparado por scroll (50%) o por clic en "Descargar gratis". Un solo campo, sin trampas, y nunca en medio de un video ni bloqueando la compra.
- **Tinta IA y herrería**: evita popups agresivos dentro de la app o en una página de cotización; ahí funciona mejor un banner discreto o un CTA por clic ("Pide tu cotización por WhatsApp").
- Nada se publica ni se activa en un sitio real sin la aprobación explícita de Odismar.

## Skills relacionadas

- `cro`: para optimizar el formulario dentro del popup y la página que lo rodea.
- `ab-testing`: para probar variantes del popup.
- `signup`: si el popup lleva a crear una cuenta.

Adaptado de la skill 'popups' del repo marketingskills de Corey Haines (licencia MIT) — https://github.com/coreyhaines31/marketingskills
