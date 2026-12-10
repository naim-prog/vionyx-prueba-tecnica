# Parte 1

Para la extracción de campos de los 36 documentos diferentes en formato `txt` he optado por utilizar la librería `invoice2data` en el lenguaje de programación `Python`. Debido a la restricción de no poder utilizar un LLM para extraer los datos de los diferentes documentos la manera más natural de hacerlo será mediante expresiones regulares manejadas por plantillas (_templates_) que posteriormente utilizaré mediante `invoice2data` para poder extraerlas.

Lo primero que se hará será revisar cada uno de los documentos para poder entender la estructura de los diferentes campos de datos:

1. **tipo_documento**: si aparece la palabra factura lo catalogaremos como factura, en caso de aparecer la palabra albarán se catalogará como alabarán

2. **proveedor**: las empresas se reconocerán por las siglas S.A., S.L., S.L.U. y contendrá todo el contenido de una línea de texto que acabe en alguna de las siglas mencionadas

3. **cif**: el CIF de una empresa comenzará por una letra seguida de 8 números. Nos podremos encontrar más de un CIF, elegiremos el primer CIF que aparezca en el documento como CIF válido.

4. **numero**: el número de factura aparece en un solo string sin espacios donde comienza con 'FRA', 'F', 'A' o vacío, seguido de numero entrelazados con '-' o '/'

5. **fecha**: cualquier línea que contenga alguno de los siguientes patrones:
    1. número-número-número, por ejemplo 25-05-2023
    1. número.número.número, por ejemplo 25.05.23
    2. número/número/número, por ejemplo 25/5/2023
    3. día de mes del año, por ejemplo 25 de mayo de 2023

6. **base**: aquella línea que contenga la palabra base seguida de un string de caracteres y finalizando con un número.

7. **tipo_iva**: se tomará como referencia el primer número que aparezca en la línea de texto que contenga la palabra IVA o VAT. Este número no podrá ser negativo

8. **cuota_iva**: se tomará el segundo número que aparezca en la línea de texto que contenga la palabra IVA o VAT, pudiendo ser este un número negativo.

9. **total**: cualquier línea que comience por la palabra 'Total' (sin distinguir mayúsculas o minúsculas) seguido de cualquier cadena de palabra, posteriormente una cadena de dígitos separados por comas (,) o punto (.) y opcionalmente termina en el tipo de moneda (EUR, €, USD, $)

10. **moneda**: el comportamiento se realiza desde fuera de invoice2data mediante la librería `re` puesto que me ha dado varios fallos y no existe documentación suficiente de la librería `invoice2data` como para solucionar este problema


La cadena de fecha antes de ser _parseada_ para tratarla con la librería `dateutil` se le aplicará un reemplazamiento del nombre del mes por el número que representa (enero -> 1, febrero -> 2, etc).

## Errores / restricciones

1. El fichero `avisos.csv` no se entregará por motivos de tiempo y desconocimiento de la librería utilizada.

2. En caso de no encontrarse en el texto del documento uno de los campos: 'fecha', 'cantidad total', 'numero de factura', automáticamente todos los campos quedarán vacíos. Es un impedimento de la librería utilizada y desconozco como cambiar el comportamiento.

3. Existen expresiones regulares de la plantilla de facturas que son ineficientes o no reconocen con exactitud los casos y existen falsos positivos y falsos negativos.

# Parte 2

Lo sencillo sería utilizar un OCR directamente y si devuelve texto decir que es legible, y al parsear ese texto si faltaran datos entonces decir que no es legible el texto. Dado que no se puede utilzar un OCR tiraremos de visión por computador mediante la librería `OpenCV`.

Mi primera intención es utilizar apertura, cierre, erosión o dilatación para poder aclarar el texto de las manchas que tiene y crear un índice basado en un comentario de Reddit que sugiere una técnica para poder determinar si un texto es legible o no.

Estoy explorando la posibilidad de binarizar la imagen mediante `OpenCV` utilizando binarización adaptativa. Aquellas imágenes borrosas parece ser que se quedan fuera de la binarización con un `c_value` mayor a 20, mientras que los textos legibles siguen quedando legibles.

Este método ha dado bastante buen resultado, pero al hacer pruebas me ha surgido una duda, la imagen `img_012.png` aparece etiquetada como 'legible', pero yo soy incapaz de identificar varias cosas que aparecen ahí. Sin embargo, la imagen `img_013.png` me parece bastante legible pero aparece como 'no legible'. Puede ser debido a que el texto se corta parcialmente en la parte de arriba en esta último imagen y en la anterior el texto aparece al completo.

Tomaré como referencia que para ser legible el texto debe poder leerse, si el texto está completo, ocluido o faltan datos, desde mi punto de vista debería ser el proceso de lectura o _parseado_ de estos datos el que dictamine si estos datos están completos o falta información.

Los resultados deben almacenarse en el fichero `predicciones_img.csv` con las columnas archivo, legible y confianza. Al tratarse de un algoritmo simple de elección mediante visión por computador mi confianza siempre será de 1 o de 100%, puesto que considero que no es la tarea de este proceso la de decidir si el texto está completo, simplemente si este es legible por un OCR sin antes pasar por este.

## Errores / restricciones

1. El model utilizado no genera un porcentaje o ratio de confianza, con lo cual la confianza del modelo siempre es máxima.
