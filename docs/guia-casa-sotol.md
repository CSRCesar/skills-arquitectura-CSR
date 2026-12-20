# Guía paso a paso: cómo llegamos a los resultados finales de Casa Sotol

Esta guía explica, en orden, todo lo que se hizo para cerrar la presentación de Casa Sotol (diciembre de 2026): planos, presupuesto, renders, dibujos con contexto, lámina, booklet y textos. Está escrita para que cualquiera pueda repetir el proceso en su propio proyecto, con o sin Claude. En cada paso viene qué se busca, qué se necesita, cómo se hace, con qué valores, cómo se revisa y qué errores cometimos para que no los repitas.

**El proyecto de ejemplo:** casa de dos niveles en esquina dentro de un fraccionamiento en Santa Rosa Jáuregui, Querétaro. Terreno de 256.75 m², 285.31 m² construidos, muros de block con castillos y losas de vigueta y bovedilla. Su idea rectora es un patio a doble altura con un mezquite bajo domos que da luz y vista de naturaleza al interior.

**Software usado:** AutoCAD (plano original), Archicad 29 (modelo y planos), Twinmotion 2027.1 (renders), Photoshop/Illustrator (dibujos), Excel (presupuesto). Computadora con 16 GB de RAM.

**Tiempo total:** unos tres días de trabajo intenso, con muchas rondas en paralelo.

---

## Paso 0. Prepara el terreno antes de producir nada

**Qué se busca:** que todos (tú, tu equipo o la IA) trabajen con los mismos datos y las mismas reglas.

1. **Escribe un documento de contexto** de 1 a 2 páginas con:
   - Quién eres y para qué es el proyecto (escuela, cliente, portafolio).
   - Datos del proyecto: ubicación, terreno, m², sistema constructivo, presupuesto.
   - Autoría: qué hiciste tú y qué se hizo en equipo, y a quién se acredita (y a quién no).
   - Reglas de diseño: paleta con códigos de color, letras de títulos, de texto y de planos, palabras a usar ("Corte", no "Sección"), cómo van las personas en los dibujos, si las imágenes hechas con IA llevan nota.
   - Reglas de trabajo: qué no se publica, borra ni descarga sin tu sí; no inventar datos; trabajar siempre en copias.
   - Qué se hace en tu computadora (modelos, renders, exportaciones) y qué fuera de ella (textos, revisión, diseño gráfico).
2. **Haz una lista de "datos únicos"** que deben salir iguales en todo: nombre de calles, nombres de los locales, medidas clave (altura de barda, restricciones), número de regaderas, materiales por zona.
3. **Decide el orden por dependencias.** Lo que se usó aquí:
   1. Planos → 2. Presupuesto → 3. Renders → 4. Dibujos con contexto → 5. Lámina → 6. Booklet → 7. Textos y video → 8. Portafolio.
4. **Revisa tu computadora.** Con 16 GB de RAM, Archicad y Twinmotion no caben abiertos a la vez (Twinmotion pide unos 8 GB). Planea uno a la vez y cierra todo lo demás (navegador incluido) al renderizar.

**Errores que cometimos:**
- La meta de los renders cambió a medio camino (de "ultrarrealista" a "estética de revista o concurso"). Eso costó varias rondas. Fija la meta desde el inicio.
- El nombre de una calle, de dos locales y el número de regaderas no coincidían entre planos, lámina y booklet. Se descubrió hasta la auditoría final. Una sola lista de datos únicos lo evita.
- Regla que salió de ahí: **si el texto y la cota no coinciden, manda la cota.**

---

## Paso 1. Planos en Archicad (anteproyecto y ejecutivo)

**Qué se busca:** un juego de planos impecable en 90 x 60 cm: 6 láminas de anteproyecto y 26 de ejecutivo.

### 1.1 Prepara el modelo
1. Pasa el plano de AutoCAD a Archicad y modela muros, losas, escaleras, cancelería y terreno.
2. Trabaja siempre sobre una copia del archivo (`... - etapa 5 (planos).pln`) y guarda cada versión con número.
3. Si quieres que una IA arme las láminas por ti, instala una conexión directa con Archicad. En Archicad 29 se usa Tapir (complemento gratuito, no oficial: Opciones > Administrador de complementos > Agregar). Archicad 30 trae conexión oficial, pero solo en sus planes Collaborate y Max.

