# Reporder

**Reporder** es una aplicación web impulsada por Django que permite gestionar el desarrollo colaborativo en repositorios de GitHub. Los desarrolladores pueden registrar repositorios y formar una cola de prioridad para coordinar quién se encuentra trabajando actualmente en dicho proyecto, asegurando un flujo de trabajo ordenado y evitando conflictos.

## Características Principales

* **Sistema de Roles**: Diferencia entre Desarrolladores y Líderes Técnicos (Tech Leads).
* **Gestor de Repositorios**: Interfaz CRUD (Crear, Leer, Actualizar, Borrar) para gestionar las URLs de los repositorios de GitHub.
* **Colas de Desarrollo**: Cada repositorio mantiene una vista visual en forma de cola (First In, First Out). El usuario en la cima de la cola es quien se encuentra desarrollando activamente.
* **Control de Acceso Seguro**: Un desarrollador puede ingresar a una cola pero **solamente él mismo** puede liberar su puesto para dar turno al siguiente desarrollador.
* **Gestión Drag & Drop (Tech Leads)**: Los usuarios designados como *Tech Leads* tienen poderes que les permite reordenar la cola instantáneamente para asignar prioridades manualmente de forma gráfica.

## Guía de Instalación Local y Despliegue

Sigue los siguientes pasos para desplegar y probar la herramienta de manera local:

### 1. Requisitos Previos
- Python 3.8 o superior.
- Pip (Gestor de paquetes de Python).

### 2. Configurar el Entorno

Sitúate en la raíz del proyecto en tu terminal preferida:
```bash
cd reporder
```

Opcional pero muy recomendado: crea y activa un entorno virtual de Python:
```bash
python -m venv venv

# En Windows:
venv\Scripts\activate

# En macOS/Linux:
source venv/bin/activate
```

Instala Django si no lo tienes en tu entorno virtual instalado:
```bash
pip install django
```

### 3. Configuración de Base de Datos y Migraciones

Antes de iniciar por primera vez, debes preparar la base de datos local (SQLite) y aplicar los modelos relacionales:
```bash
python manage.py makemigrations reporder
python manage.py migrate
```

### 4. Cargar la Data de Prueba

Se ha incluido un script diseñado para crear un repositorio inicial y los roles base necesarios para que pruebes las funciones rápidamente:
```bash
python setup_test_data.py
```

> **Nota importante:** El script anterior generará acceso inicial interactivo:
> - **Modo Tech Lead**: Usuario: `admin` | Contraseña: `admin`
> - **Modo Desarrollador**: Usuario: `dev1` | Contraseña: `dev1`

### 5. Iniciar el Servidor de Desarrollo

Una vez esté la base de datos lista, inicializa el servidor web de Django:
```bash
python manage.py runserver
```

Abre tu navegador web y dirígete a [http://127.0.0.1:8000](http://127.0.0.1:8000). Puedes utilizar las credenciales generadas en el Paso 4 para comenzar a organizar tus colas.

---

## Stack Tecnológico Utilizado
- **Backend:** Python + Django.
- **Base de Datos:** SQLite (Perfecta para ambiente local).
- **Frontend:** HTML5, Bootstrap 5 (Responsive UI y Estilizado).
- **Librerías Extra JS:** SortableJS (Ligera y rápida para el mecanismo de Drag and Drop del Tech Lead).
