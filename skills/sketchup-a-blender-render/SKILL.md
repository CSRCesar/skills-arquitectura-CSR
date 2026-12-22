---
name: "sketchup-a-blender-render"
description: "Pasa un modelo de SketchUp (.skp) a Blender y lo renderiza con las cámaras de sus escenas, trabajando siempre sobre una copia. Úsala cuando pidan render o exportar SketchUp a Blender."
---

# SketchUp → Blender → Render (en la PC del usuario, Windows)

Flujo probado con SketchUp 2024 + Blender 5.3 en Windows, desde una sesión de Claude enlazada a la computadora. Se probó en una sola máquina: antes de empezar, confirma sistema, versiones, idioma de los programas, tarjeta gráfica y carpeta de trabajo. Los nombres de herramientas de abajo (`device_*`, `computer_*`, `mcp__*`) son los de esa sesión; si no los tienes, usa el equivalente o pide al usuario que haga ese paso. Prioridad de herramientas: **MCP de Blender** (`mcp__remote-devices__Blender__execute_blender_code`) para todo lo de Blender; **computer use** solo para SketchUp (Consola Ruby) o como respaldo si el MCP no está activo.

## Reglas del usuario
- **Pedir su sí antes de descargar, instalar, publicar, enviar o borrar algo.** Eso incluye texturas y complementos.
- **Nunca editar el modelo original.** Ordenar primero la carpeta, crear una copia del .skp en una carpeta nueva y trabajar SOLO sobre la copia. No guardar la copia en SketchUp tras cambiar de escena.
- Estructura de carpeta usada:
  - `01 DOCUMENTOS` (pdf, ai) · `02 PLANOS DWG` (dwg, bak) · `03 SKETCHUP ORIGINALES` (skp, skb)
  - `04 RENDER BLENDER - <MODELO>` → copia `.skp`, `.blend`, `renders/`, `exportacion/`, `texturas_pbr/`
  - Cada versión nueva en su carpeta: `05 RENDER BLENDER - <MODELO> (v2 fecha)`, `06 ... V3`, etc.
  - Cambios grandes sobre un .blend existente: `save_as` a un archivo nuevo (p. ej. `... - FASE 2.blend`) y trabajar ahí.
  - Dejar en su lugar `iluminaciones/` (IES, mapas) y `ErrorReports/` para no romper rutas.
- Entregar imágenes individuales; las hojas de contacto son solo vista previa.

## MCP de Blender (forma preferida)
- Requiere el addon MCP de Blender activo (servidor localhost:9876, arranca al abrir Blender). Si no responde, pedir al usuario que abra Blender con el addon.
- Cada llamada debe hacer `import bpy` y devolver `result = {dict}` (no lista).
- **Límite ~140 s por llamada.** Lo largo (renders, colas, raycasts masivos) va en `bpy.app.timers.register(tick)`, con cola y funciones guardadas en `bpy.app.driver_namespace`; el avance se escribe en un JSON en disco y se revisa con `device_list_dir` / `device_stage_files` + Read.
- Mientras Blender renderiza, las llamadas MCP expiran: **no reintentar**. La llamada queda en cola y se ejecuta entre tareas del timer (sirve para cambiar funciones del namespace entre tomas/imágenes).
- `scene.ray_cast` sobre la escena completa es lento: ≤ ~20 k rayos por llamada.
- Para esperar, `sleep` en Bash (con parámetro `timeout` si pasa de 120 s) o `send_later` para revisiones de varias horas.