### 1.2 Arma las láminas
Juego de anteproyecto (AP): plantas, azotea, cortes, fachadas, fachadas restantes, perspectivas.
Juego ejecutivo (A, E, I): plantas arquitectónicas, azotea, cortes, fachadas (las cuatro), acabados, albañilería, puertas y ventanas, tabla de acabados, corte por fachada, escalera, estructurales y de instalaciones.

### 1.3 Revisa lámina por lámina con esta lista
Hazlo en cada versión y apunta los hallazgos en una lista numerada (lámina, problema, cómo corregir). En la siguiente ronda marca lo resuelto.

1. Cadenas de cotas exteriores completas en los 4 lados, y cotas interiores de locales y anchos de puertas.
2. Escala gráfica en cada vista, norte y rótulo completo.
3. Ejes con trazo que baja por cortes y fachadas.
4. Pluma de lo cortado claramente más gruesa que lo proyectado.
5. Achurados: concreto en cochera y andadores; tierra solo como franja, no un bloque lleno; terreno continuo en fachadas; terreno y relleno en cortes por fachada (las zapatas no deben flotar).
6. Niveles con prefijo y un solo criterio (N.P.T., N.L.A.L., N.P.). La azotea, igual en todas las vistas.
7. Nombres de locales a la misma altura y fuera de proyecciones punteadas. En estructurales e instalaciones, en gris claro para ubicarse.
8. Claves de acabados, puertas y ventanas presentes en el dibujo y en su tabla.
9. Pendientes con flecha hacia cada bajada pluvial; rampas con flecha, pendiente y niveles.
10. Líneas guía horizontales, agrupadas a un lado, sin cruzar muros; ningún texto tapa una cota o un nivel.
11. Marcas que digan en qué lámina está cada detalle, y referencias "ver lámina X" correctas después de renumerar.
12. Sombras de la planta de azotea suaves o fuera, porque es una vista técnica.
13. Coherencia con lámina, booklet, presupuesto y textos.

### 1.4 Cómo evolucionó
| Versión | Qué se corrigió |
|---|---|
| v1 | Juego completo pasado a Archicad |
| v2–v3 | Plumas, achurados y tipos de cota |
| v4 | 16 observaciones: cotas, ejes, cortado contra proyectado, niveles |
| v5–v8 | 29 observaciones: escala gráfica, flechas de pendiente, terreno en cortes por fachada, nombres en instalaciones |
| v9 | Aprobada |
| v10 | Decisiones finales: nombre de calle, barda de 3.75 m, 2 regaderas, "Oficina" y "Cuarto de servicio", piedra laja por dentro en sala, cocina y baño principal, peldaño a 1.5 cm del muro, tanque de gas y tablero de 20 espacios |
| v11 | Fachadas noroeste y suroeste nuevas y renumeración |

**Errores que cometimos:**
- Archicad se cerró a la mitad de una reconstrucción y al reabrir pidió "Abrir con acceso exclusivo". No es otro usuario: es el bloqueo que deja el cierre. Ábrelo tú con esa opción.
- Cada cambio de diseño (regaderas, laja, tanque) debe ir al mismo tiempo a planos y presupuesto, en la misma versión.

---

## Paso 2. Estructura, instalaciones y presupuesto

**Qué se busca:** un presupuesto creíble y una estructura e instalaciones preliminares coherentes con los planos.

1. **Estructura preliminar:** muros de carga de block con castillos, losa de vigueta y bovedilla, cimentación según un suelo supuesto. Escribe los supuestos. Para construir, la revisan y firman un DRO y los especialistas, y hace falta estudio de suelo.
2. **Instalaciones:** hidráulica (tinaco, cisterna, ramaleo), sanitaria (bajadas pluviales, albañal al 2 %, registros), eléctrica (circuitos balanceados por fase, tablero con espacios de reserva, salidas en jardín, acceso y terraza), gas (tanque de 300 L en azotea y ruta).
3. **Presupuesto por partidas** en Excel: preliminares, cimentación, estructura, albañilería, instalaciones, acabados, carpintería y herrería, cancelería, muebles fijos, exteriores e indirectos. Cada precio con fuente y fecha; marca los que son de referencia y faltan cotizar (aquí, por ejemplo, el tablero y el tanque se tomaron de una tienda de mejoras para el hogar).
4. Totales: $4,227,166 antes de IVA, $4,903,512 con IVA, unos $14,816 por m² antes de IVA.
5. **Para comunicar el costo sin dar el número exacto:** compara el costo de obra por m² contra el valor del terreno y de casas parecidas en la zona (portales inmobiliarios, con fecha). Resultado aquí: obra ≈ $4.9 M, obra + terreno ≈ $6.5–7.5 M, valor de mercado ≈ $7.0 M (mediana de $24,427/m² en un portal, noviembre de 2026).
6. Programa de obra por partidas y semanas, con ruta crítica.

