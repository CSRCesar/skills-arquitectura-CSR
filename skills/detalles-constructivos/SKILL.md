---
name: "detalles-constructivos"
description: "Láminas de detalles constructivos (cimentación, PB/entrepiso, PA, azotea) desde una planta DXF; primero pregunta sistemas constructivos y datos del proyecto."
---

# Detalles constructivos por lámina (E-01 a E-04)

Genera las láminas estructurales/constructivas de una vivienda a partir de su planta arquitectónica (DXF), con cuantificación por elemento, en DXF + PDF. Se puede pedir una sola lámina ("/detalles-constructivos cimentación") o el juego completo. Responde siempre en español.

| Lámina | Contenido |
|---|---|
| E-01 / E-01A | Cimentación |
| E-02 / E-02A | Planta baja, entrepiso y escalera |
| E-03 / E-03A / E-03B | Planta alta, azotea, pretiles y muros de PA |
| E-04 | Corte por fachada, cuadro de elementos y niveles |
| A-01 (opcional) | Arquitectónico: plantas, cortes y fachada |
| BIM (opcional) | Modelo IFC4 + cuantificación |

## Fase 0. Preguntar antes de dibujar (obligatoria)

Nunca supongas el sistema constructivo. Los valores que aparecen abajo como "por defecto" son propuestas para que el usuario las confirme. Antes de cualquier dibujo:

1. Lee la planta base: capas, bloques, muros, vanos, ejes, cotas y niveles. Haz una lista de lo que encontraste: dimensiones generales, número de niveles, dobles alturas, escalera, cubos de luz, terrazas y bloques que no reconozcas.
2. Pregunta en tandas de hasta 4 preguntas con opciones para elegir. Pon la opción recomendada primero y explica en la pregunta qué viste en la planta. Si el usuario no contesta:
   - No elijas por él nada estructural: sistema constructivo, cimentación, datos del terreno, armados, concretos ni acero. Deja en espera las láminas que dependan de eso y avanza con lo demás (leer la planta, ejes, muros y vanos).
   - En lo que no afecta la estructura (formato, rotulación), usa el valor por defecto y anótalo como supuesto en la lámina y en el resumen.
3. Pregunta solo lo que aplique a las láminas pedidas, y no repitas lo que ya esté contestado o se vea en la planta.
4. Pregunta por todo bloque o símbolo ambiguo; no lo interpretes. Ejemplo: unas líneas en triángulo resultaron ser una ventana oscilobatiente, no escalones.

### A. Datos generales (siempre)
- Nombre del proyecto, ubicación y reglamento (p. ej. RCDQ Querétaro o NTC CDMX).
- Datos del cuadro de rotulación: escuela, materia, profesor, alumnos, fecha.
- Archivo base y carpeta de salida.
- Formato de lámina (por defecto 914.4×609.6 mm) y si se quiere también la versión de una sola lámina.
- Láminas o ejemplos de referencia para comparar.
- Concretos y acero: f'c de estructura (250) y de confinamiento (200), fy (4200), tipo de ARMEX.
- Muros: block de concreto 15×20×40, tabique rojo o concreto. Pregunta también el espesor y si son de carga.
- Niveles: NPT de cada planta, altura de entrepiso y altura de pretiles.
- Si quiere ver una vista previa antes de reemplazar archivos (por defecto sí, en cambios grandes).

### B. Cimentación
- Sistema: losa de cimentación con contratrabes, zapatas corridas de concreto o de mampostería, zapatas aisladas, o mixto.
- Datos de diseño: capacidad del terreno, profundidad de desplante, nivel freático, mejoramiento de suelo y plantilla.
- Qué columnas llevan zapata aislada y si llevan dado. El dado separa la zapata de la contratrabe; no deben verse unidas.
- Cadena de desplante, impermeabilización, firme y niveles de terraza o exteriores.
- Arranque de escalera: dado DA, apoyo en la losa.

