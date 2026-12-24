# Lo que aprendimos de Archicad 29 y Tapir

Probado en Archicad 29 en español para Windows, con licencia educativa. En otra versión, compruébalo con la prueba pequeña antes de generar todo.

## Conexión
- Archicad escucha en `http://127.0.0.1`, puertos 19723 a 19743. Los comandos oficiales empiezan con `API.`; los de Tapir van dentro de `API.ExecuteAddOnCommand`, con espacio de nombres `TapirCommand`.
- El guión tiene que correr en la misma computadora donde está abierto Archicad.
- Error 4001: el usuario está usando Archicad y el comando no se ejecutó. Se espera y se repite.
- Error -7004: Archicad deshizo el lote completo. Se repite el lote.
- Una ventana de aviso abierta (licencia, recuperación, extensiones) detiene todo. Contestarla necesita permiso del usuario; el aviso de licencia siempre lo decide la persona.

## Geometría
- **Un muro de longitud cero cierra Archicad.** Valida longitudes antes de cada envío.
- El arco negativo de un muro se vuelve positivo y se abomba al revés. Invierte los extremos, usa el arco positivo y mide las puertas desde el otro extremo.
- Las trabes de perfil se anclan en el centro del perfil, no arriba: resta media altura.
- Los muros solo se unen si sus líneas de referencia se tocan, eje con eje. No basta con que se toquen los cuerpos.
- El giro de una puerta creada por Tapir se define al crearla (`reflected`). Para cambiarlo, crea la nueva, comprueba que existe y después borra la anterior.
- Escaleras: revisa el número de peraltes resultante; Archicad puede poner uno menos.
- Comprueba las cotas con `Get3DBoundingBoxes` contra lo esperado (tolerancia de 3 cm).

## Planos
- Las opciones de vista de la plantilla para plantas pueden ocultar los sellos de zona. Actívalos con `zoneHideZoneStamp: false`.
- Los locales sin zona necesitan un texto: revisa que ninguno se quede sin nombre. Los sellos muy grandes para el local tocan los muros; ajusta su tamaño según el ancho.
- Las tramas y los detalles 2D no se mueven con el modelo. Anota cuáles son y revísalos después de cada cambio.
- El círculo de los ejes puede caer sobre la fachada; revísalo en cortes y alzados.
- El sello de la versión educativa no se puede quitar.

## Memoria y publicación
- Cierra Blender y otros programas pesados: con el modelo cargado, Archicad llegó a 13 GB y se cerró al publicar.
- Guarda antes de publicar, publica de una en una las láminas pesadas y une el PDF al final.
- Sombras en fachadas y paneles calados son lo más lento. Déjalos para la última ronda.
- Si Archicad se cerró a medias, al abrir ofrece recuperar copias. Compara fechas: el archivo guardado puede ser más nuevo. No borres las copias sin permiso.
