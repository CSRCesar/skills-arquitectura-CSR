---
name: proyecto-arquitectonico
description: "Arranca y dirige un proyecto de arquitectura (escolar o de cliente): entrevista a fondo, alcance a elegir, identidad propia, plan por dependencias y auditoría antes de mostrar."
---

# Proyecto arquitectónico: entrevista, alcance y plan

Úsala al empezar cualquier proyecto de arquitectura (escolar o de cliente real) o cuando pidan "ayúdame con mi proyecto" sin decir qué parte. Esta skill decide QUÉ se hace y en qué orden. Lo de imagen va en `presentacion-arquitectonica` y lo técnico en `documentacion-tecnica-arquitectura`. Está pensada para compartirse dentro de un despacho: no supongas nombres, rutas ni preferencias de una persona; pregúntalas.

Habla en español sencillo, frases cortas, sin términos de programación.

## Paso 1. Entrevista a fondo (antes de producir nada)

Haz la entrevista completa, por bloques, un bloque por mensaje. Cada pregunta lleva opciones para elegir (A, B, C...) y siempre la opción "otra" para responder libre. Si algo ya está en archivos del usuario, léelo y solo pide que lo confirme. No avances al plan hasta cerrar los cinco bloques; si una respuesta queda pendiente, márcala y sigue.

**Bloque A. El proyecto**
1. Tipo: A) escolar, B) cliente real, C) otro.
   - Escolar: materia, semestre, profesor, rúbrica o lista de entregables, fecha de entrega, si es individual o en equipo.
   - Cliente: nombre o razón social, necesidades, presupuesto del cliente, tiempos, qué se entrega por contrato, quién aprueba.
2. Uso: A) vivienda, B) comercio, C) equipamiento, D) urbano / fraccionamiento, E) otro.
3. Ubicación (dirección o coordenadas), terreno (m², orientación, A) esquina o B) medianero, colindancias, pendiente).
4. Programa por nivel y m² construidos (o metas de m² si aún no hay diseño).
5. Concepto en una frase y el elemento que no se puede perder (un árbol, un patio, una vista).
6. Sistema constructivo: A) muros de carga, B) marcos de concreto, C) acero, D) madera, E) mixto; materiales principales.

**Bloque B. Alcance.** Presenta el menú y pide que marque lo que quiere:
- Análisis de sitio (asoleamiento, vientos, clima, contexto, normativa)
- Anteproyecto / planos de gobierno
- Planos ejecutivos (arquitectónicos, albañilería, acabados, puertas y ventanas, escalera, cortes por fachada)
- Detalles constructivos
- Estructura preliminar (predimensionamiento, memoria)
- Instalaciones preliminares (hidráulica, sanitaria, eléctrica, gas)
- Presupuesto y programa de obra
- Renders
- Video recorrido
- Dibujos con contexto (cortes, isométricos)
- Láminas de presentación
- Booklet / memoria descriptiva
- Textos (memoria, presentación al cliente, portafolio)

**Bloque C. Meta y nivel** (por cada alcance marcado)
1. Para qué: A) entrega escolar, B) presentación a cliente, C) trámite de licencia, D) obra, E) portafolio.
2. Nivel: A) rápido, B) presentable, C) profesional de despacho. En renders: A) realista, B) editorial / revista, C) concurso. Fíjalo AL INICIO: cambiar la meta a medio camino cuesta rondas.
3. Fecha de entrega y formato: A) 90x60, B) doble carta / A3, C) A4 horizontal, D) PDF digital, E) impreso.
4. Referencias visuales (pide 3 a 5 imágenes o enlaces). Sirven para la estructura, no para copiar.

