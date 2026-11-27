from pathlib import Path
import gradio as gr
import pandas as pd

carpeta_actual = Path(__file__).parent
ruta_video = carpeta_actual / "demo.mp4"

if ruta_video.exists():
    valor_video = str(ruta_video)
else:
    valor_video = None

tabla_modelos = pd.DataFrame({
    "Modelo": ["MobileNetV2", "SmolLM2", "Whisper"],
    "Tipo": ["Visión", "Texto", "Audio"],
    "Precisión": [0.89, 0.92, 0.95]
})

with gr.Blocks(title="Catálogo de Componentes Gradio") as aplicacion:
    gr.Markdown("# Catálogo de 10 Componentes de Gradio")
    gr.Markdown("Ejemplos prácticos de entrada y salida más video de demostración.")

    with gr.Tabs():
        with gr.Tab("1. Slider"):
            gr.Slider(minimum=1, maximum=10, value=3, step=1, label="Top-K")
        with gr.Tab("2. Dropdown"):
            gr.Dropdown(choices=["MobileNetV2", "ResNet50", "ViT"], value="MobileNetV2", label="Modelo")
        with gr.Tab("3. CheckboxGroup"):
            gr.CheckboxGroup(choices=["Mayúsculas", "Quitar acentos", "Sin stopwords"], label="Filtros")
        with gr.Tab("4. Radio"):
            gr.Radio(choices=["Español", "Inglés", "Francés"], value="Español", label="Idioma")
        with gr.Tab("5. Audio"):
            gr.Audio(sources=["microphone", "upload"], type="filepath", label="Audio")
        with gr.Tab("6. Dataframe"):
            gr.Dataframe(value=tabla_modelos, label="Métricas")
        with gr.Tab("7. JSON"):
            gr.JSON(value={"etiqueta": "golden_retriever", "confianza": 0.94}, label="JSON")
        with gr.Tab("8. Markdown"):
            gr.Markdown("### Resultado\nTexto **procesado** correctamente.")
        with gr.Tab("9. Chatbot"):
            gr.Chatbot(
                value=[
                    {"role": "user", "content": "Hola"},
                    {"role": "assistant", "content": "Listo para ayudar."}
                ],
                label="Chat"
            )
        with gr.Tab("10. HighlightedText"):
            gr.HighlightedText(
                value=[("Excelente", "POS"), (" resultado ", None), ("final", "TEMA")],
                label="Etiquetas"
            )
        with gr.Tab("Video demo"):
            gr.Video(value=valor_video, label="Demostración en video")

if __name__ == "__main__":
    aplicacion.launch()