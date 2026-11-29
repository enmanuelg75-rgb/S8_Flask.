# Aplicación Flask S8

Aplicación académica con un menú principal y dos ejercicios: cálculo del precio de una compra de pintura con descuento por edad y validación de dos usuarios registrados.

## Iniciar en Windows

Descomprime la carpeta y haz doble clic en `Iniciar_S8.bat`. El iniciador prepara el entorno, instala Flask la primera vez y abre la aplicación en el navegador en http://127.0.0.1:5000. Se requiere Python instalado y conexión a Internet durante la primera preparación.

Para detener la aplicación, cierra la ventana de consola titulada **S8 Flask**.

## Ejercicios

1. Cada tarro cuesta $9.000. Edades de 18 a 30 años reciben 15% de descuento; mayores de 30 reciben 25%; menores de 18 no reciben descuento.
2. Usuarios de demostración: `juan` / `admin` (administrador) y `pepe` / `user` (usuario).

## Ejecución manual

Con Python y pip disponibles, instala dependencias con `pip install -r requirements.txt` y ejecuta `python main.py`. Luego abre http://127.0.0.1:5000.

## Estructura

- `main.py`: aplicación Flask, rutas y lógica.
- `templates/`: página principal y páginas de cada ejercicio y resultado.
- `static/style.css`: estilos compartidos.
- `Iniciar_S8.bat`: iniciador de doble clic para Windows.

## Publicación en GitHub

Crea un repositorio en tu cuenta, sube el contenido de esta carpeta y copia su URL en `enlace_github.txt` antes de entregar.
