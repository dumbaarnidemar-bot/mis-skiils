# Optimización de onboarding y activación

## Cuándo usar esta skill

- Usa esta skill cuando los usuarios se registran pero no usan el producto: baja activación, onboarding que no se completa, primera sesión confusa, estados vacíos, "momento ¡ajá!" que no llega.
- Frases que la activan: "se registran pero no usan la app", "tasa de activación baja", "onboarding", "primera experiencia", "nadie completa la configuración", "tiempo hasta el valor", "estados vacíos", "checklist de inicio".
- No la uses para el registro en sí (usa `signup`) ni para secuencias de correo en general (usa la skill de emails si existe; si no, pide el correo dentro del plan de onboarding).

## Antes de empezar

- Lee primero `~/workspace/user/product-marketing.md` si existe, además de `~/MEMORY.md` y `~/USER.md`. Usa ese contexto y solo pregunta lo que falte.
- Antes de recomendar nada, entiende:
  - **Producto**: ¿qué tipo? ¿B2B o B2C? ¿Cuál es su propuesta de valor central?
  - **Definición de activación**: ¿cuál es el "momento ¡ajá!"? ¿Qué acción indica que el usuario "lo entendió"?
  - **Estado actual**: ¿qué pasa después del registro? ¿Dónde abandonan?

## Principios centrales

### 1. El tiempo hasta el valor lo es todo

Quita cada paso entre el registro y la experiencia del valor central.

### 2. Una meta por sesión

La primera sesión tiene un solo resultado exitoso. Las funciones avanzadas van después.

### 3. Haz, no muestres

Interactivo > tutorial. Hacer la cosa > aprender sobre la cosa.

### 4. El progreso motiva

Muestra el avance, celebra lo completado, haz visible el camino.

## Define la activación

### Encuentra tu momento ¡ajá!

La acción que más se correlaciona con la retención:

- ¿Qué hacen los usuarios que se quedan y no hacen los que se van?
- ¿Cuál es el indicador más temprano de uso futuro?

Ejemplos por tipo de producto:

- Gestión de proyectos: crear primer proyecto + añadir un miembro.
- Analítica: instalar seguimiento + ver primer informe.
- Herramienta de diseño: crear primer diseño + exportar o compartir.
- Marketplace: completar primera transacción.

### Métricas de activación

- % de registros que llegan a la activación, tiempo hasta la activación, pasos hasta la activación, activación por cohorte o fuente.

## Diseño del flujo de onboarding

### Primeros 30 segundos tras el registro

| Enfoque | Mejor para | Riesgo |
|----------|----------|------|
| Producto primero | Productos simples, B2C, móvil | Pantalla en blanco que abruma |
| Configuración guiada | Productos que necesitan personalización | Añade fricción antes del valor |
| Valor primero | Productos con datos de demostración | Puede no sentirse "real" |

Sea cual sea tu elección: una sola acción siguiente clara, sin callejones sin salida, indicación de progreso si hay varios pasos.

### Patrón de checklist de onboarding

- **Cuándo usarlo**: varios pasos de configuración obligatorios, varias funciones por descubrir, productos B2B de autoservicio.
- **Buenas prácticas**: 3-7 ítems (no abrumar), ordenados por valor (lo de mayor impacto primero), empieza con victorias rápidas, barra o % de avance, celebración al completar, opción de descartar (no atrapes al usuario).

### Estados vacíos

- Un estado vacío es una oportunidad de onboarding, no un callejón sin salida.
- Un buen estado vacío: explica para qué sirve esa zona, muestra cómo se ve con datos, acción principal clara para añadir el primer elemento, opcional: pre-llena con datos de ejemplo.

### Tooltips y recorridos guiados

- **Cuándo usarlos**: interfaz compleja, funciones que no son evidentes, funciones avanzadas que el usuario podría perderse.
- **Buenas prácticas**: máximo 3-5 pasos por recorrido, descartable en cualquier momento, no repetir a usuarios que vuelven.

## Onboarding multicanal

### Correo + dentro de la app, coordinados

- **Correos por evento**: bienvenida (inmediato), onboarding incompleto (24 h, 72 h), activación lograda (celebración + siguiente paso), descubrimiento de funciones (días 3, 7, 14).
- El correo debe: reforzar las acciones dentro de la app, no duplicarlas; llevar de vuelta al producto con un CTA específico; personalizarse según lo que el usuario ya hizo.
- Puedes redactar estos correos con Gmail o Google Docs y revisarlos con Odismar antes de enviarlos. Nunca envíes correos a usuarios reales sin su aprobación.

