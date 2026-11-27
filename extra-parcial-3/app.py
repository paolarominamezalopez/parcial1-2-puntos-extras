from pathlib import Path
import gradio as gr
from PIL import Image
from transformers import pipeline

modelo_id = "google/mobilenet_v2_1.0_224"
clasificador = pipeline("image-classification", model=modelo_id)

carpeta_fotos = Path(__file__).parent / "fotos"
rutas_fotos = sorted([
    str(archivo)
    for archivo in carpeta_fotos.iterdir()
    if archivo.is_file() and archivo.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}
])

def clasificar_imagen(imagen_subida, foto_ejemplo):
    ruta_elegida = imagen_subida if imagen_subida is not None else foto_ejemplo
    if ruta_elegida is None:
        return {"Sin imagen": 0.0}

    imagen = Image.open(ruta_elegida).convert("RGB")
    resultados = clasificador(imagen, top_k=3)

    predicciones = {}
    for item in resultados:
        etiqueta = item["label"]
        probabilidad = round(float(item["score"]), 4)
        predicciones[etiqueta] = probabilidad

    return predicciones

valor_inicial = rutas_fotos[0] if rutas_fotos else None

with gr.Blocks(title="Clasificador de Imágenes - Parcial III") as app:
    gr.Markdown("# Clasificador de Imágenes con MobileNetV2")
    gr.Markdown("Selecciona una de las fotos de prueba de `fotos/` o sube una imagen para ver las 3 mejores predicciones.")

    with gr.Row():
        with gr.Column():
            selector_foto = gr.Dropdown(
                choices=rutas_fotos,
                value=valor_inicial,
                label="Foto de prueba en extra-parcial-3/fotos"
            )
            imagen_entrada = gr.Image(
                type="filepath",
                value=valor_inicial,
                label="Imagen a clasificar"
            )
            boton_clasificar = gr.Button("Clasificar imagen", variant="primary")
        with gr.Column():
            salida_predicciones = gr.Label(num_top_classes=3, label="Top 3 predicciones")

    selector_foto.change(fn=lambda ruta: ruta, inputs=selector_foto, outputs=imagen_entrada)
    boton_clasificar.click(
        fn=clasificar_imagen,
        inputs=[imagen_entrada, selector_foto],
        outputs=salida_predicciones
    )

if __name__ == "__main__":
    app.launch()