# 🚀 QUICK START - Inicio Rápido

## ⚡ 3 Minutos para Empezar

### 1️⃣ Setup (1 minuto)
```bash
cd tdd-bdd-practice
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2️⃣ Tests TDD (1 minuto)
```bash
nosetests
```
✅ Verás: "Ran 27 tests in X.XXXs" - PASSED

### 3️⃣ Tests BDD (1 minuto)
```bash
# Terminal 1:
honcho start

# Terminal 2:
behave
```
✅ Verás: "9 scenarios passed, 0 failed"

---

## 📋 Checklist Rápido

### Antes de GitHub:
- [ ] `nosetests` → todos pasan
- [ ] `coverage report` → >95%
- [ ] `behave` → 9 escenarios pasan
- [ ] App corre: `honcho start`

### Para subir a GitHub:
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin <tu-url>
git push -u origin main
```

---

## 🎯 Archivos Importantes

### Para el Proyecto Final (URLs de GitHub):
1. `tests/factories.py`
2. `tests/test_models.py`
3. `tests/test_routes.py`
4. `service/routes.py`
5. `features/steps/load_steps.py`
6. `features/books.feature`
7. `features/steps/web_steps.py`

---

## 📚 Documentación Completa

- **README.md** → Guía completa del proyecto
- **RESUMEN_FINAL.md** → Este documento resumen
- **GITHUB_INSTRUCTIONS.md** → Cómo subir a GitHub
- **PRACTICE_VS_FINAL.md** → Diferencias con proyecto final
- **TESTING_COMMANDS.md** → Comandos de testing

---

## ⚠️ Si algo falla:

```bash
# Limpiar y reintentar
rm *.db
coverage erase
pip install -r requirements.txt
nosetests
```

---

## ✅ Listo para Certificación

Si todos los tests pasan:
- ✅ Entiendes TDD
- ✅ Entiendes BDD
- ✅ Puedes hacer el proyecto final
- ✅ Solo cambiar Books → Products

---

**¡Éxito! 🎉**
