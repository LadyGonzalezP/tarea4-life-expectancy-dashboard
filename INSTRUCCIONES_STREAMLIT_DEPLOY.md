# Instrucciones para Deploy en Streamlit Community Cloud

## 🚀 Paso a paso

### 1. Accede a Streamlit Community Cloud
- Ve a: https://share.streamlit.io
- Inicia sesión con tu cuenta de GitHub (LadyGonzalezP)

### 2. Crea una nueva aplicación
- Haz clic en **"New app"** (esquina superior derecha)
- Selecciona:
  - **Repository:** `LadyGonzalezP/tarea4-life-expectancy-dashboard`
  - **Branch:** `master`
  - **Main file path:** `app.py`

### 3. Espera a que se complete el deploy
- Streamlit instalará las dependencias automáticamente desde `requirements.txt`
- Proceso típico: 2-5 minutos
- Verás el log de instalación en tiempo real

### 4. Obtén la URL pública
Una vez que el deploy termine, tu dashboard estará en:
```
https://[tu-usuario]-[nombre-repo].streamlit.app
```

Probablemente:
```
https://ladygonzalezp-tarea4-life-expectancy-dashboard.streamlit.app
```

### 5. Actualiza el README
Una vez que tengas la URL, edita `README.md` y reemplaza:
```markdown
**[Abre el dashboard aquí](https://life-expectancy-dashboard.streamlit.app)**
```
Con tu URL real.

---

## 📋 Troubleshooting

### "App not found"
- Verifica que el repositorio sea **público** (no privado)
- Verifica que `app.py` esté en la raíz

### "Module not found: scipy"
- Verifica que `requirements.txt` incluya `scipy` (ya está incluido)
- Streamlit necesita ~3 minutos para instalar todas las dependencias

### "Runtime Error: Life Expectancy Data.csv not found"
- Verifica que el CSV esté en el repositorio GitHub (ya está incluido)
- El archivo debe estar en la raíz de la carpeta del proyecto

---

## ⏱️ Tiempo esperado
- Instalación de dependencias: 2-5 minutos
- Inicialización del app: 1-2 minutos
- **Total:** 3-7 minutos desde hacer clic en "New app"

---

## ✅ Después del deploy

Una vez que el dashboard está publicado:

1. **Prueba los filtros** en la URL pública
2. **Copia la URL final** para agregarla al README
3. **Haz commit del README actualizado**:
   ```bash
   git add README.md
   git commit -m "Fase 9: URL de Streamlit Cloud agregada"
   git push
   ```

---

¿Necesitas ayuda con algún paso? Avísame.
