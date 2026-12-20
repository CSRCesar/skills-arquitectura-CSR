# Cómo usar estas skills

## Instalar

**En Claude (claude.ai o la app):** en Ajustes > Capacidades > Skills, sube cada carpeta de `skills/` y de `auditoria/` como un .zip (una skill por zip). Las de `auditoria/anthropic-design/` también vienen en el plugin "design" de Anthropic: si ya lo tienes, no hace falta subirlas.

**En Claude Code:** copia las carpetas a `~/.claude/skills/` (personales) o a `.claude/skills/` dentro de un proyecto (compartidas con el equipo).

## Flujo de un proyecto

1. Escribe: "Quiero empezar un proyecto de arquitectura". Claude usa `proyecto-arquitectonico` y te entrevista en 5 bloques: el proyecto, el alcance, la meta y el nivel, herramientas/reglamento/costos, identidad y reglas.
2. Con tus respuestas llena `plantillas/ficha-del-proyecto.md` y te muestra el plan en orden.
3. Arranca lo que no depende de nada. Cada entregable sale con versión, se audita y se te muestra con opciones numeradas para elegir.
4. Al final arma un reporte como `docs/guia-casa-sotol.md`.

## Consejos que salieron del caso

- Fija la meta de los renders (realista, revista o concurso) desde el inicio.
- Con 16 GB de RAM no abras Archicad y Twinmotion al mismo tiempo.
- Elige por número entre opciones lado a lado; es más rápido que describir cambios.
- Si retocas algo a mano, pide que lo compare con la versión anterior y anote tu gusto.
