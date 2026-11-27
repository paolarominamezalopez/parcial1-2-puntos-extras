# Actividad Extra Parcial III — Opción A: App como API

Clasificador de imágenes basado en `google/mobilenet_v2_1.0_224` (`app.py`) consumido de forma programática mediante `gradio_client` (`cliente.py`) sobre las imágenes de `fotos/`, guardando los resultados en `resultados.csv`.

## Dirección de conexión y cómo correrlo
La aplicación se ejecuta en local en `http://127.0.0.1:7860/` (o en la URL correspondiente si se despliega en un Space).

1. En una terminal, iniciar la app:
   ```bash
   python extra-parcial-3/app.py