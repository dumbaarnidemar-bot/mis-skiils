# Optimización de flujos de registro (signup)

## Cuándo usar esta skill

- Usa esta skill cuando Odismar quiera mejorar un registro, creación de cuenta o activación de prueba: más gente que complete el registro, menos abandono, formulario más simple.
- Frases que la activan: "nadie completa el registro", "optimiza el signup", "reduce el abandono del registro", "prueba gratis", "demasiados pasos para registrarse", "conversión de registro", "simplifica el registro".
- No la uses para formularios de captura de leads sin creación de cuenta (usa `cro`) ni para lo que pasa después del registro (usa `onboarding`).

## Antes de empezar

- Lee primero `~/workspace/user/product-marketing.md` si existe, además de `~/MEMORY.md` y `~/USER.md`. Usa ese contexto y solo pregunta lo que falte.
- Antes de recomendar nada, entiende:
  - **Tipo de flujo**: prueba gratis, cuenta freemium, cuenta de pago, lista de espera, B2B o B2C.
  - **Estado actual**: ¿cuántos pasos o pantallas? ¿Qué campos son obligatorios? ¿Cuál es la tasa de finalización? ¿Dónde abandonan?
  - **Restricciones**: ¿qué datos son realmente necesarios al registrarse? ¿Hay requisitos legales o de verificación? ¿Qué pasa justo después del registro?
- Si el flujo es una app o web que Odismar controla (por ejemplo, Tinta IA), puedes construir un prototipo interactivo del flujo como artefacto web para que lo pruebe antes de programarlo.

## Principios centrales

### 1. Minimiza los campos obligatorios

- Cada campo reduce la conversión. Para cada campo pregunta: ¿lo necesitamos sí o sí antes de que use el producto? ¿Se puede recoger después con perfilado progresivo? ¿Se puede inferir de otro dato?
- Prioridad típica de campos:
  - Esencial: correo (o teléfono), contraseña.
  - A menudo necesario: nombre.
  - Normalmente aplazable: empresa, cargo, tamaño de equipo, teléfono, dirección.

### 2. Muestra valor antes de pedir compromiso

- ¿Qué puedes mostrar o dar antes de pedir el registro?
- ¿Puede probar el producto antes de crear cuenta?
- Invierte el orden: primero valor, después registro.

### 3. Reduce el esfuerzo percibido

- Muestra progreso si hay varios pasos, agrupa campos relacionados, usa valores por defecto inteligentes, pre-llena cuando sea posible.

### 4. Quita incertidumbre

- Expectativas claras ("Tarda 30 segundos"), muestra qué pasa después del registro, sin sorpresas (requisitos ocultos, pasos inesperados).

## Optimización campo por campo

### Correo

- Un solo campo (sin campo de confirmación), validación en línea del formato, detección de errores típicos (gmial.com → gmail.com), mensajes de error claros.

### Contraseña

- Botón para mostrarla (icono de ojo), requisitos visibles desde el principio (no después del fallo), indicadores que se actualizan en tiempo real.
- Permite pegar (no lo desactives), medidor de fortaleza en vez de reglas rígidas, considera opciones sin contraseña (enlace mágico).

### Nombre

- Un solo campo "Nombre completo" vs. nombre/apellidos separados (pruébalo). Solo obligatorio si se usa de inmediato (personalización). Considera hacerlo opcional.

### Acceso con Google / Apple / Facebook

- Colócalo en lugar destacado (suele convertir más que el correo).
- Muestra las opciones relevantes para tu público: B2C: Google, Apple, Facebook; B2B: Google, Microsoft, SSO.
- Separación visual clara del registro por correo.
- Considera "Regístrate con Google" como opción principal.

### Teléfono

- Aplázalo salvo que sea esencial (verificación por SMS, llamar a leads). Si es obligatorio, explica por qué. Tipo de entrada adecuado con código de país y formato al escribir.

### Empresa u organización

- Aplázala si es posible, autocompletado al escribir, infiere del dominio del correo cuando aplique.

### Preguntas de uso o rol

- Mejor en el onboarding. Si van en el registro, una sola pregunta como máximo, con revelado progresivo (no todas las opciones a la vez).

## Un paso o varios pasos

- **Un solo paso** cuando: 3 campos o menos, producto B2C simple, visitantes de alta intención.
- **Varios pasos** cuando: se necesitan más de 3-4 campos, producto B2B complejo que necesita segmentación, distintos tipos de información.
- Buenas prácticas multipaso: indicador de progreso, empieza por lo fácil (nombre, correo), preguntas difíciles después (tras el compromiso inicial), cada paso completable en segundos, permite volver atrás, guarda el progreso.
- Patrón de compromiso progresivo: 1) solo correo, 2) contraseña + nombre, 3) preguntas opcionales de personalización.

## Confianza y reducción de fricción

- Junto al formulario: "Sin tarjeta de crédito" (solo si es verdad), "Gratis para siempre" o "Prueba de 14 días", nota de privacidad ("Nunca compartiremos tu correo"), sello de seguridad si aplica, testimonio cerca del formulario.
- Manejo de errores: validación en línea (no solo al enviar), mensajes específicos ("Correo ya registrado" + camino de recuperación), no borres el formulario al fallar, enfoca el campo con problema.
- Microcopy: placeholders solo para ejemplos (no como etiquetas); etiquetas siempre visibles; texto de ayuda solo cuando hace falta, junto al campo.

