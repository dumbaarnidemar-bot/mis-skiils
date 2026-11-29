# Marketing de producto: documento de contexto

## Cuándo usar esta skill

- Cuando Odismar (o tú) dice: "crea el documento de contexto de marketing", "contexto del producto", "posicionamiento", "¿quién es mi público?", "describe mi producto", "ICP", "perfil de cliente ideal" o "para no repetir la información básica en cada tarea de marketing".
- Al inicio de cualquier proyecto nuevo, antes de usar las demás skills de marketing: este documento es la base que todas leen.
- Cuando hay que actualizar el posicionamiento, la audiencia o la voz de marca de un proyecto.

## Qué es el documento de contexto

Un solo archivo con el posicionamiento y el mensaje base de un producto o proyecto. Las demás skills de marketing lo leen antes de trabajar, junto con `~/MEMORY.md` y `~/USER.md`, para no volver a preguntar lo mismo.

En Muse ese documento vive en `~/workspace/user/product-marketing.md` (NO en `.agents/` ni en `.claude/`). Si un proyecto tiene varios productos, crea un documento por producto con el mismo formato.

## Flujo de trabajo

### Paso 1: Revisa si ya existe el contexto

- Lee `~/workspace/user/product-marketing.md` si existe. Resume lo que ya está capturado y pregunta qué secciones quieren actualizarse. Reúne información solo de esas secciones.
- Si no existe, ofrece dos opciones:
  1. **Borrador automático (recomendado):** estudia los materiales que ya existen en el espacio de trabajo (README, páginas, copy, guiones, descripciones de cuentas, notas) y redacta una primera versión. Odismar la revisa, corrige y completa. Es más rápido que empezar de cero.
  2. **Desde cero:** recorre las secciones en conversación, una por una, sin volcar todas las preguntas a la vez.

- Después de presentar el borrador, pregunta: "¿Qué hay que corregir? ¿Qué falta?"

### Paso 2: Reúne la información

**Si haces el borrador automático:**
1. Lee los materiales disponibles: descripción del proyecto, guiones, bios de perfiles, copy existente, notas en `~/workspace/`.
2. Redacta todas las secciones con lo que encuentres.
3. Presenta el borrador y pregunta qué corregir o qué falta.
4. Itera hasta que Odismar esté conforme.

**Si empiezas desde cero**, sección por sección:
1. Explica brevemente qué estás capturando.
2. Haz las preguntas relevantes.
3. Confirma la precisión antes de seguir.

Presiona por el lenguaje literal del cliente: las frases exactas valen más que las descripciones pulidas, porque reflejan cómo piensan y hablan de verdad, y eso hace que el copy suene real.

## Secciones a capturar

### 1. Descripción del producto
- Una frase que lo resuma
- Qué hace (2-3 frases)
- Categoría del producto (el "estante" en el que se sienta: cómo lo buscan los clientes)
- Tipo de producto (SaaS, servicio, contenido, app, etc.)
- Modelo de negocio y precio

### 2. Público objetivo
- Tipo de cliente (sector, tamaño, etapa; o perfil de persona para B2C)
- Quién decide (roles, departamentos; o quién influye en la compra)
- Caso de uso principal (el problema principal que resuelves)
- Trabajos por hacer (2-3 cosas para las que los clientes te "contratan")
- Casos de uso o escenarios concretos

### 3. Personas (solo B2B)
Si varias personas intervienen en la compra, captura para cada una (usuario, defensor, decisor, comprador financiero, influencia técnica): qué le importa, su reto y el valor que le prometes.

### 4. Problemas y dolores
- Reto principal del cliente antes de encontrarte
- Por qué las soluciones actuales se quedan cortas
- Qué les cuesta (tiempo, dinero, oportunidades)
- Tensión emocional (estrés, miedo, duda)

### 5. Panorama competitivo
- **Competidores directos:** misma solución, mismo problema
- **Competidores secundarios:** solución distinta, mismo problema
- **Competidores indirectos:** enfoque opuesto (por ejemplo, hacerlo a mano o con ayuda de alguien)
- En qué se queda corto cada uno para el cliente

### 6. Diferenciación
- Diferenciadores clave (capacidades que los demás no tienen)
- Cómo lo resuelves de forma distinta
- Por qué eso es mejor (beneficios)
- Por qué los clientes te eligen a ti

### 7. Objeciones y anti-personas
- Las 3 objeciones principales y cómo responder a cada una
- Quién NO es un buen cliente (anti-persona)

