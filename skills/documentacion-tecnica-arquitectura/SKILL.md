---
name: documentacion-tecnica-arquitectura
description: Planos de gobierno y ejecutivos, estructura e instalaciones preliminares, presupuesto y programa de obra de un proyecto de arquitectura; pregunta datos y criterios, y audita lámina por lámina.
---

# Documentación técnica: planos, estructura, instalaciones y costos

Úsala cuando el alcance incluya planos, estructura, instalaciones, presupuesto o programa de obra. Si no existe ficha del proyecto, corre primero `proyecto-arquitectonico`. Español sencillo. Para láminas de detalles constructivos existe la skill `detalles-constructivos`. Reglas: pide el sí del usuario antes de publicar, enviar, borrar, descargar o instalar; trabaja en copias con versión; no inventes datos.

## Antes de empezar (preguntas)
1. ¿Qué juegos? anteproyecto / gobierno / ejecutivo / estructural / instalaciones / presupuesto / programa de obra.
2. Formato y escala: tamaño de lámina (90x60, doble carta), escalas por vista, rótulo propio o de la escuela, quién firma y qué créditos van en el pie.
3. Software y archivo base: A) Archicad (PLN), B) Revit (RVT), C) AutoCAD (DWG), D) SketchUp (SKP); y si hay conexión directa (Archicad: Tapir en AC29, MCP oficial en AC30 Collaborate/Max).
4. Reglamento: pregunta SIEMPRE cuál usar: A) reglamento de construcción del municipio, B) NTC de la CDMX como referencia, C) el que pida la escuela, D) otro; más uso de suelo si es cliente real. Y si es académico o para construir. Si es para construir, la estructura e instalaciones deben revisarlas y firmarlas un DRO y especialistas; falta estudio de suelo si no lo hay.
5. Datos únicos: nombres de calles, locales, niveles, medidas clave. Si texto y cota no coinciden, manda la cota (confirmar con el usuario).
6. Método de cotizar: pregunta SIEMPRE: A) paramétrico por m², B) precios unitarios con catálogo (BIMSA, Neodata, Opus u otro), C) cotizaciones de proveedores, D) base propia del despacho, E) mezcla. Si incluye IVA, indirectos y utilidad, y si se muestra exacto o como rango.

## Planos
- Trabaja en una copia del modelo. Arma las láminas con guiones reproducibles cuando haya conexión directa, para reconstruirlas en cada versión.
- Un programa pesado a la vez si la RAM es poca. Si el programa se cierra a medias y pide "acceso exclusivo", es el bloqueo del cierre: pedir al usuario que lo abra.
- Antes de proponer muebles, vegetación, niveles o límites, revisa los planos originales del usuario: si ya los traen, eso manda. Lo que sea propuesta tuya, dilo.
- Respeta los cambios que el usuario hizo en el modelo: lee el archivo vivo, guarda un respaldo antes de cada ronda, pídele que no lo edite mientras trabajas y avísale al terminar.
- Cada versión con número (v1, v2...) y PDF completo por juego.

**Para ir rápido (menos rondas):**
1. Pide todo en un solo mensaje al inicio: planos vigentes, rúbrica, pie de plano y sus datos, material de fachada, con o sin personas, impresión en grises.
2. Pide también al inicio los permisos que harán falta (carpeta, cerrar y reabrir el programa) y que se cierren otros programas pesados como Blender. Revisa la vigencia de la licencia.
3. Extrae de una sola vez lo que ya traen los planos originales: muros, muebles, vegetación, autos, banquetas, niveles y límite del predio.
4. Aplica la lista de auditoría completa al modelo ANTES de publicar la primera versión; no esperes a que el usuario encuentre los errores. Detecta choques y cruces con un guión, no a ojo.
5. Junta las correcciones del usuario en una sola ronda y publica al final.
6. Publica solo las láminas que cambiaron, por partes, y une el PDF. Mide la memoria libre y guarda antes. Deja para el final lo pesado: paneles calados, sombras y fachadas.
7. Reutiliza los guiones, el pie de plano y los símbolos de proyectos anteriores en lugar de rehacerlos.

