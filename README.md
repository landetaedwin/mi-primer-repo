# Hola mundo con Python y Docker

Programa sencillo que imprime `hola mundo`.

## Ejecutar con Python

```sh
python main.py
```

## Ejecutar con Docker

Desde la carpeta del proyecto, construye la imagen y ejecuta el contenedor:

```sh
docker build -t hola-mundo .
docker run --rm hola-mundo
```

Salida esperada:

```text
hola mundo
```
