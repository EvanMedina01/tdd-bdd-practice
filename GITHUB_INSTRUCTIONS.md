# 🚀 Guía Rápida: Subir Proyecto a GitHub

## Pasos para Subir este Proyecto a GitHub

### 1️⃣ Descargar y Descomprimir el Proyecto

Descarga la carpeta `tdd-bdd-practice` y descomprímela en tu computadora.

### 2️⃣ Abrir Terminal en la Carpeta del Proyecto

```bash
cd tdd-bdd-practice
```

### 3️⃣ Crear Repositorio en GitHub

1. Ve a https://github.com
2. Click en el botón **"+"** (arriba a la derecha) → **"New repository"**
3. Nombre del repositorio: `tdd-bdd-practice` (o el que prefieras)
4. Descripción: "TDD & BDD Practice Project - Book Service API"
5. **NO marques** "Initialize with README" (ya tienes uno)
6. Click en **"Create repository"**

### 4️⃣ Comandos Git para Subir el Proyecto

Copia y pega estos comandos en tu terminal (reemplaza `TU-USUARIO` con tu usuario de GitHub):

```bash
# Inicializar Git
git init

# Agregar todos los archivos
git add .

# Hacer el primer commit
git commit -m "Initial commit: TDD & BDD Book Service with full test coverage"

# Conectar con tu repositorio de GitHub
git remote add origin https://github.com/TU-USUARIO/tdd-bdd-practice.git

# Cambiar a rama main
git branch -M main

# Subir a GitHub
git push -u origin main
```

### 5️⃣ Verificar que se Subió Correctamente

Ve a tu repositorio en GitHub: `https://github.com/TU-USUARIO/tdd-bdd-practice`

Deberías ver:
- ✅ Todos los archivos del proyecto
- ✅ El README.md con la documentación
- ✅ La estructura de carpetas completa

---

## 📋 URLs que Necesitarás para el Proyecto Final

Cuando hagas el proyecto final de certificación, necesitarás proporcionar URLs de GitHub similares a estas:

### Ejemplo de URLs (reemplaza con las tuyas):

1. **factories.py**  
   `https://github.com/TU-USUARIO/tdd-bdd-practice/blob/main/tests/factories.py`

2. **test_models.py**  
   `https://github.com/TU-USUARIO/tdd-bdd-practice/blob/main/tests/test_models.py`

3. **test_routes.py**  
   `https://github.com/TU-USUARIO/tdd-bdd-practice/blob/main/tests/test_routes.py`

4. **routes.py (implementation)**  
   `https://github.com/TU-USUARIO/tdd-bdd-practice/blob/main/service/routes.py`

5. **load_steps.py**  
   `https://github.com/TU-USUARIO/tdd-bdd-practice/blob/main/features/steps/load_steps.py`

6. **books.feature**  
   `https://github.com/TU-USUARIO/tdd-bdd-practice/blob/main/features/books.feature`

7. **web_steps.py**  
   `https://github.com/TU-USUARIO/tdd-bdd-practice/blob/main/features/steps/web_steps.py`

---

## 🔗 Cómo Obtener las URLs Correctas

1. Ve a tu repositorio en GitHub
2. Navega al archivo que necesitas
3. Click en el archivo para abrirlo
4. Copia la URL del navegador

### Formato de URL:
```
https://github.com/TU-USUARIO/NOMBRE-REPO/blob/main/RUTA/AL/ARCHIVO
```

---

## ✅ Checklist Antes de Subir

Antes de hacer `git push`, verifica:

- [ ] Todos los tests pasan: `nosetests`
- [ ] Code coverage >95%: `coverage report -m`
- [ ] BDD tests pasan: `behave` (con app corriendo)
- [ ] README.md está completo
- [ ] .gitignore está incluido (para no subir archivos innecesarios)

---

## 🆘 Solución de Problemas

### Error: "Permission denied"
```bash
# Configura tu Git con tus credenciales
git config --global user.name "Tu Nombre"
git config --global user.email "tu@email.com"
```

### Error: "Repository not found"
Verifica que la URL del repositorio sea correcta y que el repositorio exista en GitHub.

### Error: "Updates were rejected"
```bash
# Si ya existe contenido en GitHub, haz pull primero
git pull origin main --allow-unrelated-histories
git push origin main
```

---

## 📝 Comandos Git Útiles

```bash
# Ver estado de tus cambios
git status

# Ver historial de commits
git log --oneline

# Ver archivos que serán incluidos
git ls-files

# Ver el remote configurado
git remote -v

# Agregar cambios específicos
git add archivo.py

# Hacer commit de cambios específicos
git commit -m "Descripción del cambio"

# Subir cambios
git push
```

---

## 🎯 Próximos Pasos Después de Subir

1. ✅ Verifica que el repositorio esté público (o privado según prefieras)
2. ✅ Agrega un screenshot del coverage report al README
3. ✅ Agrega badges de build status si usas CI/CD
4. ✅ Comparte el link con colegas o en tu portfolio

---

**¡Listo! Ya tienes tu proyecto en GitHub y estás preparado para el proyecto final de certificación.** 🎉

Para cualquier duda, consulta el README.md principal del proyecto.
