# TDD & BDD Practice Project - Book Service

Este es un proyecto de práctica para **Test-Driven Development (TDD)** y **Behavior-Driven Development (BDD)** usando Flask, SQLAlchemy, Nose, y Behave.

## 📚 Descripción del Proyecto

Este microservicio implementa un API REST para gestionar un catálogo de libros (Books) con las siguientes funcionalidades:

- **CRUD completo**: Create, Read, Update, Delete
- **Búsquedas**: Por título, categoría, y disponibilidad
- **Interfaz Web**: UI simple para interactuar con el API
- **Tests Completos**: 95%+ code coverage con TDD y BDD

## 🎯 Objetivos de Aprendizaje

Este proyecto te prepara para proyectos similares de certificación al practicar:

1. **TDD (Test-Driven Development)**
   - Escribir tests antes de implementar
   - Tests unitarios del modelo (models)
   - Tests de integración de rutas (routes)
   - Uso de factories con Faker
   - Alcanzar >95% code coverage

2. **BDD (Behavior-Driven Development)**
   - Escenarios Gherkin (Given-When-Then)
   - Step definitions con Selenium
   - Pruebas end-to-end
   - Integración con interfaz web

## 📋 Estructura del Proyecto

```
tdd-bdd-practice/
├── service/
│   ├── __init__.py          # Inicialización de Flask
│   ├── config.py            # Configuración
│   ├── models.py            # Modelo Book con métodos CRUD
│   ├── routes.py            # REST API endpoints
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css
│   │   └── js/
│   │       └── rest_api.js
│   └── templates/
│       └── index.html       # Interfaz web
├── tests/
│   ├── __init__.py
│   ├── factories.py         # Factory para datos fake
│   ├── test_models.py       # Tests del modelo
│   └── test_routes.py       # Tests de rutas API
├── features/
│   ├── environment.py       # Configuración Behave
│   ├── books.feature        # Escenarios BDD (Gherkin)
│   └── steps/
│       ├── load_steps.py    # Carga de datos de prueba
│       └── web_steps.py     # Step definitions
├── requirements.txt         # Dependencias
├── setup.cfg               # Configuración nose
├── Procfile                # Para honcho/gunicorn
├── .env                    # Variables de entorno
└── README.md
```

## 🚀 Setup e Instalación

### 1. Clonar el Repositorio (después de subirlo a GitHub)

```bash
git clone <tu-repositorio-url>
cd tdd-bdd-practice
```

### 2. Crear Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

### 3. Instalar Dependencias

```bash
pip install -r requirements.txt
```

### 4. Instalar ChromeDriver (para BDD tests)

#### En Ubuntu/Debian:
```bash
sudo apt-get update
sudo apt-get install -y chromium-browser chromium-chromedriver
```

#### En macOS:
```bash
brew install chromedriver
```

#### En Windows:
- Descargar ChromeDriver de https://chromedriver.chromium.org/
- Agregar al PATH del sistema

## 🧪 Ejecutar Tests (TDD)

### Ejecutar Tests Unitarios

```bash
nosetests
```

### Ver Reporte de Coverage

```bash
nosetests --with-coverage --cover-package=service
coverage report -m
```

### Ejecutar Tests Específicos

```bash
# Solo tests de models
nosetests tests/test_models.py

# Solo tests de routes
nosetests tests/test_routes.py

# Test específico
nosetests tests/test_models.py:TestBookModel.test_create_a_book
```

### ✅ Objetivo: >95% Code Coverage

El proyecto debe pasar todos los tests con al menos 95% de cobertura de código.

## 🎭 Ejecutar Tests BDD (Behave)

### 1. Iniciar la Aplicación

En una terminal:
```bash
honcho start
```

O alternativamente:
```bash
gunicorn --bind 0.0.0.0:8080 service:app
```

### 2. Ejecutar Behave (en otra terminal)

```bash
behave
```