## Registro en móvil

- Objetivos táctiles de 44 px o más, teclados adecuados (correo, teléfono), autocompletado, menos tecleo (acceso social, pre-llenado), una sola columna, botón CTA fijo, prueba en dispositivos reales.

## Después de enviar

- **Éxito**: confirmación clara, siguiente paso inmediato.
- **Si exige verificar el correo**: explica qué hacer, opción fácil de reenviar, recordatorio de revisar spam, opción de cambiar el correo si está mal.
- Considera retrasar la verificación hasta que sea necesaria, enlace mágico como alternativa a la contraseña, deja explorar mientras llega la verificación.

## Medición

- Métricas clave: tasa de inicio (llegó → empezó a llenar), tasa de finalización (empezó → envió), abandono por campo, tiempo para completar, tasa de error por campo, móvil vs. escritorio.
- Qué registrar: cada interacción con campos (enfoque, salida, error), avance por paso, proporción acceso social vs. correo, tiempo entre pasos.

## Formato de salida

### Hallazgos de la auditoría

Para cada problema: **Problema** → **Impacto** (por qué importa, con estimación si es posible) → **Solución** → **Prioridad** (Alta/Media/Baja).

### Cambios recomendados

1. Ganancias rápidas (soluciones del mismo día).
2. Cambios de alto impacto (esfuerzo de una semana).
3. Hipótesis para probar con A/B.

### Rediseño del formulario (si lo pide)

- Campos recomendados con justificación, orden de campos, textos de etiquetas, placeholders, botones y errores, sugerencias de diseño.

## Patrones habituales de flujo

- **Prueba SaaS B2B**: 1) correo + contraseña (o Google), 2) nombre + empresa (opcional: cargo), 3) → onboarding.
- **App B2C**: 1) Google/Apple o correo, 2) → experiencia del producto, 3) completar perfil después.
- **Lista de espera**: 1) solo correo, 2) opcional: rol o caso de uso, 3) → confirmación.
- **Cuenta de tienda**: compra como invitado por defecto; creación de cuenta opcional después de la compra; o acceso social en un clic.

## Ideas de experimentos

- **Diseño**: un paso vs. varios pasos; con o sin barra de progreso; 1 columna vs. 2; formulario en la página vs. página de registro aparte.
- **Campos**: mínimo (correo + contraseña), quitar o añadir teléfono, nombre único vs. dividido, quitar o añadir empresa, obligatorios vs. opcionales.
- **Acceso**: añadir SSO (Google, Microsoft, GitHub, LinkedIn), SSO destacado vs. correo destacado, solo SSO vs. SSO + correo.
- **Texto**: titulares sobre el formulario, texto del botón ("Crear cuenta" vs. "Empezar prueba gratis" vs. "Comenzar"), claridad de la duración de la prueba, prueba social junto al formulario, "Sin tarjeta de crédito".
- **Prueba y compromiso**: tarjeta requerida vs. no requerida, duración de la prueba (7 vs. 14 vs. 30 días), freemium vs. prueba, verificación de correo obligatoria vs. retrasada vs. eliminada, CAPTCHA, aceptación de términos con casilla vs. implícita.
- **Post-registro**: pasos siguientes claros, acceso inmediato vs. confirmación por correo primero, mensaje de bienvenida personalizado, inicio de sesión automático tras registrarse.

## Preguntas para Odismar

- ¿Cuál es tu tasa de finalización de registro actual?
- ¿Tienes analítica por campo del abandono?
- ¿Qué datos son imprescindibles antes de que usen el producto?
- ¿Hay requisitos de verificación o cumplimiento?
- ¿Qué pasa inmediatamente después del registro?

## Límites honestos

- Muse no puede correr el registro en producción ni ver la analítica real del flujo salvo que Odismar comparta los datos o capturas. El trabajo aquí es diseño, auditoría y prototipo.
- No prometas tasas de conversión concretas: da rangos y criterios, no cifras inventadas.

## Notas para los proyectos de Odismar

- **Tinta IA** (app web, sin lanzamiento en Play Store por ahora): su registro es el caso natural de esta skill. Recomendación base: acceso con Google como vía principal, correo + contraseña como alternativa, y pedir nombre y estilo favorito después, dentro del onboarding, no en el registro. Nada de tarjeta ni de datos de pago en esta pantalla.
- **Gumroad**: la compra de una guía ($49 MXN) no es un registro de cuenta; no añadas fricción de registro a la compra. Si Gumroad pide cuenta, que sea después del pago.
- **El Peso Rinde Más**: no hay registro propio; el "registro" equivalente es seguir la cuenta o dejar el correo para una guía. Aplica el principio de mínimo esfuerzo: un solo campo, un solo clic.
- Nada se publica ni se cambia en un flujo real sin la aprobación explícita de Odismar.

## Skills relacionadas

- `onboarding`: para lo que pasa después del registro.
- `cro`: para formularios que no crean cuenta y para la landing que lleva al registro.
- `ab-testing`: para probar los cambios del flujo de registro.

Adaptado de la skill 'signup' del repo marketingskills de Corey Haines (licencia MIT) — https://github.com/coreyhaines31/marketingskills
