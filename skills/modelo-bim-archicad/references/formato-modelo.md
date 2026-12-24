# Formato del JSON del modelo

Metros y radianes. Ejemplo completo: `ejemplo/modelo.json`.

- `prefijo`: se antepone a capas y claves, para distinguir lo generado de lo que trae la plantilla.
- `levels`: `{i, n, z}`. `z` es la cota absoluta del nivel.
- `capas`: `{clave: nombre}`. Cada elemento usa la clave en `lay`.
- `bim`:
  - `sup`: `nombre: [r, g, b, transparencia, tipo]`, con tipo `Matte`, `Metal` o `Glass`.
  - `bm` (materiales de construcción): `nombre: [superficie, densidad, conductividad, calor específico, prioridad de unión, descripción]`.
  - `comp` (compuestos): `nombre: [Wall|Slab|Roof, [[material, espesor], ...]]`.
  - `perf` (perfiles): `nombre: {uso: beam|column, bm, c: [contornos]}`, con el origen al centro.
  - `piezas` (opcional): material de `panel` y `marco` de muro cortina, `pasamanos` y `escalera`.
- `E`: elementos. Todos llevan `t`, `st` (índice de nivel), `lay`, `id`, `sis` (sistema) y `org` (de dónde salió el dato: plano o supuesto).

| `t` | Datos |
|---|---|
| `grid` | `name`, `a`, `b` |
| `col` | `x`, `y`, `z`, `h`, y `w` + `bm` o `perf` |
| `slab` | `poly`, `holes`, `top` (cota superior absoluta), `th`, `bm` o `comp` |
| `wall` | `a`, `b` (línea de referencia al centro), `arc` (ángulo central, 0 si es recto), `th`, `z`, `h`, `bm` o `comp`, `doors`: `[{o, w, h}]` con `o` del extremo `a` al centro del vano |
| `beam` | `a`, `b`, `top`, `w` + `h` + `bm` o `perf` |
| `ramp` | `poly` rectangular, `ylo`, `yhi`, `zlo`, `zhi`, `th`; solo rampas que suben en dirección Y |
| `stair` | `pts` (línea de arranque), `z`, `h`, `w`, `n` (peraltes) |
| `cw` | `pts`, `z`, `h` |
| `rail` | `pts`, `z`, `h` |
| `zone` | `poly`, `name`, `num` |

Los huecos deben quedar dentro del contorno de su losa: si lo rebasan, aunque sea 4 mm, Archicad rechaza la losa.
