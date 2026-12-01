
# TaskFlow

TaskFlow es una aplicación web de gestión colaborativa de proyectos y tareas desarrollada con Django.

Permite organizar proyectos mediante tableros Kanban, gestionar equipos de trabajo y realizar un seguimiento del progreso de las tareas.

La interfaz cuenta con un diseño moderno y minimalista inspirado en Apple.

## Funcionalidades

### Gestión de usuarios

- Registro de nuevos usuarios.
- Inicio y cierre de sesión.
- Autenticación de usuarios.
- Control de acceso a tableros privados.

### Gestión de tableros

- Creación de múltiples tableros.
- Gestión de miembros de un equipo.
- Creación de columnas personalizadas.
- Organización de proyectos mediante tableros Kanban.

### Gestión de tareas

- Crear, editar y eliminar tareas.
- Asignar tareas a miembros del tablero.
- Establecer prioridades: baja, media y alta.
- Añadir etiquetas.
- Establecer fechas límite.
- Mover tareas entre columnas mediante Drag & Drop.
- Confirmación antes de eliminar una tarea.

### Diseño e interfaz

- Diseño moderno y minimalista.
- Tarjetas de tareas personalizadas.
- Indicadores visuales de prioridad.
- Avatares de usuarios.
- Contadores de tareas por columna.
- Diseño adaptable a diferentes tamaños de pantalla.

## Tecnologías utilizadas

- Python
- Django
- SQLite
- PostgreSQL
- HTML5
- CSS3
- JavaScript
- Git y GitHub
- Render
- Neon

## Instalación local

Clonar el repositorio:

    git clone https://github.com/RAKYM33/django-taskflow.git

Acceder al proyecto:

    cd django-taskflow

Crear un entorno virtual:

    python -m venv .venv

Activar el entorno virtual:

    source .venv/bin/activate

Instalar las dependencias:

    pip install -r requirements.txt

Aplicar las migraciones:

    python manage.py migrate

Iniciar el servidor:

    python manage.py runserver

Acceder desde el navegador:

    http://127.0.0.1:8000/

## Seguridad

La aplicación incorpora autenticación de usuarios, protección CSRF y control de permisos para evitar el acceso no autorizado a tableros y tareas.

## Tests

Para ejecutar las pruebas automatizadas:

    python manage.py test tasks

Actualmente, el proyecto cuenta con cuatro tests de seguridad ejecutados correctamente:

- Protección de tableros privados.
- Protección frente a la edición no autorizada de tareas.
- Protección frente a la eliminación no autorizada de tareas.
- Protección frente al movimiento no autorizado de tareas.

## Despliegue

El proyecto utiliza Render como plataforma de alojamiento y Neon como servicio de base de datos PostgreSQL.

URL de la aplicación:

https://django-taskflow-ir47.onrender.com

## Autor

Joaquim Juaneda Mascaró

GitHub: https://github.com/RAKYM33

Proyecto realizado para el Máster de Desarrollo Full Stack de Conquer Blocks.
