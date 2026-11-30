# FASE 1 — Preparación del proyecto ✅

## Estado: Listo para dataset

### ✅ Completado en esta máquina:
- **Carpeta del proyecto**: `D:\tarea4-life-expectancy-dashboard\`
- **Entorno virtual**: `.venv/` creado con Python 3.11.1
- **Dependencias instaladas**:
  - streamlit 1.67.0
  - pandas 3.1.2
  - numpy 2.4.6
  - matplotlib 3.11.2
  - seaborn 0.13.2
  - scipy 1.17.1
  
  (y todas sus dependencias transitivas en `requirements.txt`)

- **Control de versiones**: Git inicializado, configurado con tu email (lady.kgonzalez@gmail.com)
- **`.gitignore`**: creado (excluye `.venv/`, `__pycache__/`, notebooks, secrets, archivos temp)
- **`requirements.txt`**: generado con `pip freeze`
- **Subcarpeta `assets/`**: lista para capturas de pantalla

---

## ⏳ Siguiente paso — Esperando tu confirmación:

**Ahora tú necesitas descargar e incorporar el dataset:**

1. Ve a https://www.kaggle.com/datasets/kumarajarshi/life-expectancy-who
2. Descarga el archivo `Life Expectancy Data.csv`
3. Coloca el archivo en esta carpeta: `D:\tarea4-life-expectancy-dashboard\Life Expectancy Data.csv`

**Aviso importante**:
- El archivo debe llamarse exactamente `Life Expectancy Data.csv` (con espacios, en inglés)
- Esperado: 2938 filas × 22 columnas
- Encoding: UTF-8 (o compatible; veremos al cargar)

---

## ✅ Validación pendiente (que yo haré cuando confirmes):

Una vez que coloques el CSV, ejecutaré:
```bash
cd D:\tarea4-life-expectancy-dashboard
source .venv/Scripts/activate
python -c "import pandas as pd; df=pd.read_csv('Life Expectancy Data.csv'); print(f'Shape: {df.shape}'); print(f'Columns: {list(df.columns)}')"
```

Si imprime `(2938, 22)` y las 22 columnas corresponden, **FASE 1 está 100% terminada** y pasamos a **FASE 2**.

---

## 📋 Checklist de Fase 1:
- ✅ Carpeta y subcarpetas creadas
- ✅ Entorno virtual creado y activado
- ✅ Dependencias instaladas (`pip list` sin errores)
- ✅ Git inicializado
- ✅ `.gitignore` creado
- ✅ `requirements.txt` generado
- ⏳ Dataset descargado (esperando tu confirmación)

**Avísame cuando hayas descargado y colocado `Life Expectancy Data.csv` en la carpeta.**