### C. Planta baja y entrepiso
- Castillos: armado (ARMEX o varilla) y criterio. Por defecto van en esquinas, intersecciones, extremos libres, a cada 3 m como máximo y en jambas de vanos ≥ 1.0 m; donde el castillo coincide con la jamba se usa uno tipo K-2.
- Dalas: de desplante, de cerramiento y de liga en dobles alturas.
- Cerramientos: por defecto L = vano + 0.40 (20 cm de apoyo por lado). Puertas y ventanas se detallan por separado.
- Sistema de entrepiso: vigueta y bovedilla (peralte), losa maciza, losacero o reticular. También zonas macizas (baños, volados), bastones y apuntalamiento.
- Trabes: claros, apoyos y si llevan columnas.
- Escalera:
  - Tipo (recta, en L, en U) y material.
  - Número de huellas y peraltes, y medida de la huella.
  - Descanso o compensados en abanico.
  - Espesor de la rampa (constante en todos los tramos) y cómo se apoya en el arranque y la llegada.
- Dobles alturas, vacíos y barandales.

### D. Planta alta
- Muros de PA: si coinciden con los de PB o descansan sobre trabe o losa.
- Paso de castillos de PB a PA.
- Baños en PA: losa maciza para las instalaciones.
- Ventanas hacia cubos de luz y celosías.
- Elevación de muros de PA: hiladas, castillos, dalas, cerramientos.

### E. Azotea
- Sistema de losa y sentido de las viguetas.
- Pendientes, entortado, impermeabilizante, bajadas pluviales y gárgolas.
- Pretiles:
  - Altura en hiladas completas (múltiplos de 20 cm de block, p. ej. 3 hiladas = 0.60) más la dala de remate (p. ej. DR 15×15 con ARMEX 15×15-4).
  - Castillos de pretil.
- Tinaco o mueble de tinaco: ubicación, capacidad, muretes y losa.
- Cubos de luz (abiertos o con domo), tragaluces y equipos.

## Fase 1. Modelo de datos del proyecto

Pasa la planta a un módulo `model.py` con coordenadas en metros y origen en la esquina de ejes. Debe tener:
- Ejes.
- Muros por nivel `(x0, y0, x1, y1, tipo)`; el tipo distingue carga, celosía y pretil.
- Vanos y cerramientos.
- Castillos K-1 (puntos) y K-2 (rectángulos).
- Dalas, trabes y losas con sus huecos.
- Escalera, zapatas y contratrabes.

Todas las láminas, la cuantificación y el modelo BIM salen de este archivo; un cambio se hace una sola vez y aparece en todo.

Antes de dibujar los detalles, superpón el modelo sobre la planta base y revisa que coincidan muros, vanos y castillos. Los bloques de ventana de la base van sobre muros continuos.

## Fase 2. Contenido mínimo por lámina

Cada lámina lleva:
- Marco con cuadro de rotulación, clave, contenido, escala, simbología (estructural o arquitectónica) y tabla de revisiones (00, 01…).
- Planta a 1:50 (o 1:40 si cabe) con ejes, cotas, claves de elementos y marcas de corte.
- Detalles a 1:10 o 1:20 en cm, con armados, recubrimientos y escuadras.
- Notas generales.
- Nota visible: "Preliminar. No usar para construir sin revisión y firma de un DRO y del especialista en estructuras". Si no hay estudio de suelo, dilo también.
- Tabla de cuantificación de la lámina.

Dibuja los muros de block hilada por hilada, no con un sombreado.

- **E-01 Cimentación**
  - Planta: losa o zapatas, contratrabes, columnas, dados y anclas de castillos.
  - Cortes de contratrabe y de zapata, mostrando el dado entre zapata y contratrabe.
  - Elevación de contratrabes con zapatas, y detalle de arranque de escalera.
  - Cuadro de varillas y cuantificación.
