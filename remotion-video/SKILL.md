# Video programático para Reels de finanzas

## Cuándo usar esta skill

- Usa esta skill cuando Dumbaar pida un Reel de finanzas hecho con código, con gráficos animados y voz en off, en formato vertical de 30 a 60 segundos.

- Usa esta skill para preparar la estructura visual de un día del calendario de 30 días, a partir de un guion ya aprobado por Dumbaar.

- No uses esta skill para publicar nada, porque la publicación siempre espera la aprobación explícita de Dumbaar.

- No uses esta skill para copiar el estilo de otro creador ni para resubir contenido ajeno, aunque el video original sea de finanzas.

## Formato base para cada Reel

- Define cada composición en 1080 por 1920, a 30 cuadros por segundo, en vertical 9 por 16.

- Calcula la duración en cuadros como segundos por 30, así un Reel de 45 segundos usa 1350 cuadros.

- Mantén el texto importante dentro de un área centrada de 900 por 1500 pixeles, para que la interfaz de Facebook no lo tape.

- Coloca la llamada a la acción por encima de los 1650 pixeles de altura, lejos de los botones de la app.

- Usa subtítulos grandes y legibles en todo el video, porque gran parte de la audiencia ve Reels sin sonido.

- Escribe en pantalla solo cifras y frases que estén en el guion aprobado, sin inventar montos, tasas ni promesas de ganancia.

## Qué es Remotion y cómo arranca un proyecto

- Remotion crea videos con React y TypeScript, donde cada video es un componente y cada escena se define por cuadros.

- Crea un proyecto nuevo con `npx create-video@latest` cuando no exista uno para el proyecto de Dumbaar.

- Registra cada Reel como una composición con su identificador, su componente, su ancho, su alto, sus cuadros por segundo y su duración en cuadros.

- Lee la duración y las dimensiones con `useVideoConfig` dentro del componente, en lugar de escribir posiciones fijas en pixeles.

- Genera una imagen fija de una escena con `npx remotion still` para revisar encuadre, texto y colores antes de renderizar todo.

- Renderiza el video final con `npx remotion render` y revisa el archivo MP4 completo antes de mostrarlo a Dumbaar.

- Consulta la documentación oficial cuando un comando falle, en lugar de adivinar banderas nuevas.

## Licencia y costo de Remotion

- Remotion es gratis para una persona individual y para organizaciones con fines de lucro de hasta 3 empleados, incluso para uso comercial.

- Una organización más grande necesita una licencia de empresa, que se compra en el sitio de Remotion Pro.

- No prometas a Dumbaar un precio concreto de la licencia de empresa, porque el precio depende del uso y puede cambiar.

- El repositorio de video-shotcraft usa la licencia Apache 2.0, que permite usar y adaptar su código con sus condiciones de atribución.

## Flujo de producción en ocho etapas

- Adapta el flujo de ocho etapas de video-shotcraft al formato de Dumbaar, donde el producto no es una página web sino un guion educativo con voz en off.

- Empieza por el guion aprobado del día, y anota tema, público, duración, frase clave y datos que el video debe mostrar.

- Define la dirección visual antes de escribir código, con paleta, tipografía, grosor de títulos y nivel de energía del movimiento.

- Usa el preset de video-shotcraft para finanzas, con movimientos sobrios, sin rebote y con entradas de unos 21 cuadros a 30 cuadros por segundo.

- Convierte cada bloque del guion en una toma, y asigna a cada toma una sola idea visual y un solo efecto principal.

- Escribe un guion gráfico con número de toma, tiempo, imagen, texto en pantalla y sonido, y no pases a programar sin tenerlo cerrado.

- Prepara los recursos propios antes de animar, como textos, cifras, íconos y colores de marca, y no uses capturas de páginas de terceros.

- Programa toma por toma en Remotion, y revisa cada toma con una imagen fija antes de seguir con la siguiente.

- Añade sonido al final, con música suave y efectos discretos, sin que el audio tape la voz en off.

- Haz una revisión final del video completo, con imagen y sonido, antes de presentarlo a Dumbaar.

## Qué tomar de video-shotcraft y qué no tomar

- Toma de video-shotcraft su biblioteca de 124 tarjetas de tomas en 10 categorías, con 150 tomas en total, para elegir movimientos ya probados.

- Toma su regla de una sola animación por toma, con una pausa visible cuando la información clave ya quedó en pantalla.