### Ver Output Detallado

```bash
behave -v
```

### Ejecutar Escenario Específico

```bash
behave --name "Create a Book"
```

## 🌐 Ejecutar la Aplicación

### Opción 1: Con Honcho (recomendado)

```bash
honcho start
```

### Opción 2: Con Flask directamente

```bash
flask run
```

### Opción 3: Con Gunicorn

```bash
gunicorn --bind 0.0.0.0:8080 service:app
```

Luego abre tu navegador en: `http://localhost:8080`

## 📊 Funcionalidades del API

### Endpoints REST

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/books` | Lista todos los libros |
| GET | `/books?title=X` | Busca por título |
| GET | `/books?category=X` | Busca por categoría |
| GET | `/books?available=true` | Busca por disponibilidad |
| GET | `/books/<id>` | Obtiene un libro específico |
| POST | `/books` | Crea un nuevo libro |
| PUT | `/books/<id>` | Actualiza un libro |
| DELETE | `/books/<id>` | Elimina un libro |

### Ejemplo de Request (Create)

```bash
curl -X POST http://localhost:8080/books \
  -H "Content-Type: application/json" \
  -d '{
    "title": "The Great Gatsby",
    "author": "F. Scott Fitzgerald",
    "isbn": "978-0-7432-7356-5",
    "category": "Fiction",
    "available": true
  }'
```

## 📝 Estructura del Modelo Book

```python
{
    "id": 1,
    "title": "The Great Gatsby",
    "author": "F. Scott Fitzgerald",
    "isbn": "978-0-7432-7356-5",
    "category": "Fiction",
    "available": true
}
```

## 🧩 Escenarios BDD Implementados

1. ✅ The server is running
2. ✅ Create a Book
3. ✅ Read a Book
4. ✅ Update a Book
5. ✅ Delete a Book
6. ✅ List all books
7. ✅ Search for Fiction books
8. ✅ Search for available books
9. ✅ Search books by title

Todos los escenarios se encuentran en `features/books.feature`

## 📤 Subir a GitHub

### 1. Inicializar Git

```bash
git init
git add .
git commit -m "Initial commit: TDD & BDD Book Service"
```

### 2. Crear Repositorio en GitHub

1. Ve a https://github.com y crea un nuevo repositorio
2. NO inicialices con README (ya tienes uno)
3. Copia la URL del repositorio

### 3. Conectar y Subir

```bash
git remote add origin <tu-repositorio-url>
git branch -M main
git push -u origin main
```

## 🎓 Siguientes Pasos

Después de completar este proyecto de práctica:

1. ✅ Verifica que todos los tests pasen (TDD)
2. ✅ Verifica >95% code coverage
3. ✅ Verifica que todos los escenarios BDD pasen
4. ✅ Sube el proyecto a GitHub
5. 🚀 ¡Estás listo para el proyecto final de certificación!

## 🔧 Troubleshooting

### Error: "No module named 'service'"

Asegúrate de estar en el directorio raíz del proyecto y que el virtual environment esté activado.

### Error: ChromeDriver

Verifica que ChromeDriver esté instalado y en el PATH:
```bash
chromedriver --version
```

### Error: Database locked

Elimina el archivo de base de datos y vuelve a ejecutar:
```bash
rm *.db
```

### Tests fallan

```bash
# Limpia la base de datos de pruebas
rm test.db

# Reinstala dependencias
pip install -r requirements.txt
```

## 📚 Recursos Adicionales

- [Flask Documentation](https://flask.palletsprojects.com/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [Nose Testing Framework](https://nose.readthedocs.io/)
- [Behave BDD Framework](https://behave.readthedocs.io/)
- [Selenium Documentation](https://www.selenium.dev/documentation/)

## 📄 Licencia

Este proyecto es para fines educativos y de práctica.

---

**¡Buena suerte con tu certificación de IBM DevOps!** 🎉
