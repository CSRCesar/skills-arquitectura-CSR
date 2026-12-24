---
name: "modelo-bim-archicad"
description: "Modela un edificio en Archicad con elementos nativos desde sus planos (DWG o PDF) y saca láminas en grises, con Tapir. Úsala cuando pidan modelo BIM, .pln o planos generados en Archicad."
---

# Modelo BIM y láminas en Archicad

Convierte los planos de un proyecto en un modelo de Archicad con muros, losas, puertas y zonas nativos, y saca de ahí plantas, cortes, alzados y detalles. Español sencillo. Para la auditoría completa de láminas usa también `documentacion-tecnica-arquitectura`.

Requiere Archicad abierto en la computadora del usuario, el complemento gratuito [Tapir](https://github.com/ENZYME-APD/tapir-archicad-automation) y Python 3. Instalar algo necesita el sí del usuario. Sin acceso a Archicad se puede preparar el JSON, pero no el `.pln`: dilo claro.

## Reglas
- No aceptes licencias, cierres programas ni contestes avisos sin permiso.
- Nunca trabajes sobre los originales. Guarda un respaldo con nombre claro antes de cada ronda.
- Marca de dónde sale cada dato: plano o supuesto. No inventes nombres, claves ni datos legales; se quedan en blanco.
- La estructura, los anclajes y las instalaciones son preliminares y los revisa un especialista.

## 1. Preguntar todo junto al inicio
1. Cuál juego de planos es el vigente y si ya existe un modelo.
2. Versión de Archicad, tipo de licencia y cuándo vence.
3. Láminas, tamaño, escalas, pie de plano y sus datos.
4. Materiales: ¿los elige el usuario o tú?
5. Muebles, vegetación y personas: dónde sí y dónde no.
6. ¿Impresión en grises? ¿Con detalles constructivos?
7. Permisos necesarios: carpeta, uso de la ventana de Archicad, reinicio y cierre de programas pesados.

## 2. Leer los planos
- Extrae de una vez ejes, niveles, muros, vanos, giro de puertas, locales, muebles, cajones, banquetas, árboles, ductos y límite del predio. Lo que ya está dibujado manda sobre cualquier propuesta.
- Un DWG se puede convertir a DXF y leer con `ezdxf`. Puede traer copias viejas y elementos sueltos: comprueba cada planta contra el PDF.
- Alinea todas las plantas con un mismo cruce de ejes.
- Compara plantas, cortes, fachadas y tablas. Si no coinciden, anota cuál usaste y avisa.

## 3. Armar y crear el modelo
1. Escribe el modelo en un JSON ([formato](references/formato-modelo.md), [ejemplo](ejemplo/modelo.json)).
2. Pide al usuario abrir un proyecto nuevo y vacío, y no usarlo mientras trabajas.
3. `python scripts/crear_modelo.py modelo.json revisar`: solo lee.
4. `... prueba`: crea una muestra de cada tipo. Compara cotas y mírala en planta y en 3D.
5. `... crear`: genera el resto. Guarda el avance y se puede reanudar.
6. Guarda el `.pln` y revisa conteos, errores y cotas distintas.

Los guiones vienen de un modelo real de 15 niveles, pero esta versión general solo se ha probado contra un Archicad simulado. No te saltes la prueba del paso 4.

Lee [archicad-y-tapir.md](references/archicad-y-tapir.md) antes del paso 3: ahí están los fallos que cierran Archicad o deforman muros.

## 4. Corregir antes de enseñar
Haz estas revisiones con guiones, no a ojo:
- **Muros unidos.** `scripts/unir_muros.py` calcula qué extremos mover para que se toquen los ejes; ajusta antes `GRUPO` a tus capas.
- **Cruces con columnas.** `scripts/cortar_en_columnas.py` calcula los tramos de muro o cristal que hay que quitar y avisa si afecta una puerta.
- **Otros cruces.** Escalera con fachada, barandales, losas. Separa los errores de los apoyos normales de obra.
- **Losas.** Cada una cubre todo el contorno del nivel de abajo, salvo terrazas. Señala volados y esquinas sin columna.
- **Puertas.** Giro según el plano, sin chocar entre sí, incluidas las de regadera.
- **Muebles.** Sin tocar muros, columnas ni perfiles de cancel, y sin estorbar entradas ni circulación. Usa el contorno real del símbolo.
- **Niveles.** Interior, exterior y banqueta según el terreno; todo desnivel resuelto con rampa o escalón y su pendiente.

Los guiones de muros y columnas solo calculan. Aplica los cambios con Tapir, sobre un respaldo, y vuelve a contar puertas y zonas.

## 5. Láminas
- `scripts/planos_grises.py` crea un juego de plumas en grises sin tocar los colores del modelo.
- Lo cortado: fondo gris claro, diagonales a 45° un poco más oscuras y contorno negro grueso. Lo visto, más delgado; el contexto, tenue.
- Sótano: tierra alrededor del muro y proyección punteada de la planta de arriba. Planta baja: banquetas y césped con tramas distintas. Azotea: bajadas pluviales.
- Cortes y alzados: muebles, vegetación y personas para dar escala, si el usuario las quiere.
- Nombres de fachadas según la orientación del proyecto, cotas con dos decimales y todos los locales rotulados.
- Revisa el PDF lámina por lámina, como imagen, antes de entregarlo.

Fachada con paneles calados: [fachada-calada.md](references/fachada-calada.md).

## 6. Rondas siguientes
1. El `.pln` manda sobre el JSON. El usuario pudo editarlo: lee la geometría viva y conserva lo suyo.
2. Junta las correcciones en una ronda. Pide que no edite mientras trabajas y avisa al terminar.
3. Revisa qué dibujos 2D dependían de lo que cambió.
4. Publica solo las láminas afectadas y une el PDF.
5. Entrega: qué cambió, qué supusiste y qué falta decidir.