## Lecciones clave (evitan horas perdidas)
1. **Sin terminal en la PC:** operaciones de archivo (mover, copiar, verificar hash) con Python en Blender; exportaciones con la Consola Ruby de SketchUp (Extensiones → Desarrollador → Consola Ruby).
2. **Formato de intercambio = OBJ.** Blender 5 ya no importa Collada (.dae) y SketchUp exporta FBX en ASCII, que Blender rechaza ("Los archivos FBX de tipo ASCII no están soportados"). OBJ importa en ~1 s con todas las texturas.
3. **No usar `bpy.ops.wm.read_homefile()` dentro de un script**: corta la ejecución. Para limpiar, borrar objetos con `bpy.data.objects.remove`.
4. **Al corregir un script, comprometerlo con un NOMBRE NUEVO** (`device_commit_files` puede escribir la versión vieja si el nombre se repite).
5. **Rutas con Ñ:** en los comandos pegados usar `glob` con comodín en lugar de la Ñ (`DISE*O`). Dentro de los .py/.rb (UTF-8) la Ñ funciona.
6. **Exposición automática** (render pequeño → luminancia percentil 55 → exposición con tope y protección de altas luces): verificar que cambie entre cámaras. Si devuelve siempre el tope o los mismos números, está leyendo una imagen vieja (archivo temporal no sobrescrito por `use_overwrite=False`, imagen en caché). Si falla, usar valores fijos por cámara y registrarlos en un log.
7. **Materiales “*_Emissive*” que no deben brillar** (p. ej. interior de lámparas de guaje que salía blanco): quitar la emisión, poner la textura del material base y agregar luces puntuales cálidas dentro.
8. **API Blender 5:** VSE usa `se.strips` (no `sequences`); acciones con capas (`action.layers[].strips[].channelbags[].fcurves`); las entradas de modificadores Geometry Nodes no se asignan por identificador → copiar el node group por objeto y fijar valores por defecto; salidas de Random Value se eligen por tipo de socket.
9. **Antes de juzgar un render raro, ver la escena en SketchUp** (clic en su pestaña): puede ser un acercamiento intencional. Ajustar exposición por cámara.
10. Tiempos de referencia (GPU OptiX): import OBJ 1 s; 1920×1080 a 384 muestras ≈ 40 s; 4K a 384 muestras ≈ 4 min.

## Respaldo con computer use (si no hay MCP de Blender)
- **Consola de Blender:** la acción `type` no funciona bien ahí. Usar `computer_write_clipboard` + clic en la consola + `ctrl+v` + `return`. En el espacio Scripts la consola suele estar abajo a la izquierda: tomar una captura para ubicarla y hacer clic dentro, no en el borde ni en el panel Info.
- **Ir a Scripts:** con el ratón sobre el visor, `ctrl+PageUp` desde "Genérico".
- **Acceso:** pedir "SketchUp 2024", "Blender 5.3" y `blender.exe`. La barra de tareas está bloqueada: para cambiar de ventana, minimizar la de enfrente (ubicar el botón en una captura). `open_application` de Blender abre una instancia NUEVA; abrir el .blend con `bpy.ops.wm.open_mainfile(..., load_ui=False)`.
- **SketchUp muestra "Bienvenido"** al traerlo al frente: cerrarlo con la X (ubicarla en una captura). Abrir archivo: Abrir archivo → Mi dispositivo → ruta completa en "Nombre de archivo".
- El acceso de computer use caduca (~2 h). Cuando un script largo corre, la UI se congela: verificar avance con `device_list_dir` (logs), no con capturas.
- Ejecutar scripts comprometidos: `p=__import__('glob').glob(r"C:\...\<CARPETA DEL PROYECTO>\04*\exportacion\importar_obj.py")[0]; exec(open(p,encoding='utf-8').read())`

## Pasos
1. `device_list_dir` de la carpeta. Identificar el modelo final.
2. Organizar con Python en Blender: mover archivos, `shutil.copy2` del .skp a la carpeta nueva, comparar MD5, escribir `log_organizacion.txt`. Verificar con `device_list_dir`.
3. Escribir `exportar_obj.rb` (abajo) localmente → `device_commit_files` a `exportacion/`. SketchUp (computer use): abrir la COPIA, Consola Ruby → `load '<ruta>/exportar_obj.rb'`. Esperar `estado_export_obj.txt`.
4. Importar (abajo), separar por material (objetos `M_<material>` en colección MODELO), preparar escena, guardar `.blend`.
5. Render de prueba de todas las cámaras (25–50 %, 24–48 muestras) → hoja de contacto (en Blender con numpy o localmente con PIL) → ajustar exposición/materiales.
6. Cola final con timer + JSON de avance; revisar con `device_stage_files` + Read.
7. Entregar al usuario las imágenes individuales y las hojas de contacto, resumir cambios. Si se usó computer use: `computer_release_lock` y avisar que la copia en SketchUp no debe guardarse y qué ventanas de Blender sobran.

## exportar_obj.rb (SketchUp)
```ruby
require 'json'
dir = "C:/.../04 RENDER BLENDER - MODELO/exportacion"
m = Sketchup.active_model
info = { "bbox_m" => [m.bounds.min.to_a.map{|v| v.to_m}, m.bounds.max.to_a.map{|v| v.to_m}],
  "escenas" => m.pages.map { |p| c = p.camera
    { "n"=>p.name, "eye"=>c.eye.to_a.map{|v| v.to_m}, "target"=>c.target.to_a.map{|v| v.to_m},
      "up"=>c.up.to_a, "fov"=>c.fov, "sol"=>(p.shadow_info ? p.shadow_info["SunDirection"].to_a : nil) } },
  "sol_actual" => m.shadow_info["SunDirection"].to_a }
File.write(File.join(dir, "info_modelo.json"), JSON.pretty_generate(info))
opts = { :triangulated_faces=>true, :doublesided_faces=>false, :export_texture_maps=>true, :edges=>false,
         :texture_maps=>true, :swap_yz=>true, :units=>"m", :selectionset_only=>false, :show_summary=>false }
ok = m.export(File.join(dir, "MODELO - COPIA.obj"), opts)
File.write(File.join(dir, "estado_export_obj.txt"), "OBJ=#{ok} modelo=#{m.title}\n")
```

