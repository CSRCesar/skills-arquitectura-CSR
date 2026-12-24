# Skills de arquitectura CSR

Un conjunto de skills para llevar un proyecto de arquitectura de principio a fin con Claude: desde la entrevista inicial y la elección del alcance hasta los planos, el presupuesto, los renders, las láminas y el booklet. Funcionan para proyectos escolares y para clientes reales.

Salieron de cerrar la presentación completa de una casa (Casa Sotol, Querétaro, diciembre de 2026). La skill de Archicad salió después, de modelar un edificio de usos mixtos. La guía paso a paso para repetir el proceso por tu cuenta, con valores, revisiones y errores que cometimos, está en [docs/guia-casa-sotol.md](docs/guia-casa-sotol.md).

## Cómo se usan

1. Empieza siempre con **proyecto-arquitectonico**. Te entrevista a fondo, con opciones para elegir, y arma la ficha del proyecto y el plan.
2. Según el alcance que elijas, sigue con **documentacion-tecnica-arquitectura** (planos, estructura, instalaciones, costos), con **modelo-bim-archicad** (modelo y láminas en Archicad) o con **presentacion-arquitectonica** (renders, video, dibujos, láminas, booklet, textos).
3. Antes de enseñar cualquier cosa, Claude la revisa con las skills de **auditoria/**.

Instalación y uso paso a paso: [docs/como-usar.md](docs/como-usar.md).

## Qué hay en la carpeta

```
skills-arquitectura/
├── README.md                         este archivo
├── skills/                           skills de trabajo
│   ├── proyecto-arquitectonico/          entrevista, alcance, ficha, plan y auditoría
│   ├── presentacion-arquitectonica/      renders, video, dibujos con contexto, láminas, booklet, textos
│   ├── documentacion-tecnica-arquitectura/  planos, estructura, instalaciones, presupuesto, programa de obra
│   ├── modelo-bim-archicad/              de planos DWG o PDF a modelo y láminas en Archicad, con guiones
│   ├── detalles-constructivos/           láminas de detalles desde una planta DXF
│   ├── iluminacion-materiales-archviz/   luz y materiales de render en Blender
│   ├── recorrido-arquitectonico-blender/ video recorrido en Blender
│   └── sketchup-a-blender-render/        pasar un modelo de SketchUp a Blender y renderizar
├── auditoria/                        skills con las que se revisa todo antes de mostrarlo
│   ├── README.md                         qué revisa cada una y cuándo se usa
│   ├── humanizador-personal/             que los textos suenen a persona
│   └── anthropic-design/                 design-critique, accessibility-review, design-system, ux-copy (Apache 2.0)
├── docs/
│   ├── guia-casa-sotol.md                guía paso a paso del proyecto que dio origen a todo
│   ├── como-usar.md                      instalación y flujo de trabajo
│   └── prompts.md                        prompts que funcionaron
└── plantillas/
    └── ficha-del-proyecto.md             la ficha que llena la entrevista
```

## Reglas de trabajo

Estas reglas van completas en `proyecto-arquitectonico`, que es por donde se empieza. Las demás skills traen las que les tocan; si usas una sola por separado, dile a Claude que siga esta lista.

- Español sencillo, sin términos de programación.
- Nada se publica, envía, borra, descarga ni instala sin el sí del usuario.
- No se inventan datos; lo que falta se marca como pendiente.
- Se trabaja en copias con versión (v1, v2...) y nunca sobre los originales.
- Cada proyecto lleva su propia identidad gráfica.
- Siempre se pregunta qué reglamento usar y con qué método cotizar.
- La estructura, los detalles constructivos y las instalaciones son preliminares: para construir las revisan y firman un DRO y los especialistas.

## Créditos y licencias

- Skills de `skills/` y `auditoria/humanizador-personal/`: CSR (github.com/CSRCesar). El humanizador se basa en la guía "Signs of AI writing" de Wikipedia (WikiProject AI Cleanup), adaptada al español.
- `auditoria/anthropic-design/`: copia de las skills del plugin "design" de Anthropic, del repositorio público [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins), bajo licencia Apache 2.0 (ver su `LICENSE`). No se modificaron.
- Todo lo demás de este repositorio (skills propias, guía, prompts y plantillas) se comparte bajo la licencia [Creative Commons Atribución 4.0 (CC BY 4.0)](LICENSE): puedes usarlo, copiarlo y adaptarlo, incluso con fines comerciales, siempre que des crédito a CSR (github.com/CSRCesar) y enlaces a la licencia.
