# Clonar una app y hacerla tuya (Replica)

## Usa la copia local

- Usa la copia local en `~/workspace/repos/replica-skill` cuando necesites el método, las plantillas o las herramientas.
- Recuerda que esa copia es el repositorio `https://github.com/Jakeschincariol/replica-skill`, commit `77c9436`, v1.0, 448 KB, copiado el 15 Nov 2026, licencia MIT, de Jake Schincariol.
- No copies todo el repositorio dentro de la habilidad ni dentro de un mensaje, porque la habilidad es un método corto y el repositorio ya vive en `~/workspace/repos/replica-skill`.
- Actualiza la copia con `git pull` en `~/workspace/repos/replica-skill` solo cuando el usuario lo pida, y anota el nuevo commit antes de usarlo.

## Qué es y qué no es

- Son 11 habilidades, no una sola, que clonan cualquier app en orden: primero la estudian, luego la reconstruyen, la prueban, la comparan con la original, leen lo que odian sus usuarios, le ponen nombre y marca propios, y la lanzan.
- Es gratis, sin registro y sin clave de API. Las herramientas son Python de la biblioteca estándar, sin nada que instalar con pip.
- Reconstruye lo que una app hace y cómo se usa, en estilo sala limpia. Nunca copia su código, su logo, su texto, su contenido, sus fotos ni sus APIs privadas.
- No promete un clon perfecto. Una app de reservas son semanas; un motor de hojas de cálculo, no. La primera fase mide el tamaño con honestidad antes de empezar.
- Está escrita para Claude Code, con comandos como `/replica-recon`. Aquí en Muse no hay comandos con barra: el usuario lo pide con palabras normales y Pecas lee el `SKILL.md` de esa fase en la copia local antes de empezar esa fase.

## Las 11 fases, en orden

Trabaja en este orden. Cada fase lee lo que escribió la anterior, en una carpeta `replica/` dentro del proyecto del usuario.

| Fase | Archivo local | Cuando usarla | Qué entrega |
| --- | --- | --- | --- |
| replica-recon | `replica-recon/SKILL.md` | "clona esta app", "cómo funciona X", "quiero mi versión de X", o pega la URL o el enlace de la tienda | `replica/recon.md`, `replica/features.csv`, `replica/screens/` |
| replica-architect | `replica-architect/SKILL.md` | "planea el clon", "qué stack uso", "diseña la base de datos", "planea la API" | `replica/architecture.md` |
| replica-design | `replica-design/SKILL.md` | "iguala el diseño", "colores y fuentes", "tokens de diseño" | `replica/design/tokens.json`, `tokens.css`, `replica/design/components.md` |
| replica-build | `replica-build/SKILL.md` | "construye el clon", "construye esta pantalla" | Pantallas con todos sus estados, `features.csv` actualizado, `replica/build-log.md` |
| replica-backend | `replica-backend/SKILL.md` | "agrega login", "conecta la base de datos", "agrega pagos", "manda correos" | Migraciones, auth, Stripe, correos, `replica/backend.md` |
| replica-test | `replica-test/SKILL.md` | "prueba mi clon", "busca errores", "pruebas de punta a punta" | `replica/test-plan.md`, `replica/bugs.md`, pruebas en `e2e/` |
| replica-diff | `replica-diff/SKILL.md` | "qué tan cerca está mi clon", "qué falta", "revisa la paridad" | Puntaje de paridad, lista de faltantes, `replica/parity.md` |
| replica-entrepreneur | `replica-entrepreneur/SKILL.md` | "qué odia la gente de X", "lee las reseñas", "cómo hago la mía mejor" | `replica/feedback.md`, `replica/fixes.md` |
| replica-brand | `replica-brand/SKILL.md` | "ponle nombre a mi app", "hazla mía", "nombre y colores" | `replica/brand.md`, `replica/brand.json` |
| replica-launch | `replica-launch/SKILL.md` | "página de lanzamiento", "precio", "listado de la tienda" | `replica/launch/landing.md`, `pricing.md`, `listing.json`, `launch-plan.md` |
| replica-deploy | `replica-deploy/SKILL.md` | "publícala", "ponla en vivo", "conecta mi dominio" | `replica/deploy.md`, con preflight completo |

