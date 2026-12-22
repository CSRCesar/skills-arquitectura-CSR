---
name: presentacion-arquitectonica
description: Renders, video, dibujos con contexto, láminas, booklet y textos de un proyecto de arquitectura; pregunta meta, estilo e identidad antes de producir y audita antes de mostrar.
---

# Presentación arquitectónica: renders, dibujos, láminas, booklet y textos

Úsala cuando el alcance incluya imagen o comunicación de un proyecto. Si no existe ficha del proyecto, corre primero `proyecto-arquitectonico`. Español sencillo, sin términos de programación. Reglas: pide el sí del usuario antes de publicar, enviar, borrar, descargar o instalar; trabaja en copias con versión; no inventes datos.

## Antes de empezar (preguntas)
1. ¿Qué piezas? A) renders, B) video, C) dibujos con contexto, D) láminas, E) booklet, F) textos.
2. Meta de imagen: A) realista, B) editorial / revista, C) concurso. Hay que fijarla ya.
3. Programa de render: A) Twinmotion, B) Lumion, C) D5, D) otro; y dibujo: A) Illustrator, B) Photoshop, C) otro.
4. Vistas que importan (calle, esquina, aérea, acceso, sala, cocina, recámaras, patio, noche) y cuántas.
5. Gusto (con opciones): balance de blancos, hora del día, gente sí/no, coches, vecinos (realistas o maqueta blanca), formato (16:9, 16:10).
6. Referencias (3 a 5) y elemento protagonista que debe leerse (ej. el árbol del patio).
7. Identidad gráfica del proyecto (cada proyecto la suya, de la ficha): paleta, letras, estilo de dibujo, entorno.

## Renders (valores de Twinmotion; en Lumion y D5 usar el control equivalente)
1. **Pruebas chicas, finales grandes:** críticas a 1920 px; finales a 3840 px solo con aprobación.
2. **Receta base Path Tracer:** calidad High, 8–12 rebotes, denoiser, fireflies ~30; exposición manual fija (autoexposición apagada); exposición local (altas 0.6–0.8, sombras 0.25–0.35); WB 5600–6500 K exterior, 5200–5500 K interior; verticales rectas; viñeta y bloom suaves; lente 35–40 mm exterior, 28–35 mm interior; cámara a 1.55–1.65 m o más alta y abierta si el usuario lo prefiere.
3. **Ojo en Twinmotion:** la apertura del DOF también cambia la exposición (f/11 ≈ 7 pasos más oscuro): usar apertura baja o apagar DOF. Solo 50 luces dan sombra. Girar el HDRI no mueve el sol: dirección manual del sol.
4. **Noche por capas** (lm/K): acceso 500–700/2700, bañadores de muro 700–1000/3000, escalones 100–180/2700, vegetación 250–400/2700, plafón indirecto 600–900/2700. Bañadores hacia el muro, downlights al piso; nada en diagonal.
5. **Materiales con imperfección:** aplanado con relieve suave y variación de tono 2–4 %, piedra con más relieve, madera con veta y variación entre piezas, concreto con agregado, vidrio que no sea espejo.
6. **Vegetación de la región**, nunca especies genéricas. Si el árbol del diseño no existe en la biblioteca, modelarlo o buscar el más parecido y comprobar que cabe en el hueco real.
7. **Estilos de concurso** (si la meta lo pide): A editorial cálido, B atmosférico (nublado, neblina, desaturado), C nocturno dramático + B&N. HDRI como cambio de ánimo, color grading con gradientes, vecinos en blanco maqueta.
8. **Reglas:** nada tapa ventanas, accesos o pasos ni atraviesa muros; nada quemado; la ventana se ve hacia afuera.