**Lista de auditoría (lámina por lámina):**
1. Cadenas de cotas exteriores completas en los 4 lados; cotas interiores de locales y anchos de vanos.
2. Escala gráfica en cada vista; norte; rótulo completo.
3. Ejes con trazo que baja por cortes y fachadas.
4. Pluma de lo cortado más gruesa que lo proyectado; lejanía más ligera.
5. Achurados: concreto en cochera y andadores; tierra solo como franja, no bloque lleno; terreno continuo en fachadas; terreno y relleno en cortes por fachada (zapatas no flotan).
6. Niveles con prefijo y criterio único (N.P.T., N.L.A.L., N.P., N.B.); azotea siempre con el mismo prefijo en todas las vistas.
7. Nombres de locales a la misma altura y fuera de proyecciones; en estructurales e instalaciones en gris claro para ubicar.
8. Claves (acabados, puertas, ventanas, detalles) presentes en el dibujo y en su tabla.
9. Pendientes con flecha hacia cada bajada; rampas con flecha, pendiente y niveles.
10. Líneas guía horizontales, agrupadas a un lado, sin cruzar elementos; textos que no tapan cotas ni niveles.
11. Marcas de corte o detalle que digan en qué lámina está cada detalle; referencias "ver lámina X" correctas tras renumerar.
12. Sombras de planta suaves o fuera en vistas técnicas.
13. Coherencia con lámina, booklet, presupuesto y textos (calle, locales, m², materiales).
14. Muros unidos en esquinas y en T, en todos los niveles; en Archicad las líneas de referencia deben tocarse.
15. Sin cruces entre elementos: cristales o canceles con columnas, escalera con fachada, losas, barandales. Separar los errores de los apoyos normales de obra.
16. La losa cubre todo el contorno del nivel de abajo; señalar volados o esquinas sin columna para revisión estructural.
17. Sótanos: tierra alrededor del muro perimetral y proyección punteada de la planta de arriba, legible y con rótulo.
18. Planta baja y conjunto: banquetas continuas, con hatch distinto al del césped; árboles y arbustos; niveles que respeten el terreno real; accesos de autos sin escalón (rampa si hay desnivel).
19. Azotea: contexto en línea tenue y bajadas pluviales.
20. Muebles en todas las plantas tipo, sin chocar con muros, columnas ni canceles, sin estorbar la entrada ni la circulación; revisar también el giro de puertas y regaderas.
21. Cortes y alzados ambientados según aplique: muebles en lo cortado, personas para dar escala, autos, vegetación, terreno y contexto.
22. Lo cortado con relleno gris y las fachadas con sombras; todo legible impreso en negro o escala de grises.

Entrega: lista numerada (lámina, problema, cómo corregir) y, en la ronda siguiente, qué quedó resuelto.

## Estructura e instalaciones (preliminar)
- Predimensionamiento académico: claros, sistema (muros de carga, losa de vigueta y bovedilla, marcos), cimentación según el suelo supuesto. Declara supuestos.
- Instalaciones: hidráulica (tinaco, cisterna, ramaleo), sanitaria (bajadas BAP, albañal al 2 %, registros), eléctrica (circuitos balanceados por fase, tablero con espacios de reserva, salidas exteriores en jardín, acceso y terraza), gas (tanque y ruta).
- Todo lleva la nota de que es preliminar y requiere revisión y firma de DRO y especialistas.

## Presupuesto y programa de obra
1. Usa el método elegido. Paramétrico: costo por m² por tipo de espacio con fuente y fecha. Precios unitarios: cuantifica desde el modelo (Archicad o Revit) cuando se pueda; si sale de la planta, dilo.
2. Partidas: preliminares, cimentación, estructura, albañilería, instalaciones, acabados, carpintería y herrería, cancelería, muebles fijos, exteriores, indirectos.
3. Cada precio con fuente y fecha; marca cuáles son de referencia y faltan cotizar.
4. Totales antes y con IVA, y costo por m².
5. Programa de obra por partidas y semanas, con ruta crítica.
6. Si el costo se comunica como rango: compara costo de obra por m² contra valor de terreno y de casas parecidas en la zona (portales inmobiliarios, fecha) y da obra, obra + terreno y valor de mercado.
7. Cualquier cambio de diseño (regaderas, tanque, laja) se refleja en presupuesto y planos en la misma versión.