- Se puede correr una sola fase suelta. `replica-entrepreneur` sobre una app que solo se está pensando clonar es buena forma de saber si vale la pena.
- Antes de cada fase, lee su `SKILL.md` completo en la copia local y sigue sus pasos, no solo esta tabla.
- Al empezar `replica-recon`, pregunta o propón y pide un sí para tres cosas: qué app y en qué plataforma (web, iOS, Android, escritorio), qué parte exacta (el flujo principal por el que pagan los usuarios, no "todo Notion"), y para quién es (negocio propio, un nicho, un producto para vender).

## Reglas que no se negocian

- **Sala limpia.** Cada línea de código se escribe aquí, desde el mapa de recon. Nunca pegar el HTML, CSS, JavaScript, SVG ni imágenes de la original, nunca cargar nada desde su dominio o su CDN, nunca "ver el código fuente y adaptarlo".
- **Solo fuentes públicas y la cuenta del propio usuario.** Nunca entrar a una cuenta que no sea del usuario, nunca pedir contraseña, nunca pasar un muro de pago ni un login con trucos.
- **Leer, no raspar.** Sin rastreadores, sin descargas en masa, sin bucles. Las páginas de reseñas se leen como una persona, en el navegador, y las filas se copian a mano a la hoja.
- **Sin código fuente ni APIs privadas de la original.** No leer ni guardar sus paquetes de JavaScript, no descompilar su binario, no registrar sus llamadas de red para copiar endpoints. La documentación pública de su API sí se puede leer.
- **Revisa los términos.** Si los términos de la cuenta del usuario prohíben usarla para construir un competidor, dilo y trabaja solo con fuentes públicas.
- **Las capturas son referencia.** Viven en `replica/screens/`, sirven para comparar layouts y nunca entran al clon.
- **Palabras propias.** Cada etiqueta, botón, estado vacío y correo se escribe de nuevo. Igualar lo que hace un botón es paridad. Igualar su frase es copiar.
- **Siempre se cambia la marca antes de lanzar.** Nombre nuevo, paleta nueva, logo nuevo, palabras nuevas. `replica-deploy` no publica hasta que el barrido esté limpio.
- **Nada se publica sin el sí del usuario.** El usuario compra el dominio y crea las cuentas y las claves. Pecas nunca compra, nunca escribe una tarjeta, una contraseña ni una clave en vivo. Pecas escribe los registros DNS exactos, los nombres de las variables y los comandos; el usuario hace los pasos de cuenta.
- **"Clonar cualquier app" son las funciones y el flujo.** No el contenido, la red ni las licencias que posee la app. Se puede reconstruir el reproductor, las listas y el compartir de una app de música. No se puede clonar su catálogo.

## Las herramientas (Python, sin instalar nada)

Seis herramientas en la copia local, todas con la biblioteca estándar de Python 3.8 o más nuevo. Nada que instalar con pip. Probadas aquí el 15 Nov 2026 con Python 3.12.3: `python3 -m unittest discover -s tests -v` dio 57 pruebas, todas bien.

```bash
python3 ~/workspace/repos/replica-skill/replica-diff/imgdiff.py original.png clon.png --out diff.png   # diff de layout, ignora el color
python3 ~/workspace/repos/replica-skill/replica-diff/parity.py replica/features.csv                     # puntaje de paridad y lista de faltantes
python3 ~/workspace/repos/replica-skill/replica-entrepreneur/reviews.py replica/reviews.csv             # lo que odian los usuarios, ordenado, con enlace
python3 ~/workspace/repos/replica-skill/replica-design/contrast.py replica/design/tokens.json           # contraste WCAG de tus tokens
python3 ~/workspace/repos/replica-skill/replica-brand/sweep.py . --avoid "App Original"                 # ¿queda algo de la original?
python3 ~/workspace/repos/replica-skill/replica-launch/listing.py replica/launch/listing.json           # límites de tienda y reglas anti-copia
```

