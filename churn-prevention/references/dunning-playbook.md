# Manual de recuperación de pagos (dunning)

## La pila de cobro

```
Pre-cobro → Reintento inteligente → Correos de cobro → Periodo de gracia → Cancelación
```

## Pre-cobro: prevenir antes que curar

- **Alertas de caducidad de tarjeta:** correo 30, 15 y 7 días antes de que caduque la tarjeta.
- **Método de pago de respaldo:** pide un segundo método al registrarse.
- **Actualizador de tarjetas:** los programas de Visa/Mastercard actualizan la tarjeta automáticamente y reducen los rechazos duros 30-50%.
- **Aviso previo al cobro:** correo 3-5 días antes del cargo en planes anuales.
- **Verificación al registrarse:** confirma que la tarjeta funciona con un cargo de prueba o verificación antes del primer cobro real.

## Reintentos inteligentes por tipo de rechazo

| Tipo | Ejemplos | Estrategia |
|------|----------|------------|
| Blando (temporal) | Fondos insuficientes, timeout del procesador | Reintenta 3-5 veces en 7-10 días |
| Duro (permanente) | Tarjeta robada, cuenta cerrada | No reintentes; pide una tarjeta nueva |
| Autenticación requerida | 3D Secure, SCA | Envía al cliente a actualizar el pago |

**Calendario recomendado:**

- Reintento 1: 24 horas después del fallo.
- Reintento 2: 3 días después.
- Reintento 3: 5 días después.
- Reintento 4: 7 días después (con escalación de correo).
- Tras 4 reintentos: cancelación con ruta de reactivación.

**Consejo:** reintenta el mismo día del mes en que el pago funcionó antes. Stripe Smart Retries hace esto automáticamente.

## Secuencia de correos de cobro

| Correo | Momento | Tono | Contenido |
|--------|---------|------|-----------|
| 1 | Día 0 | Alerta amable | "Tu pago no se procesó. Actualiza tu tarjeta." + enlace directo |
| 2 | Día 3 | Recordatorio útil | "Recordatorio rápido: actualiza tu pago para mantener el acceso." |
| 3 | Día 7 | Urgencia | "Tu cuenta se pausará en 3 días. Actualiza ahora." |
| 4 | Día 10 | Último aviso | "Última oportunidad de mantener tu cuenta activa." |

**Plantilla del correo 1:**

```
Asunto: Tu pago no se procesó — actualiza tu tarjeta

Hola [Nombre],

Tu pago de [monto] no se pudo procesar. No te preocupes, es algo común.

Actualiza tu método de pago aquí: [enlace directo]

Si tienes dudas, responde a este correo y te ayudamos.

[Tu empresa]
```

**Buenas prácticas:**

- Enlace directo a la página de actualización de pago (sin inicio de sesión si es posible).
- Muestra qué perderá (sus datos, su acceso, el acceso de su equipo).
- No culpes: "tu pago falló", no "no pagaste".
- Incluye contacto de soporte.
- El texto plano funciona mejor que el correo diseñado.

## Periodo de gracia

- Mantén el acceso durante el periodo de cobro (típico: 7-14 días) mientras se intenta recuperar el pago.
- Comunica la fecha exacta en que se pausará el acceso.
- Tras el periodo de gracia, pausa (no borres): conserva los datos para una reactivación fácil.

## Recuperación por proveedor

| Proveedor | Reintentos inteligentes | Correos de cobro | Actualizador de tarjeta |
|----------|:----------------------:|:----------------:|:----------------------:|
| Stripe | Integrado | Integrado | Automático |
| Chargebee | Integrado | Integrado | Vía pasarela |
| Paddle | Integrado | Integrado | Gestionado |
| Recurly | Integrado | Integrado | Integrado |
| Braintree | Configuración manual | Manual | Vía pasarela |
| PayPal / Gumroad | Revisa el panel del proveedor | Manual (Gmail) | No aplica igual |

## Referencias de recuperación

| Métrica | Malo | Promedio | Bueno |
|--------|------|---------|-------|
| Recuperación de rechazos blandos | <40% | 50-60% | 70%+ |
| Recuperación de rechazos duros | <10% | 20-30% | 40%+ |
| Recuperación general de pagos | <30% | 40-50% | 60%+ |
| Prevención con pre-cobro | Ninguna | 10-15% | 20-30% |

## Errores comunes del cobro

- No avisar antes de que caduque la tarjeta.
- Reintentar rechazos duros (molesta al cliente y al banco).
- Correos de cobro sin enlace directo de actualización.
- Culpar al cliente por el fallo.
- Cancelar de inmediato sin periodo de gracia.
- Borrar los datos tras la cancelación (cierra la puerta al regreso).
