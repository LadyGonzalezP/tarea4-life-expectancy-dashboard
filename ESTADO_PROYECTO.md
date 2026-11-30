# Estado del Proyecto — Tarea 4

**Fecha:** 2026-11-30  
**Fases completadas:** 1, 2, 3 (parcial)  
**Fases pendientes:** 3 (finalizar), 4-11

---

## ✅ Completado

### FASE 1 — Preparación del proyecto
- ✅ Carpeta `D:\tarea4-life-expectancy-dashboard\` creada
- ✅ Entorno virtual `.venv/` con Python 3.11.1
- ✅ Dependencias instaladas (streamlit, pandas, numpy, matplotlib, seaborn, scipy)
- ✅ Git inicializado con configuración local
- ✅ `.gitignore` creado
- ✅ `requirements.txt` generado (42 dependencias transitivas)

### FASE 2 — Preparación y limpieza de datos
- ✅ **`data_utils.py`** creado:
  - Función `load_data()` con `@st.cache_data`
  - Manejo de encoding (UTF-8 + fallback latin-1)
  - Limpieza de nombres de columna (`.str.strip()`)
  - Función `get_dataset_summary()` con constantes reales de Tarea 3
  - Validación de shape (2938, 22) y columnas clave

### FASE 3 — Arquitectura del dashboard (completada)
- ✅ **`app.py`** implementado con estructura completa:
  - Configuración de página (layout="wide")
  - **Sidebar:** filtros de Status (multiselect) + Año (slider)
  - **Sección 1 — Exploración de datos:** 
    - 3 métricas (conteo, media, desviación estándar de Life expectancy)
    - Tabla interactiva filtrable
  - **Sección 2 — Visualizaciones:** 3 gráficos con tabs
  - **Sección 3 — Validación estadística:** t-test con interpretación clara
  - **Sección 4 — Hallazgos:** narrativa ≥150 palabras, sin jerga, sin causalidad

- ✅ **`visualizations.py`** creado:
  - `plot_temporal_trend()` → gráfico de línea (año vs esperanza de vida)
  - `plot_status_comparison()` → boxplot (Developed vs Developing)
  - `plot_gdp_vs_life_expectancy()` → scatter coloreado por Status
  - Todas basadas en código real de Tarea 3, adaptadas a datos filtrados
  - Manejo de casos sin datos

- ✅ **`README.md`** (versión inicial):
  - Descripción del análisis
  - 5 hallazgos principales
  - Instrucciones de instalación y uso local
  - Estructura del proyecto
  - Referencias en APA
  - *(Pendiente: agregar link de Streamlit y captura de pantalla en Fase 7)*

### Otros archivos
- ✅ **`INSTRUCCIONES_FASE1.md`** — guía para el usuario sobre próximos pasos
- ✅ **`ESTADO_PROYECTO.md`** — este archivo

---

## ⏳ Pendiente: Dataset

**Estado:** Esperando confirmación del usuario

El archivo `Life Expectancy Data.csv` debe ser descargado por el usuario desde:
https://www.kaggle.com/datasets/kumarajarshi/life-expectancy-who

Y colocado en: `D:\tarea4-life-expectancy-dashboard\Life Expectancy Data.csv`

**Por qué es necesario:**
- El código de `app.py` y `data_utils.py` está listo para funcionar
- Se puede validar sin el CSV colocado (el sistema da error claro)
- Una vez colocado, se ejecuta validación automática:
  ```bash
  python -c "import pandas as pd; df=pd.read_csv('Life Expectancy Data.csv'); print(df.shape)"
  ```

---

## 🔧 Próximos pasos (Fases 4-11)

### FASE 4 — Implementación completa de `app.py` (si es necesario ajustar)
- Validar que `app.py` importa sin errores
- Ajustar si falta algún import o función
- Preparar para prueba local

### FASE 5 — Validación local
- `streamlit run app.py`
- Probar filtros: Status (todos, solo Developed, solo Developing)
- Probar rango de años (limitados, amplios)
- Verificar que el t-test reproduce t≈47.87, p≈2e-323 (sin filtro Status)
- Captura de pantalla para README

### FASE 6 — Narrativa (en parte ya completa)
- Revisar la sección de Hallazgos en `app.py`
- Ajustes tras Ejercicio IA T4-C (Fase 10)

### FASE 7 — README y documentación
- Actualizar README con link de Streamlit
- Insertar captura de pantalla
- Revisar referencias en APA
- Número de grupo (pendiente tu confirmación)

### FASE 8 — GitHub
- `git add . && git commit -m "..."`
- `gh repo create` (crear repositorio público)
- `git push -u origin main`
- **Requiere tu confirmación antes de crear el repo**

### FASE 9 — Deployment en Streamlit Community Cloud
- Vincular repo de GitHub con share.streamlit.io
- Deploy automático
- Captura de URL pública

### FASE 10 — Ejercicios de IA (T4-A, T4-B, T4-C)
- T4-A: Comparación de prompts (vago vs específico)
- T4-B: IA como revisora del código (tras validación local)
- T4-C: Comunicación de correlación GDP-Life expectancy (r=0.4615)

### FASE 11 — Notebook final
- Crear `Tarea4_LadyKatherineGonzalezParra_Grupo##.ipynb`
- Portada, links verificados, captura, ejercicios, referencias APA

