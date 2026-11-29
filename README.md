# mis-skills

Catálogo completo de skills de Gostt para Odismar, listo para instalar en otra IA.

**Total: 461 skills + 37 repositorios.**

Cada skill es una carpeta con su `SKILL.md` (formato estándar con frontmatter
`name`/`description`, compatible con Claude Code y con Muse) y los archivos que
la acompañan (scripts, referencias, plantillas).

## Cómo instalarlas en otra IA

1. Clona este repo.
2. Copia las carpetas de skills a la carpeta de skills de la otra IA
   (en Claude Code: `~/.claude/skills/` o el `.claude/skills/` del proyecto;
   en Muse: `~/workspace/custom-skills/`).
3. Cada carpeta se instala tal cual: el `SKILL.md` es la ficha y los archivos
   que lo acompañan son parte de la skill.
4. `CATALOGO.md` es el índice completo: nombre, descripción y ruta de cada
   skill y cada repo.

## Origen

| Origen | Skills |
|---|---:|
| ECC (harness v2.2.3) | 323 |
| Propias / adaptadas | 123 |
| Cuarentena | 2 |
| Por herramienta o repo | 13 |
| **Total** | **461** |

## Ojo con estas excepciones

- **Cuarentena** (`cuarentena-revisar`, `cuarentena-rescate`): skills de revisión
  en sala limpia. Lo que está en cuarentena se lee, nunca se ejecuta.
- **Skills de herramientas locales** (`voicestudio`, `pytorch`, `transformers`,
  `llamafactory`, `torchtune`, `craft-anything`, `gimp`, `kdenlive`, `krita`,
  `upscayl`, `olive`, `ai-tattoo-generator`, `humanizalo`): además de la carpeta
  hay que tener instalada la herramienta que usan (venv, CLI o repo). Sin la
  herramienta, la skill sola no hace nada.
- Varias skills de ECC mencionan comandos slash (`/plan`), hooks y MCP propios
  de ECC: se usan como guía de procedimiento, no como comandos literales.
- Las credenciales (API keys, logins) NO van en este repo: están en el Secure
  Vault o en la configuración de cada herramienta.

Generado: 28 Nov 2026 · Fuente: `skills-catalog.json`.
