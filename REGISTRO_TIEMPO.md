# Parte 1

## (8 dic) 8:30 -> 9:00

Lectura del problema, creación del repositorio, búsquedao online de las posibles librerías para este problema.

## (8 dic) 9:00 -> 9:30

Creación de boceto de la plantilla para las facturas para algunos de los campos basado en plantillas ejemplo del repositorio en GitHub de la librería `invoice2data`

## (8 dic) 12:00 -> 13:00

Ampliación de la plantilla para abarcar todos los campos que se requiren en la prueba técnica.

He tardado más de la cuenta debido a que `amount` es un campo requerido por la librería `invoice2data` pero parece ser que en alguno no estaba como yo tenía inicialmente preparado el regex para ello. Ahora el regex es más laxo pero a su vez acepta cadenas inválidas. Asimismo, algún campo de `base` se traspasa a `amount` (que es el campo total en la prueba técnica) debido a que contiene la palabra Total en algun fichero, no se cual sería la solución mas allá de tratarlo como un caso aislado fuera de la propia librería.

## (8 dic) 16:00 -> 18:00

Modificación de la plantilla para excluir varios campos tratados fuera de la librería `invoice2data` puesto que me quedé atascado en el apartado de la moneda

La librería `dateutil` es bastante efectiva para fechas que no son típicas, por ejemplo '1 de febrero de 2026', así que he reemplazado el nombre del mes por el número antes de pasarlo por esa librería y poder darle el formato deseado.

# Parte 2

## (10 dic) 9:20 -> 9:45

Búsqueda en la web de posibles soluciones para identificar si el texto de una imagen es legible sin hacer uso de OCR's. Encontré un comentario en Reddit que sugería realizar una comparación de los píxeles de las líneas horizontales y tomar la media. Aquellas líneas que no sean legibles estarán más "grisaceas" que aquellas cuyo texto sea más legible.

Funciona pero de manera muy intermitente, puesto que hay puntos negros y grisaceos por todos los documentos emborronando el contenido.

## (10 dic) 10:45 -> 11:30

Utilizando metodos como apertura o cierre de OpenCV puede resultar en una mejora de la claridad de estas imágenes en términos microscópicos que podrán ayudar al cálculo macroscópico que proponía el comentario de Reddit.

Con la aplicación de cierre se eliminan las manchas negras microscópicas, pero siguen apareciendo varios problemas. Y es que a la hora de detectar la media de las filas de píxeles hay imágenes no legibles que resultan con un índice mayor de color negro que aquellas imágenes no legibles. Tendré que buscar otro índice para poder ayudarme de ello o cambiar parámetros para mejorar el modelado de la "legibilidad" sin ningún OCR.

## (10 dic) 12:50 -> 13:50

Exploración de la binarización adaptativa, consultar documentación de OpenCV y revisión de métodos utilizados en mi TFG de visión por computador.

Revisión del fichero `etiquetas_dev_img.csv` para poder identificar posibles causas de falsos positivos y falsos negativos en mi identificador de texto legible.

Pipeline de ejecución para la creación del archivo `predicciones_img.csv`.

## (10 dic) 16:20 -> 16:35

Repasar la parte 1 y crear pipeline para crear el fichero `resultados.csv`

## (10 dic) 19:25 -> 20:20

Finalizado el pipeline de ejecución para crear el fichero `resultados.csv`. No me ha dado tiempo de entregar el fichero `avisos.csv`.

## (10 dic) 20:30 -> 20:50

Creación de ficheros únicos para ejecución sencilla.
