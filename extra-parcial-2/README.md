# Actividad Extra Parcial II: Catálogo de Componentes de Gradio

Aplicación interactiva con `gr.Blocks` y pestañas (`gr.Tab`) que muestra diez componentes de Gradio junto con un video de demostración.

| # | Componente | Entrada o salida | Para qué sirve | En qué proyecto de IA lo usarías | Ejemplo de código |
|---|---|---|---|---|---|
| 1 | `gr.Slider` | Entrada | Elegir un número deslizando una barra. | Ajustar temperatura o Top-K en un modelo. | `gr.Slider(1, 10, value=3, label="Top-K")` |
| 2 | `gr.Dropdown` | Entrada | Seleccionar una opción de un menú desplegable. | Elegir entre distintos modelos preentrenados. | `gr.Dropdown(["A", "B"], label="Modelo")` |
| 3 | `gr.CheckboxGroup` | Entrada | Marcar varias casillas al mismo tiempo. | Elegir pasos de limpieza de texto en NLP. | `gr.CheckboxGroup(["A", "B"], label="Filtros")` |
| 4 | `gr.Radio` | Entrada | Escoger una sola opción visible entre varias. | Seleccionar idioma o formato de salida. | `gr.Radio(["ES", "EN"], label="Idioma")` |
| 5 | `gr.Audio` | Entrada | Grabar voz o subir un archivo de audio. | Transcripción con Whisper o análisis de audio. | `gr.Audio(sources=["upload"], label="Audio")` |
| 6 | `gr.Dataframe` | Salida | Mostrar datos en tabla interactiva. | Ver métricas o resultados por lotes. | `gr.Dataframe(value=df, label="Tabla")` |
| 7 | `gr.JSON` | Salida | Mostrar estructuras JSON formateadas. | Inspeccionar respuestas crudas de una API. | `gr.JSON(value={"ok": True}, label="JSON")` |
| 8 | `gr.Markdown` | Salida | Renderizar texto con formato Markdown. | Mostrar resúmenes o explicaciones de un LLM. | `gr.Markdown("**Listo**")` |
| 9 | `gr.Chatbot` | Salida | Mostrar conversación en formato de chat. | Interfaz para un chatbot o asistente. | `gr.Chatbot(value=[])` |
| 10 | `gr.HighlightedText` | Salida | Resaltar palabras o frases con etiquetas. | Análisis de sentimientos o entidades (NER). | `gr.HighlightedText(value=[])` |

## Video de demostración

https://drive.google.com/file/d/1n_IIYiPnsQU3k0MzIy2IjR2fo-lF_P6M/view?usp=drive_link