- **E-02 Planta baja y entrepiso**
  - Planta de muros PB con castillos y jambas, planta de dalas y cerramientos, planta de entrepiso con sentido de viguetas.
  - Secciones de dalas, trabes y castillos, y elevación de trabes.
  - Escalera: planta, cortes longitudinales y transversales, detalle de llegada, losa de descanso y dala de apoyo.
- **E-03 Planta alta y azotea**
  - Plantas de muros PA, dalas PA y azotea. La azotea lleva:
    - Etiqueta SV/20 y modulación de viguetas.
    - Bastones y macizados.
    - Borde del cubo de luz.
    - Tabla de viguetas.
  - Planta y elevación de pretiles, detalle del mueble de tinaco.
  - Notas estructurales generales y especificación de apuntalamiento.
- **E-03B Detalles de azotea y muros de PA**
  - Corte B-B' de la losa de azotea.
  - Cerramiento de ventana y de puerta, por separado.
  - Elevación de muros de PA y paso de castillo.
  - Tabla de longitudes de desarrollo y traslape, con esquemas.
- **E-04 Corte por fachada y cuadro de elementos**
  - Corte por fachada: cimentación, muro, entrepiso, azotea y pretil, con todos los niveles.
  - Cuadro de elementos: clave, sección, armado, estribos, f'c y ubicación.
  - Tabla de niveles.

Compara contra el ejemplo de referencia si lo hay. Haz la lista de lo que falta y pregunta qué aplicar antes de agregarlo.

## Fase 3. Salidas

- DXF (R12) con capas por elemento (E-MUROS, E-CASTILLOS, E-DALAS, E-COTAS…) y PDF por lámina, más un PDF combinado.
- Versión de una sola lámina, si la pidieron. Al cambiar cualquier detalle, actualiza siempre las dos versiones (separada y de una lámina) y los PDF combinados. Antes de reemplazar, guarda la versión anterior con su número en `VERSIONES ANTERIORES\`; en la carpeta principal queda solo la vigente. No borres ninguna versión sin el sí del usuario.
- Para cambios grandes, muestra una vista previa (PNG) y espera el visto bueno antes de reemplazar.
- Si AutoCAD tiene el DXF abierto, el archivo está bloqueado. Pide cerrarlo (o ciérralo sin guardar, con permiso) antes de sobrescribir.
- Entrega en la carpeta del usuario y conserva la estructura `PDF\` y `VERSION UNA LAMINA\`.

## Fase 4. Verificación (antes de entregar)

1. Renderiza cada lámina y revisa a zoom que no se encimen textos, cotas, títulos y detalles.
2. Coherencia entre láminas:
   - Mismas claves, secciones y niveles en plantas, cortes, corte por fachada y cuadro de elementos.
   - Pretiles en hiladas completas.
   - Cerramientos de vano + 0.40.
   - Escalera con el número de huellas acordado.
3. Coherencia con la planta base: muros, vanos, ejes y áreas. Reporta las diferencias como preguntas, no las corrijas en silencio.
4. Revisa a mano que las cantidades de la cuantificación sean razonables.

## Extras opcionales

- **A-01 Arquitectónico (una lámina):**
  - Plantas PB y PA amuebladas.
  - Corte longitudinal, corte transversal y fachada principal, amueblados y con escala humana (figuras de 1.70 m).
  - Simbología arquitectónica, notas y cuadro de áreas.
- **BIM:**
  - No se puede crear un .pln. Genera un IFC4 a partir de `model.py`:
    - Niveles y retícula de ejes.
    - Muros con vanos rellenos por puertas y ventanas.
    - Losas con huecos, columnas, castillos, vigas, zapatas, escalera y espacios.
    - Psets con clave, armado y f'c, y cantidades Qto.
  - Valida el IFC con un lector propio y entrega la cuantificación en una hoja de cálculo.

## Cierre

Di en pocas líneas qué láminas se generaron, dónde quedaron, qué supuestos se tomaron y qué preguntas quedan abiertas. Recuerda que son preliminares y que las revisa y firma un DRO. No repitas el contenido de las láminas.