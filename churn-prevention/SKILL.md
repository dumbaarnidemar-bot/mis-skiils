# Prevención de cancelaciones (churn)

## Cuándo usar esta skill

- Odismar (o tú, al planear por él) quiere reducir cancelaciones, crear un flujo de cancelación, ofrecer rescates o recuperar pagos fallidos: "churn", "se están cancelando", "flujo de cancelación", "oferta de rescate", "recuperar pagos fallidos", "retención", "encuesta de salida", "pausar suscripción", "cómo retener clientes".
- Quiere identificar señales de riesgo antes de que el cliente cancele.
- Para secuencias de correo de win-back tras la cancelación, usa la skill de emails.

## Antes de empezar

- Lee `~/workspace/user/product-marketing.md` (si existe), `~/MEMORY.md` y `~/USER.md` antes de preguntar nada. Usa ese contexto y pregunta solo lo que falte.
- Reúne (pregunta solo si no lo sabes):
  - Tasa de cancelación mensual (voluntaria vs. involuntaria, si se conoce), suscriptores activos, ingreso medio por cliente.
  - ¿Existe hoy un flujo de cancelación o la cancelación es instantánea?
  - Proveedor de cobro (Stripe, PayPal, Gumroad, otro), intervalos mensual o anual, ¿se puede pausar o bajar de plan?
  - ¿Se mide el uso por usuario? ¿Hay datos de motivos de cancelación? ¿Cuál es la métrica de activación?
  - Restricciones: ¿B2B o B2C? ¿La cancelación fácil es obligatoria por ley? ¿Tono de marca para la despedida?

## Los dos tipos de churn

| Tipo | Causa | Solución |
|------|-------|----------|
| **Voluntario** | El cliente decide cancelar | Flujos de cancelación, ofertas de rescate, encuestas de salida |
| **Involuntario** | El pago falla | Correos de cobro (dunning), reintentos inteligentes, actualización de tarjeta |

El churn voluntario suele ser el 50-70% del total. El involuntario es el 30-50%, pero suele ser el más fácil de corregir.

Esta skill cubre tres modos: (1) construir un flujo de cancelación, (2) optimizar un flujo existente, (3) montar recuperación de pagos fallidos.

## Diseño del flujo de cancelación

### Estructura

```
Detonante → Encuesta → Oferta dinámica → Confirmación → Post-cancelación
```

1. **Detonante:** el cliente hace clic en "Cancelar suscripción".
2. **Encuesta de salida:** pregunta por qué cancela; eso determina qué oferta de rescate mostrar.
3. **Oferta de rescate dinámica:** oferta dirigida según el motivo.
4. **Confirmación:** si sigue queriendo cancelar, confírmalo claro, con el mensaje de fin del periodo de facturación.
5. **Post-cancelación:** fija expectativas, ofrece reactivación fácil y activa la secuencia de win-back.

### Encuesta de salida

| Motivo | Qué indica |
|--------|------------|
| Demasiado caro | Sensibilidad al precio; puede responder a descuento o baja de plan |
| No lo uso suficiente | Baja participación; puede responder a pausa o ayuda |
| Falta una función | Brecha de producto; muestra la hoja de ruta o un atajo |
| Cambio a la competencia | Presión competitiva; entiende qué ofrecen |
| Problemas técnicos | Calidad del producto; escala a soporte |
| Temporal / estacional | Patrón de uso; ofrece pausa |
| Negocio cerrado o cambió | Inevitable; aprende y despídete con elegancia |
| Otro | Campo de texto libre |

**Buenas prácticas:** una sola pregunta, selección única con texto libre opcional; 5-8 opciones como máximo; las más comunes primero; no suenes a chantaje ("Ayúdanos a mejorar" funciona mejor que "¿Por qué te vas?").

### Ofertas de rescate según el motivo

| Motivo de cancelación | Oferta principal | Oferta alternativa |
|---------------|---------------|----------------|
| Demasiado caro | Descuento 20-30% por 2-3 meses | Baja a un plan menor |
| No lo uso suficiente | Pausa 1-3 meses | Sesión de ayuda gratuita |
| Falta una función | Vista previa de la hoja de ruta | Guía de atajo |
| Cambio a la competencia | Comparación + descuento | Sesión de comentarios |
| Problemas técnicos | Escalar a soporte de inmediato | Crédito + arreglo prioritario |
| Temporal / estacional | Pausa | Baja temporal de plan |
| Negocio cerrado | Sin oferta (respeta la situación) | — |

### Tipos de oferta de rescate

