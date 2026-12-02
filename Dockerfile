## Tiempo de construccion docker build
FROM python:3.13-slim

WORKDIR /app

COPY main.py .

## Tiempo de ejecucion docker run
CMD ["python", "main.py"]
