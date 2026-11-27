import csv
from pathlib import Path
import time
from gradio_client import Client, handle_file

url_app = "http://127.0.0.1:7860/"
cliente = Client(url_app)

carpeta_fotos = Path(__file__).parent / "fotos"
archivo_csv = Path(__file__).parent / "resultados.csv"

extensiones_validas = {".png", ".jpg", ".jpeg", ".webp"}
rutas_fotos = sorted([
    ruta
    for ruta in carpeta_fotos.iterdir()
    if ruta.is_file() and ruta.suffix.lower() in extensiones_validas
])

filas_resultados = []

for ruta_foto in rutas_fotos:
    inicio = time.perf_counter()
    respuesta = cliente.predict(
        handle_file(str(ruta_foto)),
        api_name="/clasificar"
    )
    duracion = round(time.perf_counter() - inicio, 3)

    etiqueta_top = ""
    porcentaje_top = ""

    if isinstance(respuesta, dict):
        if "label" in respuesta:
            etiqueta_top = str(respuesta["label"])
        confianzas = respuesta.get("confidences")
        if isinstance(confianzas, list) and len(confianzas) > 0:
            primero = confianzas[0]
            etiqueta_top = str(primero.get("label", etiqueta_top))
            porcentaje_top = round(float(primero.get("confidence", 0.0)) * 100, 2)
        elif etiqueta_top == "" and len(respuesta) > 0:
            clave_mayor = max(respuesta, key=lambda k: respuesta[k])
            etiqueta_top = str(clave_mayor)
            porcentaje_top = round(float(respuesta[clave_mayor]) * 100, 2)

    filas_resultados.append({
        "foto": ruta_foto.name,
        "etiqueta": etiqueta_top,
        "porcentaje": porcentaje_top,
        "tiempo": duracion
    })

with archivo_csv.open("w", newline="", encoding="utf-8") as f:
    escritor = csv.DictWriter(f, fieldnames=["foto", "etiqueta", "porcentaje", "tiempo"])
    escritor.writeheader()
    escritor.writerows(filas_resultados)

print(f"Listo. Se guardaron {len(filas_resultados)} filas en {archivo_csv}")