**Error que cometimos:** la piedra laja interior (89 m²) se calculó desde la planta, no se midió en el modelo. Si se puede, cuantifica desde el modelo.

---

## Paso 3. Renders en Twinmotion

**Qué se busca:** 15 vistas finales a 3840 px con estética de revista de arquitectura.

### 3.1 Antes de empezar
1. Decide la meta: realista, editorial / revista o concurso.
2. Haz la lista de vistas: calle de día, calle al atardecer, esquina, aérea, jardín, acceso, entrada, sala, cocina, recámaras, patio con el árbol, noche.
3. Confirma el elemento protagonista. Aquí era el mezquite del patio. Revisa cuánto espacio real tiene: el hueco del patio solo dejaba 1.5 m libres hasta el domo, así que ningún árbol ancho de biblioteca cabía.

### 3.2 Ajustes base que funcionaron
- Motor: Path Tracer en calidad High, 8 a 12 rebotes, denoiser, fireflies ~30. Pruebas con 64–128 muestras a 1920 px; finales con 1024 muestras a 3840 px.
- Exposición manual fija (autoexposición apagada). Exposición local: altas luces 0.6–0.8, sombras 0.25–0.35.
- Balance de blancos: 5600–6500 K en exteriores, 5200–5500 K en interiores. Neutro, no naranja.
- Cámara: lente 35–40 mm en exteriores y 28–35 mm en interiores, verticales rectas, altura de 1.55–1.65 m (o más alta y abierta si te gusta así), formato 16:10.
- Viñeta, claridad y bloom bajos; destello de lente en 0.
- Desenfoque: en Twinmotion la apertura también oscurece la imagen (f/11 la bajó unos 7 pasos). Usa apertura baja o apaga el desenfoque.
- Twinmotion solo da sombra a las 50 luces más cercanas a la cámara.
- Girar el HDRI no mueve el sol: pon la dirección del sol a mano.

### 3.3 Luces de noche por capas
| Luz | Lúmenes | Temperatura |
|---|---|---|
| Acceso | 500–700 | 2700 K |
| Bañadores de muro | 700–1000 | 3000 K |
| Escalones | 100–180 | 2700 K |
| Vegetación | 250–400 | 2700 K |
| Plafón indirecto | 600–900 | 2700 K |

Bañadores hacia el muro y downlights hacia el piso. Nada en diagonal.

### 3.4 Materiales
Aplanado con relieve suave y variación de tono del 2–4 %; piedra con más relieve; madera con veta y variación entre piezas; concreto con agregado visible; vidrio que no funcione como espejo.

### 3.5 Rondas de mejora con crítica externa
En cada ronda:
1. Saca todas las vistas a 1920 px.
2. Arma una sola imagen con todas, numeradas (los chats gratuitos limitan los adjuntos).
3. Pídele a ChatGPT o Gemini una crítica con este prompt:
   > Te mando una sola imagen con [N] renders de una casa en [ciudad] hecha en Twinmotion con Path Tracer. Estos son los ajustes actuales: [tabla]. Quiero llegar a nivel [meta]. Para cada render: califícalo del 1 al 10, dime qué funciona, qué falla y qué valores exactos de Twinmotion cambiarías (texturas, entorno, luces, sombras, desenfoque, posproducción). Al final dame los 5 cambios que más suben la calidad, en orden.
4. Guarda la crítica en un archivo por ronda.
5. Aplica solo lo que tenga sentido. Varios números no correspondían a la escala de Twinmotion (por ejemplo, el sol en lux) o contradecían algo ya probado (sol grande contra sombras nítidas del árbol). Úsala como dirección.

| Ronda | Qué se hizo | Resultado |
|---|---|---|
| v1 | Renders originales | Quemados y lavados |
| v2 | 6 vistas de prueba (exterior e interior, de día, dorada y noche) con exposición manual | Primera crítica |
| v3 | Valores de la crítica | Calificación de 7.1 a 7.9, pero el árbol era un olivo, no un mezquite |
| v4–v7 | Mezquite modelado aparte (GLB), tronco inclinado, ramillas finas | Ya se lee como mezquite; las lamas del domo bloquean el sol directo a toda hora |
| v8–v9 | 24 vistas con ajustes por vista | Promedio 7.9 |
| v11–v12 | Tres estilos: A editorial cálido, B atmosférico nublado, C nocturno dramático + blanco y negro, con HDRI | Se quedaron A, C y los interiores de B |
| Propuesta propia | Archivo nuevo desde cero: vecinos en blanco maqueta, huizache y mezquites, cielo nublado | De aquí salió la cocina final |