**Bloque D. Herramientas, normas y costos**
1. Software disponible y versión: A) Archicad, B) Revit, C) AutoCAD, D) SketchUp, E) Illustrator, F) Twinmotion, G) Lumion, H) D5, I) otro.
2. Si hay conexión directa a programas (Archicad con Tapir o MCP oficial, Twinmotion, Revit) y cuánta RAM tiene la computadora. Con 16 GB no corren dos programas pesados juntos: planear uno a la vez.
3. Reglamento: pregunta SIEMPRE cuál usar: A) reglamento de construcción del municipio del predio, B) Normas Técnicas Complementarias (CDMX) como referencia, C) el que pida la escuela o el profesor, D) otro. Pide también plan de desarrollo urbano / uso de suelo si es cliente real.
4. Método de cotizar: pregunta SIEMPRE: A) paramétrico por m² (rápido, para anteproyecto), B) precios unitarios con catálogo (BIMSA, Neodata, Opus u otro), C) cotizaciones de proveedores, D) Excel o base propia del despacho, E) mezcla. Y si el costo se muestra exacto o como rango.
5. Autoría y créditos: qué es de quién, a quién se acredita y a quién no, y qué va en el pie de los planos.

**Bloque E. Identidad y reglas de trabajo**
1. Cada proyecto lleva su PROPIA identidad gráfica. Propón 2 o 3 fichas de identidad para elegir (paleta de 5 colores con su uso, letra de títulos y de texto, letra técnica para planos, estilo de dibujo, entorno y vegetación del lugar). Saca la paleta del sitio, materiales y concepto, no de plantillas.
2. Reglas de diseño: palabras a usar o evitar, cómo van las personas en dibujos, si las imágenes hechas con IA llevan nota.
3. Qué necesita su sí: publicar, enviar, borrar, descargar o instalar siempre lo piden.
4. Cuánto decidir solo: A) mostrar opciones y que elija, B) decidir detalles de diseño y enseñar el resultado, C) aprobar cada paso.

## Paso 2. Ficha del proyecto

Escribe `0 - Ficha del proyecto.md` con: datos, programa, concepto, alcance con meta y fecha, software, reglamento, método de costo, autoría y créditos, identidad elegida, reglas de diseño y de trabajo, y una sección "Datos únicos" (calles, nombres de locales, medidas clave) que todos los entregables copian igual. Si dos fuentes no coinciden, manda la cota del plano; anótalo y pregunta.

No inventes datos. Si falta algo, dilo y márcalo pendiente. Cada decisión del usuario se agrega a la ficha con fecha en cuanto la diga.

## Paso 3. Plan por dependencias

Ordena el alcance para que lo de arriba destrabe lo de abajo. Orden típico:
1. Datos, sitio y normativa → 2. Modelo y planos → 3. Estructura e instalaciones → 4. Presupuesto → 5. Renders → 6. Dibujos con contexto → 7. Láminas → 8. Booklet → 9. Textos y video.

Marca qué se hace sin programas pesados (textos, revisión, diseño gráfico, investigación) y qué en la computadora con el software (modelos, renders, exportaciones). Si dos tareas usan programas pesados, van en serie y se avisa cuando uno se libera.

Muestra el plan como lista corta y arranca con lo que no dependa de nadie.

## Paso 4. Trabajo con versiones

- Nunca toques originales: trabaja en copias con número (v1, v2...). Guarda cada versión.
- Cuando haya que elegir, muestra opciones lado a lado con número (A/B/C o hoja 1, 2, 3) y una recomendada con su razón. Elegir por número funciona mejor que describir.
- Si el usuario no está y la decisión es solo de diseño (y la ficha lo permite), decide, mejora y guarda la primera versión junto a la nueva para que compare. Publicar, enviar o borrar siempre espera su sí.

## Paso 5. Auditoría antes de mostrar

Antes de enseñar cualquier entregable:
1. Contra la ficha: datos únicos iguales en planos, láminas, booklet, presupuesto y textos; créditos correctos; identidad respetada; nota de IA donde aplique.
2. Diseño: corre las skills de diseño disponibles (design-critique, accessibility-review, design-system) y, para textos, una de humanizar.
3. Técnica: la lista de `documentacion-tecnica-arquitectura`.
4. Escolar: contra la rúbrica. Cliente: contra lo prometido en contrato.
Entrega la auditoría como lista numerada (dónde, qué falla, cómo se corrige). En la siguiente ronda marca lo resuelto.

## Paso 6. Cierre

Escribe un reporte: qué quedó aprobado y dónde está, línea de versiones, decisiones con fecha, referencias, prompts que funcionaron y lecciones para el siguiente proyecto.
