# Fachada de panel calado

1. Genera varias propuestas con `scripts/calados.py` (arcos, rombos, franjas, ondas y follaje) y deja que el usuario elija viéndolas juntas. Requiere `shapely`.
2. El guión revisa área abierta máxima, material mínimo entre cortes y orilla ciega. Los límites del código son un punto de partida: confírmalos con el fabricante, igual que el uso exterior del panel perforado.
3. En Archicad usa **un objeto GDL paramétrico con variantes**, no un muro ni un objeto distinto por panel. Parámetros útiles: ancho, alto, variante, escala a lo ancho, ciego y radio para las esquinas curvas.
4. Simplifica cada hoja antes de pasarla a GDL. Con 8 vértices en lugar de 24 se ve igual a escala de lámina. Un edificio con 790 paneles calados dejó el archivo en 404 MB.
5. Panel más ancho que el tramo: divide el tramo en partes iguales, nunca más anchas que el módulo.
6. Al cambiar la piel vieja por los paneles, guarda un respaldo y comprueba el conteo por nivel antes de borrar.

Detalles que conviene dibujar: corte por fachada, unión del panel con la subestructura, anclaje a la losa, remate superior e inferior y planta de esquina. Van en centímetros o milímetros: revisa que el pie de plano diga esa unidad. Canales, placas, pernos y separadores son propuesta hasta que haya cálculo de viento y revisión de un especialista.