### 3.6 Elegir los finales
1. Arma un visor por espacio: cada espacio con todas sus versiones numeradas lado a lado y una recomendada.
2. Elige por número de hoja. Es mucho más rápido que describir cambios.
3. Deja las vistas elegidas guardadas como escenas en un solo archivo de Twinmotion.
4. Haz tus retoques a mano en una copia del archivo.
5. Renderiza los finales a 3840 px con 1024 muestras.

### 3.7 Lo que se aprendió de los retoques a mano
Comparando antes y después: balance de blancos neutro; sol alto con sombras nítidas; sin personas ni mascotas; coches oscuros; vecinos blancos o grises; interiores de día con luz suave; sol que entra por domos y ventanas; exposición baja para que la ventana no se queme; texturas visibles; utilería sencilla; bañadores de fachada prendidos aun de día; cámaras más altas y abiertas.

**Errores que cometimos:**
- Usar un árbol de biblioteca distinto al del diseño (olivo en vez de mezquite). Confirma la especie antes del primer render.
- Abrir Twinmotion con poca RAM. Al reconstruir su biblioteca la agotó. Se resolvió copiando el índice de biblioteca de la versión anterior.
- Renderizar en 4K con 16 GB se cerraba seguido; 1920 px es estable para pruebas.

---

## Paso 4. Dibujos con contexto (cortes e isométricos)

**Qué se busca:** cortes e isométricos con calle, vegetación de la región, gente y terreno, que se vean como fotomontaje y no como caricatura.

### 4.1 Cómo evolucionó el estilo
1. Vector plano: rechazado ("caricaturesco").
2. Estilo Photoshop con degradados y pinceles: mejor, pero todavía caricaturesco.
3. **Collage sobre el render de corte de Twinmotion: aprobado.**

### 4.2 Receta del collage
1. Saca un render de corte del modelo (vista con plano de corte) y quítale el fondo.
2. Rellena lo cortado con poché sólido de color.
3. Quita toda la parte técnica: cotas, ejes, niveles, letreros del software y achurado del subsuelo.
4. Interiores amueblados y con textura.
5. Fondo propio del proyecto: papel granulado, cielo pintado suave, entorno real del lugar (usa Street View para la calle real). No repitas cerros, ciudades ni nubes entre proyectos.
6. Árboles recortados de especies de la región (aquí mezquite, huizache).
7. Personas blancas con contorno fino oscuro y líneas de ropa y cabello, a escala real (1.70 m), sin pisar muebles ni tapar pasos.
8. Autos de frente en cortes; en isométricos, autos blancos con contorno.
9. En isométricos todo lo agregado va plano y las casas vecinas asentadas en el terreno, sin flotar.
10. Aves para dar vida.
11. Si alguna parte se hizo con IA, nota pequeña "Imagen hecha con IA".
12. Entrega PSD por capas y siempre un JPG.

Crea tu propia biblioteca de recortes PNG (árboles, personas, autos, aves) a una escala fija (por ejemplo, 120 px por metro) y amplíala con cada proyecto.

### 4.3 Estilos de corte para elegir
Ya hechos: línea fina, muro en color con notas, noche, terracota invertido, materiales, acuarela, collage, serigrafía, lápiz, cartel.
Para explorar: corte fugado, axonometría seccionada, poché negro, cianotipo, bioclimático, habitado, renderizado, corte por fachada 1:20, urbano largo, maqueta seccionada. Busca ejemplos en las recopilaciones de cortes de ArchDaily.

---

## Paso 5. Lámina de presentación (90 x 60 cm)

1. Arma 2 o 3 opciones con jerarquía distinta. Aquí había A, B y C; C se descartó y ganó A.
2. Contenido mínimo: render principal (55–60 % de la zona de imágenes), concepto, plantas, corte, fachada, sitio y clima (climograma, recorrido solar, vientos), rótulo, norte, escala gráfica, programa, personas en blanco.
3. Texto alineado a la izquierda, nunca justificado (salían palabras cortadas). Letra legible al tamaño de impresión.
4. Cada ronda de renders genera una lámina nueva; no sobrescribas la anterior.
5. Exporta JPG para revisar y PDF a 90 x 60 para imprimir.

