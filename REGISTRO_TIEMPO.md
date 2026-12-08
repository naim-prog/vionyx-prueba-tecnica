# Parte 1

## 8:30 -> 9:00

Lectura del problema, creación del repositorio, búsquedao online de las posibles librerías para este problema.

## 9:00 -> 9:30

Creación de boceto de la plantilla para las facturas para algunos de los campos basado en plantillas ejemplo del repositorio en GitHub de la librería `invoice2data`

## 12:00 -> 13:00

Ampliación de la plantilla para abarcar todos los campos que se requiren en la prueba técnica.

He tardado más de la cuenta debido a que `amount` es un campo requerido por la librería `invoice2data` pero parece ser que en alguno no estaba como yo tenía inicialmente preparado el regex para ello. Ahora el regex es más laxo pero a su vez acepta cadenas inválidas. Asimismo, algún campo de `base` se traspasa a `amount` (que es el campo total en la prueba técnica) debido a que contiene la palabra Total en algun fichero, no se cual sería la solución mas allá de tratarlo como un caso aislado fuera de la propia librería.

## 16:00 -> 18:00

Modificación de la plantilla para excluir varios campos tratados fuera de la librería `invoice2data` puesto que me quedé atascado en el apartado de la moneda

La librería `dateutil` es bastante efectiva para fechas que no son típicas, por ejemplo '1 de febrero de 2026', así que he reemplazado el nombre del mes por el número antes de pasarlo por esa librería y poder darle el formato deseado.
