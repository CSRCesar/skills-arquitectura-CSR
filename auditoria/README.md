# Auditoría: con qué se revisa cada entregable

Regla del flujo: nada se enseña para elegir sin pasar antes por esta revisión. El resultado se entrega como lista numerada (dónde, qué falla, cómo se corrige) y en la siguiente ronda se marca lo resuelto.

| Skill | Qué revisa | Se usó en |
|---|---|---|
| `anthropic-design/design-critique` | Jerarquía, composición, consistencia, legibilidad y si la pieza comunica lo que debe | Láminas, booklet, dibujos con contexto, visor de renders, sitio |
| `anthropic-design/accessibility-review` | Contraste de color, tamaño de letra, legibilidad al tamaño de impresión o pantalla | Láminas (90x60), booklet, gráficas de clima |
| `anthropic-design/design-system` | Que todo siga la misma identidad: paleta, letras, estilos de dibujo, sin valores sueltos | Ficha de identidad por proyecto, láminas contra booklet |
| `anthropic-design/ux-copy` | Títulos, rótulos, leyendas y textos cortos claros y consistentes | Rótulos de láminas, pies de imagen, nombres de páginas |
| `humanizador-personal` | Que los textos suenen escritos por una persona y no por IA | Memoria descriptiva, textos del sitio, guion del video |

## Revisiones propias (están dentro de las skills de trabajo)

- **Planos, lámina por lámina:** lista de 13 puntos en `skills/documentacion-tecnica-arquitectura/SKILL.md` (cotas, escala gráfica, ejes, plumas, achurados, niveles, nombres de locales, claves, pendientes, líneas guía, referencias entre láminas, sombras, coherencia).
- **Contra la ficha del proyecto:** datos únicos iguales en planos, láminas, booklet, presupuesto y textos; créditos; nota de IA. Está en `skills/proyecto-arquitectonico/SKILL.md`, paso 5.
- **Renders:** crítica externa con una sola imagen de todas las vistas (prompt en `docs/prompts.md`) y reglas de la skill de presentación.
- **Escolar o cliente:** contra la rúbrica o contra lo prometido en contrato.
