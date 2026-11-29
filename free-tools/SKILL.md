# Herramientas gratuitas como marketing

## Cuándo usar esta skill

- Odismar (o tú, al planear por él) quiere planear, evaluar o construir una herramienta gratuita para atraer clientes o seguidores: "herramienta gratuita", "calculadora", "generador", "engineering as marketing", "quiero una herramienta que atraiga leads", "calculadora de ROI", "auditor", "herramienta para captar correos".
- Quiere decidir si vale la pena construir una herramienta y cómo captar leads con ella.
- Para contenido descargable (ebooks, checklists, plantillas), usa la skill **lead-magnets** en lugar de esta.

## Antes de empezar

- Lee `~/workspace/user/product-marketing.md` (si existe), `~/MEMORY.md` y `~/USER.md` antes de preguntar nada. Usa ese contexto y pregunta solo lo que falte.
- Entiende antes de diseñar:
  1. **Contexto de negocio:** ¿cuál es el producto central? ¿Quién es la audiencia? ¿Qué problemas tiene?
  2. **Objetivos:** ¿generación de leads? ¿Tráfico y SEO? ¿Notoriedad de marca? ¿Educación sobre el producto?
  3. **Recursos:** ¿capacidad para construir y mantener? ¿Presupuesto para promoción?

## Principios centrales

### 1. Resuelve un problema real

- La herramienta debe dar valor genuino y ser útil incluso sin el producto principal.
- Resuelve un problema que la audiencia realmente tiene.

### 2. Adyacente al producto central

- Relacionada con lo que vendes, con un camino natural de la herramienta al producto.
- Educa sobre el problema que tu producto resuelve.

### 3. Simple y enfocada

- Hace una sola cosa bien, con poca fricción y valor inmediato.

### 4. Que valga la inversión

- Valor del lead × leads esperados > costo de construcción + mantenimiento.

## Tipos de herramientas

| Tipo | Ejemplos | Mejor para |
|------|----------|------------|
| Calculadoras | ROI, ahorros, estimadores de precio | Decisiones con números |
| Generadores | Plantillas, políticas, nombres | Crear algo rápido |
| Analizadores | Evaluadores de web, auditores SEO | Evaluar trabajo existente |
| Probadores | Vista previa de meta tags, pruebas de velocidad | Comprobar si algo funciona |
| Bibliotecas | Iconos, plantillas, fragmentos | Material de referencia |
| Interactivas | Tutoriales, simuladores, quizzes | Aprender y entender |

Para el detalle de cada tipo con ejemplos e implementación, consulta `references/tool-types.md`.

## Marco de ideación

### Empieza por los puntos de dolor

1. **¿Qué problemas busca tu audiencia en Google?** Investiga consultas y preguntas frecuentes con `browser.search`.
2. **¿Qué procesos manuales son tediosos?** Tareas de hoja de cálculo, cálculos repetitivos.
3. **¿Qué necesitan antes de comprar tu producto?** Evaluaciones, planificación, comparaciones.
4. **¿Qué información desearían tener?** Datos a los que no acceden fácil, referencias del sector.

### Valida la idea

- **Demanda de búsqueda:** ¿hay volumen? ¿Qué tan competido está?
- **Unicidad:** ¿qué existe ya? ¿Cómo puedes ser 10 veces mejor?
- **Calidad del lead:** ¿esa audiencia coincide con tus compradores?
- **Factibilidad:** ¿qué tan complejo es? ¿Se puede hacer un MVP?

## Estrategia de captación de leads

### Opciones de bloqueo (gating)

| Enfoque | Ventajas | Desventajas |
|----------|----------|-------------|
| Totalmente bloqueado | Máxima captación | Menor uso |
| Parcialmente bloqueado | Equilibrio | Patrón común |
| Sin bloqueo + opcional | Máximo alcance | Menor captación |
| Sin bloqueo | Solo SEO y marca | Sin leads directos |

### Buenas prácticas

- Intercambio de valor claro: "Recibe tu informe completo".
- Fricción mínima: solo el correo.
- Muestra una vista previa de lo que recibirán.
- Opcional: segmenta con una sola pregunta calificadora.

## SEO

### Palabras clave

