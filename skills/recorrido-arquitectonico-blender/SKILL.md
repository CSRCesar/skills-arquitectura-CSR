---
name: "recorrido-arquitectonico-blender"
description: "Produce un recorrido arquitectónico animado en Blender (tomas por espacio, render por tomas, montaje con disolvencias, música y logo, MP4 y versión vertical) desde un modelo ya preparado."
---

# Recorrido arquitectónico animado (Blender + Cycles)

Usar cuando pidan un video/recorrido/walkthrough de un proyecto ya montado en Blender. Se apoya en `sketchup-a-blender-render` (MCP, timers) y conserva la iluminación vigente (p. ej. golden de la última fase) en una copia del `.blend` (`... - RECORRIDO N.blend`).

Los tiempos y valores salieron de una sola computadora: confirma versión de Blender, tarjeta gráfica y carpeta de trabajo, y haz la prueba de velocidad antes de prometer tiempos. Si no tienes alguna herramienta mencionada, usa el equivalente o pide al usuario que haga ese paso. Pide su sí antes de descargar, instalar, publicar, enviar o borrar algo.

## 1. Conocer el modelo antes de diseñar
- Listar cámaras existentes (posición, dirección, lente) y bounding boxes por material → ubicar cada espacio.
- Plano rápido: rejilla de raycasts hacia abajo (≤ ~20 k rayos por llamada) con material/altura → PNG con cuadrícula en metros.
- Medir pasillos y puertas con rayos horizontales a 1.6 m (anchos, vanos).
- **Adaptar el guion a lo que existe**: si el brief menciona escaleras, azoteas o elementos que no están, no inventarlos; avisar y reordenar. Preguntar solo decisiones de contenido reales (p. ej. personas sí/no).

## 2. Tomas (una cámara por espacio)
- Spec en JSON: `{n, dur, dof?, cocina?, mt?, k:[[t_seg, ojo xyz, objetivo xyz, lente], ...]}`; constructor en el namespace que crea cámara + empty objetivo (Track To, up Y), keyframes Bézier AUTO_CLAMPED (las repeticiones = pausas con ease) y marcador de cámara por toma.
- Reglas: altura de ojo 1.60 m caminando, 1.20–1.25 m en comedores; 24–28 mm generales, 35–50 mm detalles con DOF f/4 enfocado al objetivo; pausa 2–3 s al entrar; objetivo a altura de ojo (verticales rectas); ningún encuadre dominado por un muro liso.
- Giros: insertar un objetivo intermedio a 45° para que la velocidad angular sea uniforme.

## 3. Verificación numérica (antes de renderizar)
- Por toma y cada 2–3 fotogramas: distancia mínima a geometría (rayos en 12 direcciones + arriba/abajo) y velocidad angular.
- Objetivo: ≥0.6 m de muros (en puertas angostas, pasar por el centro) y ≤ ~1°/fotograma (≈25°/s). Corregir y repetir.
- Previas: render al 25 %, 24 muestras, en keyframes y puntos medios → hoja de contacto armada en Blender (numpy) → revisar composición.

## 4. Render
- Prueba de velocidad a 1080p: con 32 muestras, rebotes reducidos (máx 6, difusos 3, glossy 3, transmisión 6) y OIDN FAST la calidad fue igual a 128 muestras. Desactivar motion blur por objeto (`ob.cycles.use_motion_blur=False` salvo cámaras) y usar obturador 0.35.
- **Renderizar en modo animación por toma** (`render(animation=True)` con el rango de la toma): ~6.4 s/fotograma vs ~9 s fotograma a fotograma. JPEG 95 en `frames/<toma>/f_####.jpg`, `use_overwrite=False` + `use_placeholder=True` para poder reanudar.
- Cola con timer: por toma → exposición → rango → animación → log JSON; al final el fotograma del logo (still a 96–128 muestras) y guardar.
- **Exposición:** comprobar que la medición automática varía entre tomas; si devuelve siempre el tope, sustituir la función en el namespace por valores fijos por cámara (interiores ~2.4 con AgX, exteriores con cielo ~1.3–1.5). Revisar fotogramas de cada toma conforme terminan (con revisiones programadas, si la sesión lo permite; Blender no responde por MCP mientras renderiza).
- Si se reconstruyen las cámaras, volver a crear las auxiliares (p. ej. la del logo).

## 5. Música
Pieza instrumental tranquila generada con numpy/scipy (guitarra Karplus-Strong en arpegios 3/4 ~66 BPM, marimba pentatónica ocasional, pad suave, reverb por convolución), con la duración exacta del montaje y fundidos; luego `acompressor` + `loudnorm` (I=−18) con ffmpeg y FLAC para subirla a la PC.

## 6. Montaje (VSE en una escena nueva)
- Tiras de imagen por toma en canales ascendentes, solapadas 12 f; la entrante con `blend_type='ALPHA_OVER'` y `blend_alpha` 0→1 en el solape (disolvencia). Fundido de entrada 24 f, fundido a negro 48 f al final, 12 f de negro, logo 4.5 s (in 24 f / out 36 f), música desde el fotograma 1.
- **Imprescindible:** la escena de montaje en `view_transform='Standard'`, look None, exposición 0. Si queda en AgX, los JPG se tonemapean dos veces y el video sale oscuro y apagado.
- Salida: `media_type='VIDEO'` antes de `file_format='FFMPEG'`; MPEG4/H264 calidad alta, AAC 192k. Render con timer. Verificar con ffprobe (duración, nº de fotogramas, audio) y fotogramas sueltos.

## 7. Derivados para redes (con ffmpeg, sin volver a Blender)
- **Vertical 9:16:** recorte 608×1080 → 1080×1920 (lanczos + unsharp suave) con posición x por toma como expresión por tramos que se desliza durante las disolvencias; el logo final completo sobre fondo difuminado y oscurecido de la misma imagen.
- **Collage 4:5 (1080×1350):** marco PNG con ventanas redondeadas (PIL, Montserrat) sobre: resumen de ~30 s (9 clips de 4 s con `xfade` de 0.5 s) arriba, renders que se funden tarde→noche abajo, recuadro con el logo y texto al pie; música con fundidos; más una portada fija en JPG.

## Entrega
Entregar al usuario el MP4 horizontal y los derivados, con copia en la carpeta del proyecto. Si no se puede copiar directo a su computadora, decirle dónde quedó cada archivo. Resumir el orden de tomas, las adaptaciones al guion y lo pendiente a criterio del usuario.