## importar_obj.py (Blender)
```python
import bpy, os
from mathutils import Vector
R = r"C:\...\04 RENDER BLENDER - MODELO"
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
bpy.context.scene.unit_settings.system = 'METRIC'
bpy.ops.wm.obj_import(filepath=os.path.join(R,"exportacion","MODELO - COPIA.obj"), forward_axis='NEGATIVE_Z', up_axis='Y')
falt = [i.name for i in bpy.data.images if i.filepath and not os.path.exists(bpy.path.abspath(i.filepath))]
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(R, "MODELO - BLENDER.blend"))
open(os.path.join(R,"exportacion","log_importacion.txt"),"w",encoding="utf-8").write(f"mats={len(bpy.data.materials)} imgs={len(bpy.data.images)} faltantes={falt}")
```
Con OBJ + swap_yz + up Y, las coordenadas de Blender coinciden 1:1 con SketchUp en metros (verificar contra `bbox_m`).

## Preparar escena — puntos esenciales
- **Materiales** (nodo Principled; `Material.use_nodes` sigue funcionando aunque avisa deprecación):
  - nombre con emissive/led/foco/flama/filamento/iluminacion/spots → Base Color a Emission Color. Fuerzas de partida: 6 (pantallas 1.5, nicho/lino 3, flama/filamento 15); luego bajarlas por jerarquía (ver skill `iluminacion-materiales-archviz`).
  - espejo/mirror → metálico 1, rugosidad 0.02, alpha 1.
  - vidrio/glass (no "vidrio_negro"/"vidriado") → Transmission 1, rugosidad 0.03, IOR 1.5, alpha 1. Policarbonato → transmisión 0.85, rugosidad 0.35.
  - acero/latón/cromo/aluminio/hierro/bronce/inox → metálico 0.9, rugosidad 0.35. Madera 0.5; piedra/concreto/barro 0.85; resto 0.6.
  - **Texturas PBR:** usar primero las del modelo. Si hacen falta otras, decir cuáles y cuánto pesan, y esperar el sí del usuario antes de bajarlas. Fuente sugerida: Poly Haven CC0 vía API (`api.polyhaven.com/files/<id>`, `/info/<id>`), 2K, en `texturas_pbr/`. Respetar texturas propias del usuario (p. ej. su piedra conchuela + su mapa de normales).
- **Mundo:** Sky Texture (`sky_type` probar 'MULTIPLE_SCATTERING', luego 'NISHITA'…) con elevación/rotación del vector del sol de SketchUp, sin disco; lámpara Sun orientada con `sun_dir.to_track_quat('Z','Y')`. Hora dorada (~17:00): elevación ~12°, energía ~3.6, ángulo 1.6°, ~4300 K, cielo 0.65.
- **Cámaras** por escena (`CAM_NN_<NOMBRE>`): `sensor_fit='VERTICAL'`, `angle_y=radians(fov)` (el fov de SketchUp es vertical), clip 0.05; matriz con right=fwd×up, up2=right×fwd, columnas (right, up2, -fwd), traslación = eye. Hero shots: corrección vertical (pitch 0 + `shift_y`) y DOF suave (f/5.6).
- **Render:** Cycles, GPU (probar OPTIX→CUDA→HIP→ONEAPI vía `prefs.compute_device_type` + `get_devices()`), 256–384 muestras, adaptativo 0.01–0.02, OIDN (ACCURATE en fijos), persistent data, sin cáusticas, clamp indirecto 8–10, AgX "Medium High Contrast" con balance de blancos (`use_white_balance`), 1920×1080 o 4K, PNG. Guardar .blend y escribir log.

## render_final (cola con timer)
Recorre cámaras `CAM_*` (o una lista de escenas), asigna exposición por cámara (medida o fija), `render.filepath = renders/<NN ESPACIO> - <MODO>.png`, `bpy.ops.render.render(write_still=True)`, escribe el JSON de avance tras cada imagen y guarda el .blend al terminar.