- **Descuento:** 20-30% por 2-3 meses es el punto ideal. Evita 50% o más (enseña a cancelar para conseguir ofertas). Limítalo en el tiempo y muestra el monto en dinero, no solo el porcentaje.
- **Pausa:** máximo 1-3 meses (las pausas más largas rara vez reactivan). El 60-80% de quienes pausan vuelven. Reactivación automática con aviso previo por correo; conserva sus datos.
- **Baja de plan:** ofrece un nivel menor en lugar de la cancelación total. Muestra qué conserva y qué pierde. Enmárcalo como "ajusta tu plan", no como "baja".
- **Desbloqueo de función:** desbloquea una función premium que no ha probado; funciona para "no le saco suficiente valor".
- **Contacto personal:** para cuentas de alto valor (el 10-20% superior por ingreso), deriva a una llamada o un correo personal del fundador.

### Patrones de interfaz

- Mantén visible la opción de "continuar cancelando" (sin patrones oscuros).
- Una oferta principal + una alternativa, no un muro de opciones.
- Muestra el ahorro en dinero concreto, no porcentajes abstractos.
- Usa el nombre y los datos del cliente cuando sea posible.
- Amigable con móvil (muchas cancelaciones ocurren en el móvil).

## Predicción de churn y retención proactiva

El mejor rescate ocurre antes de que el cliente haga clic en "Cancelar".

### Señales de riesgo

| Señal | Nivel de riesgo | Anticipación |
|-------|---------------|--------------|
| La frecuencia de uso cae 50% o más | Alto | 2-4 semanas antes |
| Deja de usar la función clave | Alto | 1-3 semanas antes |
| Tickets de soporte suben y luego paran | Alto | 1-2 semanas antes |
| La apertura de correos baja | Medio | 2-6 semanas antes |
| Visitas a la página de facturación suben | Alto | Días antes |
| Se eliminan asientos del equipo | Alto | 1-2 semanas antes |
| Se inicia una exportación de datos | Crítico | Días antes |
| NPS por debajo de 6 | Medio | 1-3 meses antes |

### Modelo de salud (0-100)

```
Salud = (frecuencia de uso × 0.30) + (uso de funciones × 0.25)
      + (sentimiento de soporte × 0.15) + (salud de facturación × 0.15)
      + (participación × 0.15)
```

| Puntaje | Estado | Acción |
|---------|--------|--------|
| 80-100 | Saludable | Oportunidades de venta adicional |
| 60-79 | Necesita atención | Contacto proactivo |
| 40-59 | En riesgo | Campaña de intervención |
| 0-39 | Crítico | Contacto personal |

### Intervenciones proactivas

| Detonante | Intervención |
|---------|--------------|
| Uso cae más de 50% por 2 semanas | Correo: "Notamos que no has usado [función]. ¿Necesitas ayuda?" |
| Se acerca al límite del plan | Sugerencia de subida (no un muro) |
| Sin uso por 14 días | Correo de reenganche con novedades |
| NPS detractor (0-6) | Seguimiento personal en 24 h |
| Ticket sin resolver más de 48 h | Escalación + actualización proactiva |
| Renovación anual en 30 días | Correo de resumen de valor + confirmación |

## Churn involuntario: recuperación de pagos

Los pagos fallidos causan el 30-50% del churn y son los más recuperables.

### La pila de cobro

```
Pre-cobro → Reintento inteligente → Correos de cobro → Periodo de gracia → Cancelación
```

### Pre-cobro (prevenir fallos)

- **Alertas de caducidad de tarjeta:** correo 30, 15 y 7 días antes de que caduque.
- **Método de pago de respaldo:** pide un segundo método al registrarse.
- **Actualizador de tarjetas:** los programas de Visa/Mastercard actualizan la tarjeta automáticamente (reducen los rechazos duros 30-50%).
- **Aviso previo al cobro:** correo 3-5 días antes del cargo en planes anuales.

### Lógica de reintento inteligente

| Tipo de rechazo | Ejemplos | Estrategia |
|-------------|----------|------------|
| Blando (temporal) | Fondos insuficientes, timeout | Reintenta 3-5 veces en 7-10 días |
| Duro (permanente) | Tarjeta robada, cuenta cerrada | No reintentes; pide una tarjeta nueva |
| Autenticación requerida | 3D Secure | Envía al cliente a actualizar el pago |

**Tiempos recomendados:** reintento 1 a las 24 h; 2 a los 3 días; 3 a los 5 días; 4 a los 7 días (con escalación de correo). Tras 4 reintentos: cancelación con ruta de reactivación.

### Secuencia de correos de cobro

| Correo | Momento | Tono | Contenido |
|--------|---------|------|-----------|
| 1 | Día 0 (fallo) | Alerta amable | "Tu pago no se procesó. Actualiza tu tarjeta." |
| 2 | Día 3 | Recordatorio útil | "Recordatorio rápido: actualiza tu pago para mantener el acceso." |
| 3 | Día 7 | Urgencia | "Tu cuenta se pausará en 3 días. Actualiza ahora." |
| 4 | Día 10 | Último aviso | "Última oportunidad de mantener tu cuenta activa." |

**Buenas prácticas:** enlace directo a la página de actualización de pago (sin inicio de sesión si es posible); muestra qué perderá; no culpes ("tu pago falló", no "no pagaste"); incluye contacto de soporte; el texto plano funciona mejor que el correo diseñado.