### 8. Dinámica de cambio
Las cuatro fuerzas del trabajo por hacer (JTBD):
- **Empuje:** qué frustraciones alejan al cliente de su solución actual
- **Atracción:** qué le atrae de ti
- **Hábito:** qué lo mantiene atado a su forma actual
- **Ansiedad:** qué le preocupa de cambiar

### 9. Lenguaje del cliente
- Cómo describen el problema (literal)
- Cómo describen tu solución (literal)
- Palabras y frases que hay que usar
- Palabras y frases que hay que evitar
- Glosario de términos propios del producto

### 10. Voz de marca
- Tono (profesional, casual, divertido, etc.)
- Estilo de comunicación (directo, conversacional, técnico)
- Personalidad de marca (3-5 adjetivos)

### 11. Pruebas
- Métricas o resultados clave que se pueden citar
- Clientes o logos notables
- Fragmentos de testimonios
- Temas de valor principales y su evidencia

### 12. Objetivos
- Objetivo de negocio principal
- Acción de conversión clave (qué quieres que haga la gente)
- Métricas actuales (si se conocen)

## Paso 3: Crea el documento

Después de reunir la información, crea `~/workspace/user/product-marketing.md` con esta estructura:

```markdown
# Contexto de marketing de producto

*Última actualización: [fecha]*

## Descripción del producto
**En una frase:**
**Qué hace:**
**Categoría:**
**Tipo de producto:**
**Modelo de negocio:**

## Público objetivo
**Clientes:**
**Quién decide:**
**Caso de uso principal:**
**Trabajos por hacer:**
-
**Casos de uso:**
-

## Personas
| Persona | Le importa | Su reto | Valor que prometemos |
|---------|------------|---------|----------------------|
| | | | |

## Problemas y dolores
**Problema principal:**
**Por qué las alternativas se quedan cortas:**
-
**Qué les cuesta:**
**Tensión emocional:**

## Panorama competitivo
**Directos:** [Competidor] — se queda corto porque...
**Secundarios:** [Enfoque] — se queda corto porque...
**Indirectos:** [Alternativa] — se queda corta porque...

## Diferenciación
**Diferenciadores clave:**
-
**Cómo lo hacemos distinto:**
**Por qué es mejor:**
**Por qué nos eligen:**

## Objeciones
| Objeción | Respuesta |
|----------|-----------|
| | |

**Anti-persona:**

## Dinámica de cambio
**Empuje:**
**Atracción:**
**Hábito:**
**Ansiedad:**

## Lenguaje del cliente
**Cómo describen el problema:**
- "[literal]"
**Cómo nos describen:**
- "[literal]"
**Palabras que hay que usar:**
**Palabras que hay que evitar:**
**Glosario:**
| Término | Significado |
|---------|-------------|
| | |

## Voz de marca
**Tono:**
**Estilo:**
**Personalidad:**

## Pruebas
**Métricas:**
**Clientes:**
**Testimonios:**
> "[cita]" — [quién]
**Temas de valor:**
| Tema | Prueba |
|------|--------|
| | |

## Objetivos
**Objetivo de negocio:**
**Acción de conversión:**
**Métricas actuales:**
```

## Paso 4: Confirma y guarda

- Muestra el documento completo.
- Pregunta si algo necesita ajuste.
- Guárdalo en `~/workspace/user/product-marketing.md`.
- Dile a Odismar: "Las demás skills de marketing usarán este contexto automáticamente. Pídeme actualizarlo cuando quieras."

## Consejos

- **Sé específico:** pregunta "¿Cuál es la frustración número 1 que los trae hasta ti?" y no "¿Qué problema resuelven?"
- **Captura palabras exactas:** el lenguaje del cliente supera a las descripciones pulidas.
- **Pide ejemplos:** "¿Me das un ejemplo?" desbloquea mejores respuestas.
- **Valida sobre la marcha:** resume cada sección y confirma antes de seguir.
- **Salta lo que no aplique:** no todos los productos necesitan todas las secciones (por ejemplo, Personas en B2C).

## Nota para El Peso Rinde Más

Para el proyecto de finanzas de Odismar, el documento de contexto captura: educación financiera simple en español, sin aparecer en cámara, para personas que quieren ordenar su dinero y ganar un extra; tono directo, claro y práctico; contenido educativo, nunca asesoría financiera personal; sin inventar cifras ni prometer ganancias. La acción de conversión clave es seguir el proyecto y comprar las guías de Gumroad ($49 MXN).

Adaptado de la skill 'product-marketing' del repo marketingskills de Corey Haines (licencia MIT) — https://github.com/coreyhaines31/marketingskills
