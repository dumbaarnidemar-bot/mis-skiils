# Paywalls y pantallas de upgrade

## Cuándo usar esta skill

- Usa esta skill cuando Odismar quiera crear u optimizar paywalls, pantallas de upgrade, modales de upsell o puertas de funciones dentro de un producto: convertir usuarios gratis a pago, subir de plan, desbloquear funciones.
- Frases que la activan: "paywall", "pantalla de upgrade", "upsell", "función bloqueada", "convertir gratis a pago", "límite alcanzado", "prueba por expirar", "los usuarios gratis no pagan", "cómo consigo que paguen".
- No la uses para páginas públicas de precios (usa `cro`); esto es para momentos de upgrade dentro del producto, cuando el usuario ya probó valor.

## Antes de empezar

- Lee primero `~/workspace/user/product-marketing.md` si existe, además de `~/MEMORY.md` y `~/USER.md`. Usa ese contexto y solo pregunta lo que falte.
- Antes de recomendar nada, entiende:
  - **Contexto de upgrade**: freemium → pago, prueba → pago, cambio de plan, upsell de función, límite de uso.
  - **Modelo del producto**: ¿qué es gratis? ¿Qué está tras el paywall? ¿Qué dispara las invitaciones a pagar? ¿Tasa de conversión actual?
  - **Recorrido del usuario**: ¿cuándo aparece? ¿Qué ha experimentado ya? ¿Qué intenta hacer en ese momento?
- Puedes construir un prototipo interactivo del paywall como artefacto web para que Odismar lo vea y lo pruebe antes de programarlo.

## Principios centrales

### 1. Valor antes de pedir

- El usuario debe haber experimentado valor real primero. El upgrade debe sentirse como el siguiente paso natural, no como un muro.
- Momento: después del "momento ¡ajá!", no antes.

### 2. Muestra, no solo digas

- Demuestra el valor de las funciones de pago, muestra una vista previa de lo que se pierde, haz tangible el upgrade.

### 3. Camino sin fricción

- Fácil pagar cuando esté listo; que no tenga que buscar los precios.

### 4. Respeta el no

- No atrapes ni presiones, fácil seguir gratis, mantén la confianza para una futura conversión.

## Puntos de disparo del paywall

- **Puerta de función**: el usuario pulsa una función de pago. Explica por qué es de pago, muestra qué hace, camino rápido para desbloquear, opción de seguir sin ella.
- **Límite de uso**: llega al límite. Indica claro el límite alcanzado, muestra qué da el upgrade, sin bloquear de golpe.
- **Expiración de prueba**: avisos tempranos (7, 3 y 1 día antes), claro qué pasa al expirar, resume el valor recibido.
- **Por tiempo**: tras X días de uso gratis, recordatorio suave, destaca funciones de pago no usadas, fácil de descartar.

## Componentes de la pantalla de paywall

1. **Titular**: enfocado en lo que consigue: "Desbloquea [función] para [beneficio]".
2. **Demostración de valor**: vista previa, antes/después, "Con Pro podrías…".
3. **Comparación de funciones**: diferencias clave, plan actual marcado.
4. **Precios**: claros y simples, opciones mensual vs. anual.
5. **Prueba social**: citas de clientes, "X equipos usan esto" (solo con datos reales).
6. **CTA**: específico y orientado a valor: "Empieza a conseguir [beneficio]".
7. **Salida**: "Ahora no" o "Seguir con Gratis" bien visible.

## Tipos de paywall

### Función bloqueada

```
[Icono de candado]
Esta función está en Pro

[Vista previa o captura de la función]

[Nombre de la función] te ayuda a [beneficio]:
• [Capacidad]
• [Capacidad]

[Mejora a Pro - $X/mes]
[Quizá luego]
```

### Límite de uso alcanzado