**Errores que cometimos:** un coche tapaba el número de la casa en el render principal; un crédito se leía como si la casa fuera en equipo cuando era solo el plan maestro del fraccionamiento.

---

## Paso 6. Booklet (memoria descriptiva, horizontal A4, 37 páginas)

**Orden que quedó:**
1. Portada (imagen a más de 2000 px; a 950 px se veía borrosa)
2. Índice
3. Ubicación: México > estado > zona, con nota si la ubicación exacta no es real
4. Sitio con lotes vecinos (se probaron 5 opciones de diagrama y 3 de casas vecinas)
5. Clima, sol y viento: isométrico a 45° más carta solar chica
6. Concepto
7. Programa y zonificación
8. Plantas
9. Cortes (dos por página) y fachadas (dos por página), en estilo terracota invertido, con el terreno y solo los nombres
10. Materiales
11. Estructura e instalaciones (resumen)
12. Costo aproximado
13. Renders
14. Créditos

**Reglas:** fondo blanco si se publica en línea; no repetir el mismo dibujo en dos páginas; letras de gráficas legibles al imprimir.

---

## Paso 7. Textos y guion del video

1. Pide los datos al autor (idea, nombre, programa) y **verifica cada dato** antes de escribirlo. Aquí lo del nombre de la planta sí se comprobó; lo de "las raíces del mezquite no dañan la estructura" no, así que se quitó.
2. Costo: usa el rango del paso 2.
3. Créditos según la ficha.
4. Que suene a persona: pasa los textos por el humanizador (`auditoria/humanizador-personal`).
5. Guion de video de 90 s sin voz: logo → aérea → llegada → acceso → recorrido interior siguiendo el concepto → noche → corte con áreas → textos clave → cierre con logo.

---

## Paso 8. Auditoría antes de mostrar cualquier cosa

Haz esto con cada entregable, antes de que alguien lo vea para elegir:

1. **Contra la lista de datos únicos:** calles, locales, medidas, materiales y créditos iguales en planos, lámina, booklet, presupuesto y textos.
2. **Diseño:** jerarquía y composición (design-critique), contraste y tamaño de letra (accessibility-review), identidad consistente (design-system), rótulos y textos cortos (ux-copy).
3. **Textos:** humanizador.
4. **Planos:** la lista del paso 1.3.
5. **Entrega la auditoría** como lista numerada y guarda la primera versión junto a la corregida para comparar.

Hallazgos de la auditoría final, como ejemplo: calle con dos nombres distintos; "Estudio" y "Lavado" en planos contra "Oficina" y "Cuarto de servicio" en lámina y booklet; portada borrosa; peldaño dibujado pegado al muro cuando el texto decía que no.

---

## Paso 9. Cierre

1. Junta los finales en una carpeta por entregable.
2. Escribe un reporte con: qué quedó aprobado y dónde está, la línea de versiones, las decisiones con fecha, referencias, prompts y lecciones.
3. Publica en tu portafolio solo lo aprobado.

---

## Referencias

- Epic Games: "Unreal Engine, RealityScan & the Epic ecosystem for Arch Viz, Part 1" y "Dressing up your scene with Twinmotion". De ahí: HDRI como cambio de ánimo, color grading con gradientes, verticales rectas, desenfoque con punto de enfoque, bloom sutil de noche.
- Crítica externa de renders: ChatGPT y Gemini (cuentas gratuitas, una imagen por ronda).
- Estilos de corte: recopilaciones de ArchDaily (cortes en perspectiva, axonometrías de vivienda) y Pinterest.
- Contexto urbano: Google Street View y Google Maps.
- Valor de zona: portales inmobiliarios con fecha.
- Conexión con Archicad: Tapir (Archicad 29) y la conexión oficial de Archicad 30.

## Diez lecciones

1. Fija el alcance y la meta al inicio.
2. Confirma los datos del diseño antes de representarlos.
3. Una sola lista de datos únicos para todos los entregables.
4. Un programa pesado a la vez si tu computadora es justa.
5. Muestra opciones lado a lado y elige por número.
6. Guarda cada versión; nunca sobrescribas.
7. Audita antes de mostrar.
8. La crítica de una IA externa sirve para dirección, no para números exactos.
9. Cada proyecto con su propia identidad gráfica.
10. Tus retoques a mano dicen más de tu gusto que cualquier descripción: compáralos y anótalos.