- `imgdiff.py` convierte ambas capturas en mapas de bordes y compara dónde están las cosas, así los colores nuevos no cuentan en contra. Dice qué regiones difieren, en los píxeles de la original.
- `parity.py` pesa debe 3, debería 2, podría 1, cuenta parcial como la mitad, y nunca puntúa lo que se dejó fuera a propósito ni lo que se agregó. Si falta un debe, dice que no se puede lanzar.
- `reviews.py` descarta cada reseña sin enlace. Cada cita que imprime se copia de una fila que el usuario dio, con la URL de esa fila. Los temas con menos de tres reseñas o de una sola fuente se marcan como débiles.
- `sweep.py` encuentra el nombre, el dominio y los colores de la original en cualquier parte del código, incluso dentro de identificadores como `OriginalAppEmbed`, y bloquea el despliegue hasta que esté limpio.
- `listing.py` revisa los límites de App Store y Google Play, las afirmaciones de ranking en el título, los caracteres desperdiciados en palabras clave y el nombre de la original en cualquier parte del listado.

## Reglas de reseñas y lanzamiento

- **Nunca inventar.** Sin reseñas, citas, calificaciones, conteos, usuarios ni fuentes inventadas. Si una fuente no se alcanza, dilo y sigue. Si hay 14 reseñas, di 14.
- **Cada cita es textual y con enlace.** Copiada exacta de la página, con la URL de la reseña o del hilo.
- **Sin reseñas falsas, nunca.** Ni para la app del usuario ni contra la de ellos. Es ilegal en Estados Unidos (regla de la FTC de 2024) y en muchos otros lugares.
- **Las palabras de los reseñistas son investigación, no testimonios.** No van en la página de lanzamiento.
- **Sin pruebas falsas en el lanzamiento.** Sin testimonios inventados, conteos de usuarios, calificaciones, logos de prensa ni filas de "con la confianza de". Una sección de pruebas vacía es mejor que una falsa. Usuarios beta reales, con permiso, sí valen.
- **El nombre de la original queda fuera** del nombre de la app, del listado de la tienda, de las palabras clave y de los anuncios. Apple y Google lo rechazan, y atrae una baja por marca.
- **Antes de vender, revisa.** Corre las revisiones de marca que lista `replica-brand`, lee los términos de todo lo que usaste, y habla con un abogado antes de lanzar si hay dinero en juego. Esto no es asesoría legal.

## Cómo presentar el trabajo

- Propón una sola app y una sola fase por vez, con el nombre exacto de la fase y su archivo local, y explica en dos frases qué va a entregar esa fase.
- Si la fase necesita cuentas o claves (Stripe, Supabase, Resend, Google Cloud), di que el usuario las crea y las pone en `.env.local`, y escribe solo un `.env.example` con los nombres de las variables y sin valores. Primero en modo de prueba, con claves y tarjetas de prueba, hasta `replica-deploy`.
- Entrega los archivos del proyecto en `replica/` dentro del proyecto del usuario, con nombres claros, y di en una frase qué quedó listo y qué falta para la siguiente fase.
- Si el usuario solo quiere saber si vale la pena clonar algo, corre `replica-entrepreneur` primero y entrégale los tres odios principales con sus conteos y enlaces, sin prometer el clon.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Repositorio Replica](https://github.com/Jakeschincariol/replica-skill) for el código fuente copiado en `~/workspace/repos/replica-skill`.
- [Opus Jake](https://opusjake.ai) for la página del autor, Jake Schincariol.

## Alternatives for better results

- Cuando el usuario solo tenga una idea y no una app concreta, usa `replica-entrepreneur` para leer reseñas de las apps que ya existen en ese nicho antes de prometer un clon.
- Cuando el clon sea solo para uso interno del usuario y no para vender, se puede saltar `replica-brand` y `replica-launch`, pero dilo claro y no lo publiques con la marca de la original.
- Cuando la app original sea muy compleja, recorta el alcance en `replica-recon` al flujo principal antes de prometer fechas o un clon completo.
