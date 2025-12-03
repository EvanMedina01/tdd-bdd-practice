# 🧪 Comandos de Testing - Cheat Sheet

## 📋 Índice Rápido
- [Setup Inicial](#setup-inicial)
- [Tests TDD (Nose)](#tests-tdd-nose)
- [Tests BDD (Behave)](#tests-bdd-behave)
- [Coverage Reports](#coverage-reports)
- [Debugging](#debugging)
- [Troubleshooting](#troubleshooting)

---

## 🚀 Setup Inicial

### Crear Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# O en Windows:
venv\Scripts\activate
```

### Instalar Dependencias
```bash
pip install -r requirements.txt
```

### Verificar Instalación
```bash
nosetests --version
behave --version
python --version
```

---

## 🧪 Tests TDD (Nose)

### Ejecutar TODOS los Tests
```bash
nosetests
```

### Tests con Verbose Output
```bash
nosetests -v
```

### Tests con Coverage
```bash
nosetests --with-coverage --cover-package=service
```

### Tests con Spec (formato readable)
```bash
nosetests --with-spec --spec-color
```

### Tests de un Archivo Específico
```bash
# Solo test_models.py
nosetests tests/test_models.py

# Solo test_routes.py
nosetests tests/test_routes.py
```

### Test Específico (un solo test case)
```bash
# Formato: archivo:Clase.metodo
nosetests tests/test_models.py:TestBookModel.test_create_a_book
```

### Tests con Stop on Failure
```bash
nosetests -x  # Para en el primer error
```

### Tests con Logging
```bash
nosetests --nologcapture  # Ver prints y logs
```

---

## 🎭 Tests BDD (Behave)

### Prerequisito: Iniciar la Aplicación
```bash
# En una terminal separada:
honcho start
# O:
gunicorn --bind 0.0.0.0:8080 service:app
```

### Ejecutar TODOS los Escenarios BDD
```bash
behave
```

### BDD con Verbose Output
```bash
behave -v
```

### Ejecutar Feature Específico
```bash
behave features/books.feature
```

### Ejecutar Escenario Específico por Nombre
```bash
behave --name "Create a Book"
```

### Ejecutar Escenarios con Tag
```bash
# Si usas tags en tus features
behave --tags=@smoke
behave --tags=@wip
```

### BDD con Dry Run (sin ejecutar)
```bash
behave --dry-run
```

### BDD con Formateo Específico
```bash
behave --format=json -o report.json  # JSON report
behave --format=html -o report.html  # HTML report
```

### Ver Steps Disponibles
```bash
behave --steps-catalog
```

---

## 📊 Coverage Reports

### Coverage Básico
```bash
coverage run -m nose
coverage report
```

### Coverage con Missing Lines
```bash
coverage report -m
```

### Coverage HTML Detallado
```bash
coverage run -m nose
coverage html
# Abrir htmlcov/index.html en navegador
```

### Coverage de Archivo Específico
```bash
coverage report --include=service/models.py
coverage report --include=service/routes.py
```

### Borrar Coverage Data
```bash
coverage erase
```

### Coverage con Threshold
```bash
# Falla si coverage < 95%
coverage report --fail-under=95
```

---

## 🐛 Debugging

### Ejecutar Tests con PDB (Python Debugger)
```bash
nosetests --pdb          # Entra en debugger al fallar
nosetests --pdb-failures # Solo en failures
```

### Ver Output de Print Statements
```bash
nosetests -s             # No captura stdout
nosetests --nocapture    # Igual que -s
```

### Ver Warnings
```bash
nosetests -w             # Muestra warnings
```

### Tests con Profiling
```bash
nosetests --with-profile
```

---

## 🔧 Troubleshooting

### Limpiar Base de Datos de Tests
```bash
rm test.db
rm development.db
```

### Reinstalar Dependencias
```bash
pip install --upgrade -r requirements.txt
```

### Verificar Imports
```bash
python -c "from service import app; print('OK')"
python -c "from service.models import Book; print('OK')"
```

### Ver Variables de Entorno
```bash
printenv | grep DATABASE
printenv | grep FLASK
```

### Verificar ChromeDriver (para BDD)
```bash
chromedriver --version
which chromedriver
```

---

## 🎯 Workflows Comunes

### Workflow TDD Completo
```bash
# 1. Limpiar
coverage erase
rm test.db

# 2. Ejecutar tests
nosetests -v --with-coverage --cover-package=service

# 3. Ver coverage detallado
coverage report -m

# 4. Generar HTML report
coverage html
```

### Workflow BDD Completo
```bash
# Terminal 1: Iniciar app
honcho start

# Terminal 2: Ejecutar BDD
behave -v

# Verificar que todos los escenarios pasen
```

### Workflow Pre-Commit
```bash
# Antes de hacer commit, verificar:
nosetests && coverage report --fail-under=95
```

### Workflow Pre-Push
```bash
# Antes de push a GitHub:
coverage erase
nosetests --with-coverage --cover-package=service
coverage report --fail-under=95
behave
```

---

## 📝 Configuración en setup.cfg

El archivo `setup.cfg` configura nose automáticamente:

```ini
[nosetests]
verbosity=2
with-spec=1
spec-color=1
with-coverage=1
cover-erase=1
cover-package=service
cover-min-percentage=95
```

Por eso solo necesitas ejecutar:
```bash
nosetests
```

---

## 💡 Tips Pro

### Correr Tests Rápido (sin coverage)
```bash
nosetests --no-coverage
```

### Ver Solo Tests que Fallan
```bash
nosetests --failed
```

### Randomizar Orden de Tests
```bash
nosetests --randomize
```

### Tests en Paralelo (más rápido)
```bash
# Instalar plugin primero:
pip install nose-parallel
nosetests --processes=4
```

### Watch Mode (re-ejecutar al cambiar archivos)
```bash
# Instalar plugin:
pip install sniffer
sniffer  # Se re-ejecuta automáticamente
```

---

## 🎓 Checklist Final

Antes de considerar el proyecto completo:

### TDD:
- [ ] `nosetests` - Todos los tests pasan ✅
- [ ] `coverage report -m` - Coverage ≥95% ✅
- [ ] Sin warnings importantes ✅
- [ ] Todos los métodos CRUD testeados ✅
- [ ] Todos los endpoints testeados ✅

### BDD:
- [ ] `behave` - Todos los escenarios pasan ✅
- [ ] 7+ escenarios implementados ✅
- [ ] UI funciona correctamente ✅
- [ ] Step definitions completos ✅

### General:
- [ ] App inicia sin errores: `honcho start` ✅
- [ ] README completo ✅
- [ ] .gitignore configurado ✅
- [ ] Código limpio y documentado ✅

---

## 📚 Comandos de Referencia Rápida

```bash
# Setup
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt

# TDD
nosetests                    # Tests básicos
nosetests -v                 # Verbose
coverage report -m           # Coverage detallado

# BDD (en terminal separada)
honcho start                 # Iniciar app
behave                       # Ejecutar BDD
behave -v                    # Verbose

# Cleanup
rm *.db                      # Limpiar databases
coverage erase               # Limpiar coverage

# Git
git add .
git commit -m "mensaje"
git push
```

---

**Guarda este archivo como referencia rápida durante tu desarrollo!** 📌

Para más detalles, consulta el README.md principal del proyecto.