- **Página de la herramienta:** "[cosa] calculadora", "[cosa] generador", "herramienta gratis de [tipo]".
- **Contenido de apoyo:** "Cómo [caso de uso]", "Qué es [concepto]".

### Enlaces entrantes

Las herramientas gratuitas atraen enlaces porque son genuinamente útiles, únicas y compartibles. Cada enlace entrante refuerza el posicionamiento de todo el sitio.

## Construir vs. comprar

### Construir a medida

- Cuando el concepto es único, central para la marca, de alto valor estratégico y hay capacidad para hacerlo.
- **Con Muse:** puedes construir la herramienta como una página web o app interactiva (artefacto) en el espacio de trabajo y publicarla con Vercel, Replit o Lovable cuando Odismar lo apruebe. Esa es la vía principal aquí.

### Usar herramientas sin código

- Opciones: Outgrow, Involve.me, Typeform, Tally, Bubble, Webflow.
- Cuando la velocidad importa, hay pocos recursos o se está probando el concepto. Avisa que suelen ser de pago y pide aprobación antes de contratar.

### Incrustar algo existente

- Cuando ya existe algo bueno, con marca blanca disponible, y no es un diferenciador central.

## Alcance del MVP

### Mínimo viable

1. Solo la función central: hace una cosa y funciona bien.
2. UX esencial: entrada clara, resultado obvio, funciona en móvil.
3. Captación básica: recolección de correo y los leads van a un lugar útil (Google Sheets, Gmail, Notion).

### Qué omitir al inicio

Creación de cuentas, guardar resultados, funciones avanzadas, diseño perfecto, todos los casos borde.

## Tarjeta de evaluación

Califica cada factor de 1 a 5:

| Factor | Puntaje |
|--------|---------|
| Existe demanda de búsqueda | ___ |
| La audiencia coincide con los compradores | ___ |
| Unicidad frente a lo existente | ___ |
| Camino natural al producto | ___ |
| Factibilidad de construcción | ___ |
| Carga de mantenimiento (inversa) | ___ |
| Potencial de enlaces entrantes | ___ |
| Capacidad de ser compartida | ___ |

**25+:** candidata fuerte | **15-24:** prometedora | **<15:** reconsiderar.

## Entrega del trabajo

Cuando propongas una herramienta, entrega:

1. **Concepto:** qué hace, para quién, qué problema resuelve.
2. **Puntaje de evaluación** con la tarjeta de arriba.
3. **Alcance del MVP:** funciones incluidas y excluidas.
4. **Plan de captación:** qué se bloquea y qué se pide (ideal: solo correo).
5. **Plan de distribución:** dónde se publica y cómo se difunde.
6. **Métricas:** visitas, usos, correos captados, leads que avanzan a compra.

## Aplicación al proyecto de Odismar

- **Finanzas personales:** una calculadora de gastos hormiga ("$30 al día son $900 al mes"), una calculadora de presupuesto 50/30/20 o una de fondo de emergencia son herramientas naturales para "El Peso Rinde Más". Se pueden construir como páginas web interactivas y enlazarlas en la descripción de los Reels y en las guías de Gumroad.
- **Tatuaje:** un generador de ideas de tatuaje o una calculadora de tamaño y precio estimado del tatuaje. La app Tinta IA ya cubre parte de esto: no dupliques, amplía lo que ya existe.
- **Herrería:** una calculadora de presupuesto de puertas o estructuras (medidas → estimado de material). Útil, pero solo si Odismar quiere captar clientes por ese canal.
- En todos los casos: contenido educativo, sin prometer ganancias ni inventar cifras. Nada se publica sin su aprobación.

## Límites honestos

- Muse puede construir la herramienta como página web o app, pero no puede publicarla ni conectarla a un dominio sin la aprobación de Odismar y sin que él complete los pasos de publicación o pago que correspondan.
- No prometas analítica avanzada ni captación automática de leads: la captación real depende de dónde se publique la herramienta (formulario, Gumroad, Google Forms) y hay que configurarla caso por caso.

Adaptado de la skill 'free-tools' del repo marketingskills de Corey Haines (licencia MIT) — https://github.com/coreyhaines31/marketingskills
