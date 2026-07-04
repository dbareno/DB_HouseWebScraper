# Imagen base con Chromium y dependencias de sistema de Playwright preinstaladas.
# La versión de la imagen debe coincidir con la de playwright en requirements.txt.
FROM mcr.microsoft.com/playwright/python:v1.49.0-noble

WORKDIR /app

# Instala las dependencias antes de copiar el código para aprovechar la caché de capas.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