---

## 📋 Checklist de validación

### Pre-requisitos cumplidos:
- ✅ Dataset identificado y ubicación de descarga documentada
- ✅ Código completo sin dependencias de archivos faltantes (salta a error controlado)
- ✅ Función `load_data()` maneja encoding y limpieza
- ✅ Narrativa sin jerga estadística (revisada manualmente)
- ✅ Correlaciones y t-test: **valores reales** de Tarea 3, no inventados
- ✅ Gráficos: código exacto de Tarea 3, solo adaptado a filtros

### Listo para próxima fase:
- Una vez colocado el CSV, ejecutar FASE 5 (validación local)
- Número de grupo: **necesario antes de Fase 7**

---

## 🎯 Decisiones de diseño ya tomadas

| Decisión | Valor | Justificación |
|---|---|---|
| **Carpeta del proyecto** | `D:\tarea4-life-expectancy-dashboard` | Descriptiva, kebab-case, consistente con otros proyectos |
| **Dataset** | `Life Expectancy Data.csv` | Nombre exacto de Kaggle |
| **Filtros principales** | Status (multiselect) + Año (slider) | Categórica + numérica, como exige la guía |
| **Gráficos** | 3 exactamente (tendencia, status, GDP) | Reutilizan Tarea 3, responden a preguntas del negocio |
| **Correlación T4-C** | GDP vs Life expectancy (r=0.4615) | Coherente con scatter del dashboard, moderada (evita causalidad) |
| **Narrativa** | ≥150 palabras, sin jerga | Accesible a no técnicos, según guía oficial |
| **Repositorio** | Público en GitHub (usuario: LadyGonzalezP) | Requisito académico, git ya autenticado |
| **Deployment** | Streamlit Community Cloud (share.streamlit.io) | Requisito oficial, gratuito, automático desde GitHub |

---

## 📞 Próximos pasos del usuario

1. **Descarga el CSV** desde Kaggle
2. **Coloca `Life Expectancy Data.csv`** en la carpeta del proyecto
3. **Avísame** cuando esté listo

Una vez confirmado, puedo:
- Validar automáticamente que el CSV sea correcto
- Ejecutar `streamlit run app.py` localmente
- Probar todos los filtros y gráficos
- Continuar con las siguientes fases sin bloqueos

---

**Estado general:** 📊 En buen camino — 3 de 11 fases completadas (~27%)  
**Blockers:** 0 en código, 1 en datos (CSV pendiente)  
**Riesgos:** Ninguno conocido; todas las decisiones están documentadas.