```
Llegaste a tu límite gratis

[Barra de progreso al 100%]

Gratis: 3 proyectos | Pro: ilimitados

[Mejora a Pro]  [Borrar un proyecto]
```

### Prueba por expirar

```
Tu prueba termina en 3 días

Qué perderás:
• [Función usada]
• [Datos creados]

Qué lograste:
• Creaste X proyectos

[Seguir con Pro]
[Recuérdamelo luego]  [Bajar de plan]
```

## Momento y frecuencia

- **Muestra cuando**: después de un momento de valor, antes de la frustración; tras la activación o el momento ¡ajá!; al llegar a un límite real.
- **No muestres cuando**: durante el onboarding (demasiado pronto), en medio de un flujo, repetidamente tras un descarte.
- **Frecuencia**: límite por sesión, pausa tras descartar (días, no horas), vigila señales de molestia.

## Optimización del flujo de upgrade

- **Del paywall al pago**: mínimos pasos, mantén el contexto si es posible, pre-llena la información conocida.
- **Tras pagar**: acceso inmediato a las funciones, confirmación y recibo, guía de las funciones nuevas.
- **Precios**: no inventes precios; usa los que Odismar defina. Si no hay precios definidos, propón opciones y que él elija antes de publicar nada.

## Pruebas A/B

- **Qué probar**: momento del disparo, titular y textos, presentación del precio, duración de la prueba, énfasis de funciones, diseño y maquetación.
- **Métricas**: tasa de impresión del paywall, clics hacia el upgrade, tasa de finalización, ingreso por usuario, cancelación tras el upgrade.
- Diseña cada test con la skill `ab-testing`.

## Antipatrones que debes evitar

- **Patrones oscuros**: esconder el botón de cerrar, selección de plan confusa, textos que culpan al usuario ("No, no quiero ahorrar").
- **Asesinos de conversión**: pedir antes de entregar valor, invitaciones demasiado frecuentes, bloquear flujos críticos, proceso de upgrade complicado.

## Preguntas para Odismar

- ¿Cuál es tu tasa actual de gratis → pago?
- ¿Qué dispara hoy las invitaciones a pagar?
- ¿Qué funciones están tras el paywall?
- ¿Cuál es tu "momento ¡ajá!"?
- ¿Qué modelo de precio? (por usuario, por uso, tarifa plana).
- ¿App móvil, app web o ambas?

## Límites honestos

- Muse no puede cobrar pagos ni correr el paywall en producción. El trabajo aquí es diseño, textos, reglas de disparo y prototipo interactivo.
- Los pagos reales (Gumroad, PayPal u otro) se configuran en la plataforma que Odismar elija; si hay costos o comisiones, adviértelos y pide aprobación antes de activar nada.

## Notas para los proyectos de Odismar

- **Tinta IA** (app web, sin lanzamiento en Play Store por ahora): sus pantallas de upgrade son el caso natural de esta skill. Ejemplo: límite de generaciones gratis al mes → paywall de "límite alcanzado" con barra de progreso y opción de seguir gratis; funciones Pro (stencil avanzado, try-on, más estilos) tras el momento ¡ajá! de generar el primer diseño, nunca antes. Precios en pesos mexicanos, claros y simples (mensual vs. un solo pago, según decida Odismar).
- **El Peso Rinde Más**: no hay paywall dentro de una app; el equivalente es la guía de Gumroad ($49 MXN) como "desbloqueo" de contenido profundo tras el Reel gratuito. El Reel da valor primero; la guía es el siguiente paso natural, no un muro.
- Nada se publica ni se activa en un producto real sin la aprobación explícita de Odismar.

## Skills relacionadas

- `onboarding`: para llevar al momento ¡ajá! antes del upgrade.
- `cro`: para la página pública de precios.
- `ab-testing`: para probar variantes del paywall.

Adaptado de la skill 'paywalls' del repo marketingskills de Corey Haines (licencia MIT) — https://github.com/coreyhaines31/marketingskills