- Toma su regla de render determinista, sin fechas ni números aleatorios sin semilla fija, para que cada render salga igual.

- Toma su hábito de revisar con imágenes fijas durante la producción y con un video completo al final.

- No tomes su plantilla Ink Press tal cual, porque fue hecha para promocionar un producto web y este proyecto no vende un producto web.

- No tomes su flujo de captura de páginas reales, porque los Reels de Dumbaar no muestran páginas de producto y no deben mostrar datos de terceros.

- No uses su exportación a JianYing ni su editor Motion Workbench salvo que Dumbaar lo pida, porque no hacen falta para entregar un MP4 para Facebook.

- No afirmes que video-shotcraft genera voz en off, porque su enfoque documentado es el video de producto y su proyecto hermano para narración no formó parte de esta revisión.

## Sonido y voz en off

- Usa solo el texto del guion aprobado por Dumbaar para la voz en off, sin añadir frases ni cambiar cifras.

- Elige música de fondo suave y con licencia clara, y entrega el video con la mezcla final que Dumbaar aprobó.

- Busca efectos de sonido en Freesound solo cuando el video los necesite, y revisa la licencia de cada sonido antes de usarlo.

- Sincroniza los cambios de toma con el ritmo de la música solo cuando el Reel lleve música marcada, y mantén los golpes fuertes de imagen en tres o menos por video.

## Reglas que no se negocian en Facebook

- No publiques ningún Reel sin la aprobación explícita de Dumbaar sobre el video final y su descripción.

- No resubas videos, audios ni gráficos de otros creadores, aunque hablen del mismo tema de finanzas.

- No compres seguidores, reacciones ni visualizaciones, y no uses servicios que prometan crecimiento artificial.

- Presenta el contenido como educación financiera general, nunca como asesoría personal ni como garantía de ganancias.

- No inventes testimonios, resultados ni cifras de Dumbaar, y no uses fotos ni datos de otras personas.

- Recuerda que el contenido se publica en el perfil personal de Dumbaar en modo profesional, porque la página de Facebook no pudo crearse.

## Límites honestos de esta skill

- Esta skill resume los README y la documentación leída el 11 de noviembre de 2026, y no se probó renderizando un video real en este entorno.

- Los comandos de Remotion no se ejecutaron para este proyecto, así que la primera renderización puede revelar ajustes de entorno que habrá que resolver entonces.

- La galería de tomas de video-shotcraft está pensada para video horizontal de 1920 por 1080, así que cada toma elegida debe adaptarse al lienzo vertical de 1080 por 1920.

- Esta skill no cubre la grabación ni la edición de la voz en off, y tampoco promete un tiempo de render, porque depende del equipo donde se ejecute.

- Si un README no respalda una afirmación de esta skill, esa afirmación debe corregirse en cuanto se detecte, en lugar de repetirse.

## Available connectors

- [GitHub](/opt/hatch/connectors/github/CONNECTOR.md) para leer los repositorios de Remotion y video-shotcraft y revisar su código y su documentación.

- [Canva](/opt/hatch/connectors/canva/CONNECTOR.md) para crear gráficos e imágenes de apoyo para los Reels cuando Dumbaar lo pida.

- [Runway](/opt/hatch/connectors/runway_mcp/CONNECTOR.md) para generar o editar clips de video e imágenes cuando el flujo de Remotion no cubra una toma.

- [Facebook](/opt/hatch/connectors/facebook_cli/CONNECTOR.md) para leer el perfil de Dumbaar y preparar publicaciones, sin publicar nada sin su aprobación.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Remotion](https://www.remotion.dev/) para la documentación oficial, las plantillas y la licencia.

- [Galería de video-shotcraft](https://vincentwei1021.github.io/video-shotcraft/) para ver las 150 tomas animadas y elegir movimientos por nombre.

- [Repositorio de Remotion](https://github.com/remotion-dev/remotion) para revisar el código fuente y los ejemplos.

- [Repositorio de video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) para leer las tarjetas de tomas, el flujo de producción y las guías de sonido.

## Alternatives for better results

- Empieza con un solo Reel de prueba en vertical antes de programar una tanda, para validar encuadre, subtítulos y render en el equipo real.

- Reutiliza una misma plantilla de composición para los 30 días del calendario, cambiando solo texto, cifras y colores por día.

- Pide a Dumbaar que elija entre dos o tres movimientos de la galería para el primer video, en lugar de decidir el estilo completo sin su opinión.
