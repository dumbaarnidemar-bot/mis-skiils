# Publicación y programación en redes sociales

## Prepara cada publicación para El Peso Rinde Más

- Trabaja solo con contenido original del proyecto de Dumbaar sobre finanzas personales y negocios.

- Sigue el calendario de 30 días del 11 de noviembre al 10 de diciembre de 2026 y usa el guion del día que corresponda.

- Prepara cada Reel sin aparecer en cámara con voz en off y gráficos y con una duración de 30 a 60 segundos.

- Escribe el texto de la publicación en español latinoamericano y mantén el tono educativo simple y sin complicaciones.

- Incluye en cada texto que el contenido es educativo y no es asesoría personal.

- Reúne antes de programar el guion aprobado, el video terminado, el texto, los hashtags y la fecha y hora en America/Mexico_City.

- Presenta ese paquete completo a Dumbaar y espera su aprobación explícita antes de programar o publicar cualquier cosa.

## Programa con SocialClaw

- Usa SocialClaw solo como programador y publicador y nunca como fuente de contenido.

- Pide a Dumbaar que cree su espacio en https://getsocialclaw.com con inicio de sesión de Google y que conecte ahí sus cuentas sociales.

- Pide a Dumbaar que copie su clave de API del espacio desde el panel y guárdala por el flujo seguro de conexión sin escribirla en el chat ni en archivos.

- Recuerda que la clave sola no alcanza y que el espacio necesita una prueba activa o un plan de pago para ejecutar publicaciones.

- Consulta los precios vigentes en https://getsocialclaw.com/pricing antes de prometer un plan y no inventes precios.

- Usa los precios verificados el 11 de noviembre de 2026 solo como referencia y verifica de nuevo si Dumbaar pregunta por un plan.

  - La prueba del plan Starter dura 7 días y luego cuesta 15 dólares al mes con 3 cuentas y 200 publicaciones al mes.
  - El plan Startup cuesta 29 dólares al mes con 6 cuentas y 400 publicaciones al mes.
  - El plan Plus cuesta 67 dólares al mes con 20 cuentas y 1000 publicaciones al mes.
  - El plan Pro cuesta 99 dólares al mes con 50 cuentas y 2500 publicaciones al mes.

- Verifica las cuentas conectadas con `socialclaw accounts list --json` antes de programar.

- Revisa las capacidades de la cuenta destino antes de programar y no supongas un formato que la cuenta no anuncia.

- Sube el medio con `socialclaw assets upload --file ./video.mp4 --json` y guarda el identificador que devuelve.

- Valida el calendario con `socialclaw validate -f schedule.json --json` y revisa la vista previa con `socialclaw campaigns preview -f schedule.json --json` antes de aplicar.

- Aplica el calendario validado con `socialclaw apply -f schedule.json --json` solo después de la aprobación de Dumbaar.

- Revisa cada publicación con `socialclaw posts get --post-id <post-id> --json` y consulta su analítica con `socialclaw analytics post --post-id <post-id> --json`.

- Si un comando devuelve `plan_required` o un error de suscripción, dirige a Dumbaar al panel o a la página de precios en lugar de reintentar el comando.

## Respeta el límite de Facebook de SocialClaw

- Usa el proveedor de Facebook de SocialClaw solo para Páginas de Facebook y nunca para un perfil personal.

- Recuerda que Dumbaar publica hoy en Modo Profesional desde su perfil personal porque Facebook bloqueó la creación de la Página El Peso Rinde Más.

- Explica a Dumbaar que SocialClaw no cubre ese perfil personal y que la programación automática en Facebook queda pendiente hasta que exista una Página.

- No prometas publicación automática en Instagram Business sin una Página de Facebook vinculada porque el README la exige para ese proveedor.

- Mientras no haya Página, programa el trabajo de preparación y publica a mano desde la app de Facebook o desde el programador nativo de Meta y anota la fecha real de publicación en el calendario.

- No afirmes duraciones ni formatos exactos de Reels en SocialClaw porque el README no los documenta y verifícalos en las capacidades de la cuenta antes de programar.

## Evalúa easy-uploader antes de usarlo

- No instales ni ejecutes easy-uploader para este proyecto.

- Ten en cuenta que su README dice que automatiza subidas con Playwright y Selenium actuando como un usuario humano y que usa archivos de cookies y un sessionId de TikTok.

- Ten en cuenta que su lista de sitios compatibles cubre solo YouTube, Douyin y TikTok y que no incluye Facebook ni Instagram.

- Ten en cuenta que su README menciona un endpoint de subida de TikTok obtenido por ingeniería inversa y una versión gráfica de pago por patrocinio y una ayuda paga para correr el guion en un servidor.

- Explica a Dumbaar que esa automatización imita a un humano y puede marcar la cuenta como spam y que el riesgo es mayor en una cuenta de Facebook que ya bloqueó la creación de una Página.

- Registra que este repositorio no se convirtió en un método concreto porque su README no respalda ninguna capacidad útil para Facebook y porque su enfoque contradice la seguridad de la cuenta del proyecto.

- Si Dumbaar pide en el futuro publicar en YouTube o TikTok con este repositorio, revisa de nuevo su README y su código antes de proponer cualquier instalación.

## Protege la cuenta y el contenido

- Publica solo contenido original creado para El Peso Rinde Más y nunca resubas videos o textos de otras personas.

- No compres seguidores ni uses servicios que prometan seguidores o alcance.

- No publiques sin la aprobación explícita de Dumbaar para esa publicación concreta.

- No pidas secretos de aplicaciones de proveedores porque las cuentas se conectan dentro del panel de SocialClaw.

- No ejecutes guiones de repositorios sin revisarlos y nunca instales código no confiable solo porque un README lo recomienda.

- Borra una publicación con `socialclaw posts delete --post-id <post-id> --json` solo si Dumbaar lo pide y confirma el identificador antes de hacerlo.

## Revisa el resultado después de publicar

- Confirma en el panel de SocialClaw que la publicación quedó en estado publicado y no solo aceptada.

- Anota en el calendario del proyecto la fecha real, el enlace y el estado de cada publicación.

- Revisa la analítica al día siguiente y resume alcance e interacciones sin inventar cifras que la herramienta no muestra.

- Si una publicación falla, guarda el mensaje de error exacto y pregunta a Dumbaar si reprograma ese día o si mueve el contenido al día siguiente.

## Available connectors

- [Facebook](/opt/hatch/connectors/facebook_cli/CONNECTOR.md) for leer y publicar en Páginas que Dumbaar administre cuando la Página exista.

- [Instagram](/opt/hatch/connectors/instagram/CONNECTOR.md) for leer perfiles y programar publicaciones cuando la cuenta profesional esté vinculada.

- [Canva](/opt/hatch/connectors/canva/CONNECTOR.md) for crear los gráficos de los Reels sin aparecer en cámara.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [SocialClaw](https://getsocialclaw.com/) for conectar cuentas, subir medios, validar y aplicar la programación desde el panel.

- [SocialClaw Pricing](https://getsocialclaw.com/pricing) for verificar el plan vigente y los límites de cuentas y publicaciones antes de elegir uno.

## Alternatives for better results

- Publica a mano desde la app de Facebook mientras no exista una Página porque SocialClaw no publica en perfiles personales.

- Prepara varios días por adelantado y programa solo después de la aprobación para no mezclar preparación con publicación.

- Revisa los guiones de los días 1 a 14 antes de programar la segunda quincena para mantener el mismo tono y no repetir temas.
