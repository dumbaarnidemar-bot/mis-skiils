# Biblioteca de eventos

Lista de eventos recomendados por contexto. Nombra los eventos con el formato objeto-acción, en minúsculas con guiones bajos, y nunca incluyas datos personales en las propiedades. Adaptado de la skill 'analytics' del repo marketingskills de Corey Haines (licencia MIT).

## Eventos de sitio web de marketing

### Navegación y participación

| Evento | Descripción | Propiedades |
|---|---|---|
| page_view | Página cargada (mejorada) | titulo_pagina, ubicacion_pagina, grupo_contenido |
| scroll_depth | Usuario llegó a un umbral de desplazamiento | profundidad (25, 50, 75, 100) |
| outbound_link_clicked | Clic a enlace externo | url_enlace, texto_enlace |
| video_played | Video iniciado | id_video, titulo_video, duracion |
| video_completed | Video completado | id_video, titulo_video, duracion |

### CTA y formularios

| Evento | Descripción | Propiedades |
|---|---|---|
| cta_clicked | Clic en llamada a la acción | texto_boton, ubicacion_cta, pagina |
| form_started | Usuario empezó un formulario | nombre_formulario, ubicacion |
| form_submitted | Formulario enviado con éxito | nombre_formulario, ubicacion |
| form_error | Error de validación | nombre_formulario, tipo_error |
| resource_downloaded | Recurso descargado | nombre_recurso, tipo_recurso |

### Conversiones

| Evento | Descripción | Propiedades |
|---|---|---|
| signup_started | Inició el registro | fuente, pagina |
| signup_completed | Registro completado | metodo, plan, fuente |
| demo_requested | Demo solicitada | tamano_empresa, industria |
| newsletter_subscribed | Suscripción al boletín | fuente, nombre_lista |
| trial_started | Prueba gratis iniciada | plan, fuente |

## Eventos de producto o app

| Evento | Descripción | Propiedades |
|---|---|---|
| onboarding_step_completed | Paso de onboarding completado | numero_paso, nombre_paso |
| feature_used | Función usada | nombre_funcion |
| purchase_completed | Compra completada | plan, valor |
| subscription_cancelled | Suscripción cancelada | motivo |

## Eventos de monetización (Gumroad)

| Evento | Descripción | Propiedades |
|---|---|---|
| guia_vista | Página de guía vista | nombre_guia, fuente |
| guia_comprada | Guía comprada | nombre_guia, valor, fuente |
| clic_enlace_guia | Clic a una guía | ubicacion, nombre_guia |

## Secuencias de embudo

```
page_view → cta_clicked → form_started → form_submitted → signup_completed → purchase_completed
```

Mide la conversión entre cada paso: el paso con mayor caída es donde está el problema.