**Ronda de crítica externa** (ChatGPT o Gemini, con permiso del usuario): una sola imagen con todas las vistas numeradas + tabla de ajustes actuales. Prompt:
> Te mando una sola imagen con [N] renders de [proyecto] en [ciudad], hechos en [programa] con [motor]. Ajustes actuales: [tabla]. Meta: [realista/revista/concurso]. Para cada render: nota del 1 al 10, qué funciona, qué falla y qué valores exactos cambiarías (texturas, entorno, luces, sombras, desenfoque, posproducción). Al final, los 5 cambios que más suben la calidad, en orden.

Usa la crítica como dirección, no como números exactos: revisa cada valor contra la escala real del programa y contra lo que ya se probó. Guarda la crítica en un .md por ronda.

**Elegir finales:** visor por espacio con todas las versiones numeradas y una recomendada; el usuario elige por número. Si el usuario retoca a mano, compara antes/después y anota su gusto para la siguiente vez.

## Video recorrido
Guion de 60–90 s sin voz: logo → aérea → llegada → acceso → recorrido interior siguiendo el concepto → noche → corte con áreas → textos clave → cierre con logo. Clips a 1920 px si la RAM es poca. Música sin derechos o la que dé el usuario.

## Dibujos con contexto (cortes e isométricos)
- Base: render de corte del modelo o el corte del plano.
- Estilo collage tipo Photoshop (no caricatura): poché sólido de color, interiores amueblados y texturizados, papel granulado, cielo pintado suave, árboles recortados de la región, aves.
- Quitar toda la parte técnica (cotas, ejes, niveles, letreros del software, achurado de subsuelo).
- Personas blancas con contorno fino y líneas de ropa y cabello, proporción real (1.70 m), sin pisar muebles. Autos de frente en cortes; en isométricos autos blancos con contorno.
- Fondo propio de cada proyecto (no repetir cerros ni ciudad). En isométricos, lo agregado va plano y las casas vecinas asentadas en el terreno.
- Entrega PSD por capas + JPG (el usuario puede no abrir PSD). Mantén una biblioteca PNG de recortes y amplíala.
- Ofrece estilos de corte para elegir: línea fina, muro en color con notas, noche, invertido, materiales, acuarela, collage, serigrafía, lápiz, cartel, fugado, axonometría seccionada, poché negro, cianotipo, bioclimático, habitado, corte por fachada 1:20, urbano largo, maqueta seccionada.
- Imagen hecha con IA lleva su nota pequeña.

## Láminas
- Arma 2–3 opciones con jerarquía distinta y recomienda una. Contenido mínimo: render principal (55–60 % de la zona de imágenes), concepto, plantas, corte, fachada, sitio y clima, rótulo, norte, escala gráfica, programa, personas en blanco.
- Texto alineado a la izquierda (no justificado, sin palabras cortadas). Letra legible al tamaño de impresión.
- Cada ronda de renders genera láminas nuevas sin tocar las anteriores.

## Booklet / memoria descriptiva
Orden sugerido: portada → índice → ubicación (México > ciudad > zona; si la ubicación no es real, nota) → sitio y vecinos → clima, sol y viento (isométrico + carta solar) → concepto → programa y zonificación → plantas → cortes y fachadas (dos por página) → materiales → estructura e instalaciones (resumen) → costo aproximado → renders → créditos. Fondo blanco si va a publicarse en línea. Imágenes en alta (la portada nunca a menos de 2000 px). No repetir el mismo dibujo en dos páginas.

## Textos
- Verificar cada dato que dé el usuario antes de escribirlo; si no se comprueba, quitarlo.
- Costo: si no quiere el exacto, comparar costo de obra por m² contra valor de terreno y casas parecidas en la zona, con fuente y fecha, y dar rango.
- Créditos según la ficha. Que suene a persona: pasar por una skill de humanizar si existe.
- Para cliente: lenguaje sin tecnicismos, beneficios del diseño y costo como lo pida la ficha.

## Auditoría antes de mostrar
Ficha del proyecto (datos únicos, créditos, nota de IA), skills de diseño (design-critique, accessibility-review, design-system), y coherencia: el mismo nombre de calle, locales y medidas en lámina, booklet, planos y textos.
