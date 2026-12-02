## Tiempo de construccion docker build
FROM python:3.13-slim

WORKDIR /app

COPY main.py .

EXPOSE 8080

## Tiempo de ejecucion docker run
CMD ["python", "main.py"]
