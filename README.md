# TaskFlow

Aplicación web de gestión de tareas desarrollada con Django.

## Funcionalidades

- Crear nuevas tareas.
- Visualizar todas las tareas.
- Editar tareas existentes.
- Eliminar tareas.
- Marcar tareas como completadas o pendientes.
- Filtrar tareas según su estado.
- Confirmar antes de eliminar una tarea.

## Tecnologías utilizadas

- Python
- Django
- SQLite
- HTML
- CSS

## Instalación

Crear un entorno virtual:

    python -m venv .venv

Activar el entorno virtual:

    source .venv/bin/activate

Instalar Django:

   pip install -r requirements.txt

Aplicar las migraciones:

    python manage.py migrate

Iniciar el servidor:

    python manage.py runserver

Acceder desde el navegador a:

    http://127.0.0.1:8000/

## Tests

Para ejecutar las pruebas:

    python manage.py test

El proyecto cuenta con 8 tests ejecutados correctamente.

## Autor

Joaquim Juaneda Mascaró

Proyecto realizado para el Máster de Desarrollo Full Stack de Conquer Blocks.
