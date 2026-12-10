import os
import cv2
import numpy as np


if __name__ == '__main__':
    os.makedirs('output', exist_ok=True)

    lista_output_predicciones = []

    for path_imagen in os.listdir(os.path.join('material', 'imagenes')):
        img = cv2.imread(os.path.join('material', 'imagenes', path_imagen))

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        binarizada = cv2.adaptiveThreshold(
            gray,
            255,
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY_INV,
            25,
            50,
        )

        kernel_apertura = cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2))
        apertura = cv2.morphologyEx(
            binarizada,
            cv2.MORPH_OPEN,
            kernel_apertura,
            iterations=1,
        )

        cuentas = np.unique_counts(apertura)

        # Solo hay color negro
        if len(cuentas.values) == 1 and cuentas.values[0] == 0:
            legible = 0
        # Hay dos colores (negro y blanco)
        elif len(cuentas.values) == 2:
            max_valores = max(cuentas.counts)
            min_valores = min(cuentas.counts)
            ratio = (min_valores / max_valores) * 100

            if ratio >= 0.1:
                legible = 1
            else:
                legible = 0

        lista_output_predicciones.append([path_imagen, legible, 1])


    with open(os.path.join('output', 'predicciones_img.csv'), 'w') as f:
        f.write('archivo,legible,confianza\n')

        for linea in lista_output_predicciones:
            f.write(f"{linea[0]},{linea[1]},{linea[2]}\n")