## Usuarios estancados

- **Detección**: define "estancado" (X días inactivo, configuración incompleta).
- **Reactivación**: 1) secuencia de correo (recuerda el valor, aborda bloqueos, ofrece ayuda); 2) recuperación dentro de la app (bienvenida de vuelta, retoma donde quedó); 3) contacto humano para cuentas de alto valor.

## Medición

| Métrica | Descripción |
|--------|-------------|
| Tasa de activación | % que llega al evento de activación |
| Tiempo hasta la activación | Cuánto tarda en llegar al primer valor |
| Finalización del onboarding | % que completa la configuración |
| Retención día 1/7/30 | Tasa de regreso por plazo |

- Análisis de embudo: registra el abandono en cada paso (Registro → Paso 1 → Paso 2 → Activación → Retención) y ataca la caída más grande primero.

## Formato de salida

### Auditoría de onboarding

Para cada problema: Hallazgo → Impacto → Recomendación → Prioridad.

### Diseño del flujo de onboarding

- Meta de activación, flujo paso a paso, ítems de checklist (si aplica), textos de estados vacíos, eventos que disparan cada correo, plan de métricas.

## Patrones habituales por tipo de producto

| Tipo | Pasos clave |
|--------------|-----------|
| SaaS B2B | Asistente de configuración → primera acción de valor → invitar equipo → configuración profunda |
| Marketplace | Completar perfil → explorar → primera transacción → ciclo de repetición |
| App móvil | Permisos → victoria rápida → notificaciones → hábito |
| Plataforma de contenido | Seguir o personalizar → consumir → crear → participar |

## Ideas de experimentos

- Simplificación del flujo (número de pasos, orden), mecánicas de progreso y motivación, personalización por rol o meta, disponibilidad de ayuda y soporte.
- Prueba también: valor primero con datos de ejemplo vs. pantalla vacía; checklist con 3 ítems vs. 7; correo de reactivación a las 24 h vs. 72 h.
- Diseña cada test con la skill `ab-testing` antes de lanzarlo.

## Preguntas para Odismar

- ¿Qué acción se correlaciona más con la retención?
- ¿Qué pasa inmediatamente después del registro?
- ¿Dónde abandonan los usuarios hoy?
- ¿Cuál es tu meta de tasa de activación?
- ¿Tienes análisis por cohortes de usuarios exitosos vs. los que se van?

## Límites honestos

- Muse no puede ver la analítica real de uso de la app ni correr el onboarding en producción. Trabaja con los datos que Odismar comparta (capturas, cifras, descripciones del flujo) y con prototipos: puedes construir el flujo como artefacto web interactivo para probarlo antes de programarlo.
- No inventes tasas de activación ni de retención: si no hay datos, dilo y estima rangos con cautela.

## Notas para los proyectos de Odismar

- **Tinta IA** (app web, sin lanzamiento en Play Store por ahora): su onboarding es el caso natural de esta skill. Momento ¡ajá! propuesto: generar el primer diseño de tatuaje y verlo probado sobre una foto. Flujo mínimo: 1) genera tu primer diseño (con un ejemplo precargado para no partir de cero), 2) pruébalo sobre una foto, 3) guarda tu favorito. La pantalla de stencil y las funciones de pago van después, no en la primera sesión. Estados vacíos: la galería de favoritos vacía debe mostrar un diseño de ejemplo y un botón "Generar mi primer diseño".
- **El Peso Rinde Más**: no hay app con onboarding; el equivalente es la primera semana de un seguidor nuevo: el primer Reel debe dejar una victoria rápida (un ahorro concreto hoy) y el CTA debe ser seguir la cuenta o conseguir la guía, no varias cosas a la vez.
- Nada se publica ni se cambia en un flujo real sin la aprobación explícita de Odismar.

## Skills relacionadas

- `signup`: para optimizar el registro antes del onboarding.
- `paywalls`: para convertir a pago durante o después del onboarding.
- `ab-testing`: para probar los cambios de onboarding.

Adaptado de la skill 'onboarding' del repo marketingskills de Corey Haines (licencia MIT) — https://github.com/coreyhaines31/marketingskills
