---
name: "iluminacion-materiales-archviz"
description: "Afina iluminación (balance de blancos, temperatura y jerarquía de luces) y materiales de un render arquitectónico en Blender para tarde y noche, y revisa los renders contra un brief."
---

# Iluminación, materiales y revisión de renders arquitectónicos (Blender/Cycles)

Para cuando el usuario pide “mejorar los renders”, “quitar lo naranja”, “versión tarde y noche”, una “segunda fase de visualización” o entrega un brief de corrección. Se apoya en la skill `sketchup-a-blender-render` (MCP de Blender, timers, colas).

## 0. Antes de tocar nada
- Trabajar sobre una copia del `.blend` (`save_as` con nombre de fase).
- Leer el brief y convertir sus restricciones en una lista de verificación. Típicas: **no cambiar cámaras/encuadres, geometría, materiales por otros, diseño de luminarias, motivos gráficos, logotipos ni identidad; no inventar decoración.** Todo ajuste debe ser de valores, no de diseño.
- Si faltan espacios en la lista de entregables, revisar las escenas/cámaras existentes y agregarlas (preguntar solo si hay dos cámaras candidatas).

## 1. Color general (exceso de naranja)
- Causa habitual: balance de blancos muy alto (p. ej. 5200 K) sobre luces de 2700 K.
- En Blender, `view_settings.white_balance_temperature` = temperatura del iluminante que se neutraliza: **más bajo = imagen más fría**.
- Valores que funcionaron: tarde 4100–4500 K (4500 si se ve fría/azulada), noche ~3050 K, cocina un poco más neutra; tinte ~2.
- Sol de tarde: elevación ~12°, energía ~3.6, ~4300 K, ángulo 1.6°; cielo 0.65. Noche: sol oculto, fondo azul muy oscuro (0.006, 0.010, 0.024).
- Look: AgX Medium High Contrast. Revisar que los muros claros se vean de su color real.
- Si la tarde queda azulada por el cielo que entra por telas o patios, subir el balance de blancos solo en esas cámaras.

## 2. Jerarquía de luz
- Social/comedores 2700–3000 K; cocina/trabajo 3500–4000 K (más intensa, neutra); baños ~3000 K.
- **No todas las luminarias iguales:** variar la intensidad por pieza (ruido por objeto que multiplique la fuerza de emisión 0.65–1.3×) y en luces puntuales (energía aleatoria en un rango, temperatura ±100 K).
- Bajar retroiluminaciones que compiten: figuras/relieves ~1.3, resplandor de mostrador ~0.3–0.55, nichos ~0.12–0.45, pantallas de proyección ~0.2–0.7. Las tiras LED deben leerse como resplandor rasante, no como bloque blanco.
- Luces Blackbody para la temperatura; luces puntuales dentro de lámparas decorativas en vez de hacer emisivo el material de la pantalla.

## 3. Materiales (refinar sin sustituir)
- **Barro / cerámica:** variación de cocción con ruido en coordenadas de objeto → Hue/Saturation/Value ±8–14 % y ligero cambio de tono; rugosidad variable.
- **Piedra (conchuela, caliza):** subir fuerza de normal (~2) y bump (0.5–0.95); oscurecer poros con un multiply.
- **Terrazo:** capa de agregados con Voronoi (escala ~70) y rampa constante; rugosidad 0.16–0.32.
- **Textiles en techo:** translucidez ~0.55 y trama con dos Wave Texture a escala alta (~900) como bump.
- **Muros/aplanados:** bump mineral 0.45–0.55.
- **Madera de logotipos:** respetar el contraste pedido (p. ej. logo en madera clara sobre fondo oscuro) con proyección box y multiplicadores de color.

## 4. Producción
1. Pruebas al 25 % de todas las imágenes (24–48 muestras) → hoja de contacto → corregir.
2. Final 4K (3840×2160), 384 muestras, umbral adaptativo 0.01, OIDN ACCURATE, persistent data; cola con timer y JSON de avance; ~4 min por imagen con GPU.
3. Nombres: `NN ESPACIO - TARDE 4K.png` / `NN ESPACIO - NOCHE 4K.png` en una subcarpeta de la fase.

## 5. Revisión contra el brief (obligatoria antes de entregar)
Para cada imagen, a resolución reducida y con recortes al 100 %:
- ¿Colores reales? ¿Quedó fría o naranja? (comparar tarde vs noche del mismo espacio).
- ¿Algo quemado? (porcentaje de píxeles >250; pantallas, figuras, mostradores, ventanas).
- ¿Jerarquía visible? ¿Cocina neutra frente a comedor cálido?
- ¿Logo y textos legibles y sin deformar?
- ¿Se respetaron todas las restricciones del brief (cámaras, geometría, sin elementos nuevos)?
Corregir y volver a renderizar solo las imágenes afectadas. Entregar los PNG individuales + hoja de contacto, con un resumen corto de qué cambió y qué quedó pendiente o a criterio del usuario.