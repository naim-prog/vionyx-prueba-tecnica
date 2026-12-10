import dateutil
import invoice2data
from invoice2data.extract.loader import read_templates
import os
import re


def formatear_fecha(fecha_string):
    mes_a_numero = {
        'enero': '1',
        'febrero': '2',
        'marzo': '3',
        'abril': '4',
        'mayo': '5',
        'junio': '6',
        'julio': '7',
        'agosto': '8',
        'septiembre': '9',
        'octubre': '10',
        'noviembre': '11',
        'diciembre': '12'
    }

    fecha_numerica = fecha_string

    for p_antigua, p_nueva in mes_a_numero.items():
        fecha_numerica = fecha_numerica.replace(p_antigua, p_nueva)

    fecha_parseada = dateutil.parser.parse(fecha_numerica, fuzzy=True, dayfirst=True)
    fecha_formateada = fecha_parseada.strftime(r'%Y-%m-%d')

    return fecha_formateada


def extraer_moneda(path_txt):
    moneda_match = re.search(
        r'(?i)(EUR|USD)|€|\$',
        open(os.path.join('material', 'lote', path_txt), 'r').read()
    )

    moneda = moneda_match.group(0) if moneda_match else 'EUR'

    if moneda == '€':
        moneda = 'EUR'
    elif moneda == '$':
        moneda = 'USD'

    return moneda

if __name__ == '__main__':
    os.makedirs('output', exist_ok=True)

    template_facturas = read_templates('templates')

    lista_output_resultados = []

    for path_txt in os.listdir(os.path.join('material', 'lote')):

        result = invoice2data.extract_data(
            os.path.join('material', 'lote', path_txt),
            templates=template_facturas,
            input_module='text',
            ai_fallback=False,
        )

        moneda = extraer_moneda(path_txt)
        
        diccionario = {
            'moneda': moneda,
            'fila': 1,
            'doc_id': path_txt.split('.')[0]
        }

        for key, item in result.items():

            if item == None:
                diccionario.update({key: None})
                continue

            item_add = item

            if key == 'date':
                item_add = formatear_fecha(item[0] if type(item) == list else item)

            if type(item) == list:
                if key == 'cuota_iva':
                    item_add = sum(item)
                elif key == 'tipo_iva':
                    item_add = 'mixto'
                else:
                    item_add = item[0]

            diccionario.update({key: item_add})

        lista_output_resultados.append(diccionario)

    with open(os.path.join('output', 'resultados.csv'), 'w') as f:
        f.write("doc_id,fila,tipo_documento,proveedor,cif,numero,fecha,base,tipo_iva,cuota_iva,total,moneda\n")

        for linea in lista_output_resultados:
            f.write("{},{},{},{},{},{},{},{},{},{},{},{}\n".format(
                linea.get('doc_id', ''),
                linea.get('fila', ''),
                linea.get('tipo_documento', ''),
                linea.get('proveedor', ''),
                linea.get('cif', ''),
                linea.get('invoice_number', ''),
                linea.get('fecha', ''),
                linea.get('base', ''),
                linea.get('tipo_iva', ''),
                linea.get('cuota_iva', ''),
                linea.get('amount', ''),
                linea.get('moneda', ''),
            ))
