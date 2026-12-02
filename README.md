# Hola mundo con Python y Docker

Servidor HTTP en Python que responde a peticiones GET con `hola mundo`.
Utiliza la biblioteca estándar de Python, sin dependencias adicionales.

El endpoint `GET /hola` responde con `chao` (HTTP 200, texto plano):

```sh
curl http://localhost:8080/hola
```

## Ejecutar con Python

```sh
python main.py
```

Abre <http://localhost:8080> en tu navegador o realiza una petición GET:

```sh
curl http://localhost:8080
```

## Ejecutar con Docker

Desde la carpeta del proyecto, construye la imagen y ejecuta el contenedor:

```sh
docker build -t hola-mundo .
docker run --rm -p 8080:8080 hola-mundo
```

El servidor escucha en `0.0.0.0:8080`. Visita <http://localhost:8080>.

Respuesta esperada (HTTP 200, texto plano):

```text
hola mundo
```