### Referencias de recuperación

| Métrica | Malo | Promedio | Bueno |
|--------|------|---------|-------|
| Recuperación de rechazos blandos | <40% | 50-60% | 70%+ |
| Recuperación de rechazos duros | <10% | 20-30% | 40%+ |
| Recuperación general de pagos | <30% | 40-50% | 60%+ |
| Prevención con pre-cobro | Ninguna | 10-15% | 20-30% |

Para el manual completo de cobro con configuración por proveedor, consulta `references/dunning-playbook.md`.

## Métricas

| Métrica | Fórmula | Objetivo |
|--------|---------|----------|
| Tasa de churn mensual | Clientes perdidos / clientes al inicio del mes | <5% B2C, <2% B2B |
| Churn de ingresos (neto) | (MRR perdido − MRR de expansión) / MRR inicial | Negativo (expansión neta) |
| Tasa de rescate del flujo | Rescatados / sesiones de cancelación | 25-35% |
| Aceptación de ofertas | Ofertas aceptadas / ofertas mostradas | 15-25% |
| Reactivación tras pausa | Reactivados / total en pausa | 60-80% |
| Recuperación de pagos | Recuperados / pagos fallidos | 50-60% |

### Análisis por cohortes

Segmenta el churn por canal de adquisición, tipo de plan, antigüedad (¿cuándo cancelan más: 30, 60, 90 días?), motivo de cancelación y tipo de oferta de rescate.

### Pruebas A/B del flujo

Prueba una variable a la vez: % de descuento (20% vs. 30%), duración de la pausa (1 vs. 3 meses), encuesta antes o después de la oferta, presentación (modal vs. página completa), tono del texto (empático vs. directo).

## Errores comunes

- **No tener flujo de cancelación:** la cancelación instantánea deja dinero en la mesa; incluso una encuesta simple + una oferta rescata 10-15%.
- **Esconder el botón de cancelar:** genera resentimiento y malas reseñas; varias jurisdicciones exigen cancelación fácil.
- **La misma oferta para todos los motivos:** un descuento general no arregla "falta una función" ni "no lo uso".
- **Descuentos demasiado profundos:** 50% o más entrena a cancelar para conseguir ofertas.
- **Ignorar el churn involuntario:** suele ser el 30-50% del total y es lo más fácil de arreglar.
- **Sin correos de cobro:** dejar que los pagos fallidos cancelen cuentas en silencio.
- **Texto de chantaje:** "¿Seguro que quieres abandonarnos?" daña la confianza.
- **No medir el LTV del cliente rescatado:** un "rescatado" que cancela 30 días después no fue rescatado.
- **Pausas demasiado largas:** más de 3 meses rara vez reactivan.
- **Sin ruta post-cancelación:** facilita la reactivación y activa el win-back.

## Herramientas

- Muse no puede gestionar suscripciones ni cobros directamente. Opciones reales:
  - **Stripe:** reintentos inteligentes y correos de cobro integrados; revisa su panel con Odismar.
  - **Gumroad / PayPal:** revisa sus opciones de cobro y reintento en sus paneles; no hay flujo de cancelación propio que Muse pueda construir.
  - **Herramientas de retención de pago (avisa el costo y pide aprobación):** Churnkey, ProsperStack o Raaft para flujos de cancelación y cobro. No contrates nada sin que Odismar lo apruebe.
  - **Seguimiento manual:** Google Sheets para motivos de cancelación y tasas de rescate; Gmail para las secuencias de correo.
- Para encuestas de salida sin plataforma propia, usa Google Forms y revisa las respuestas en Google Sheets.

## Aplicación al proyecto de Odismar

- **Guías de Gumroad:** no hay suscripción recurrente, así que el churn aquí es "el comprador no vuelve a comprar". Aplica la lógica de retención: correo de seguimiento tras la compra con el siguiente paso, oferta de la siguiente guía con descuento y encuesta breve de satisfacción.
- **Tatuaje:** la "cancelación" es el cliente que no vuelve ni recomienda. Las señales son: no responde al seguimiento, no agenda su retoque. La intervención es un mensaje personal de seguimiento, no un descuento automático.
- **El Peso Rinde Más:** la retención es de audiencia (seguidores que dejan de ver). Las señales son caídas de vistas e interacción en los Reels; la intervención es contenido que responda a lo que la audiencia pide en comentarios.

## Límites honestos

- Sin una plataforma de suscripción (Stripe, etc.) conectada, Muse solo puede planear el flujo, redactar los textos y llevar el seguimiento manual. La ejecución automática de reintentos y correos de cobro depende del proveedor de cobro.
- Nada se publica ni se envía sin la aprobación de Odismar.

Adaptado de la skill 'churn-prevention' del repo marketingskills de Corey Haines (licencia MIT) — https://github.com/coreyhaines31/marketingskills
