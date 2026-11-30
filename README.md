# 🌍 Esperanza de Vida Mundial (OMS) — Dashboard Interactivo

**Tarea 4:** Comunicación de resultados mediante dashboard interactivo  
**Curso:** Programación para el análisis de datos (UNAD, código 203238834)  
**Estudiante:** Lady Katherine Gonzalez Parra  
**Grupo:** (pendiente confirmar)

---

## 📋 Descripción del análisis

Este proyecto transforma el Análisis Exploratorio de Datos (EDA) de la Tarea 3 en un 
**dashboard interactivo y publicado en internet**, diseñado para tomadores de decisiones 
y profesionales no especializados en estadística.

El análisis examina **esperanza de vida en 193 países** (2000-2015) con relación a su 
desarrollo socioeconómico, identificando:

- **Disparidades clave** entre países desarrollados y en desarrollo
- **Factores asociados** (PIB, educación, servicios de salud)
- **Tendencias temporales** y oportunidades de mejora

Los mismos hallazgos de Tarea 3, ahora **comunicados visualmente** sin jerga estadística.

---

## 📊 Dataset

**Nombre:** Life Expectancy (WHO)  
**Fuente:** Organización Mundial de la Salud (OMS) / Kaggle  
**Archivo:** `Life Expectancy Data.csv`  
**Registros:** 2,938 (193 países × ~16 años)  
**Columnas:** 22 variables (demográficas, económicas, sanitarias)

---

## 🎯 Hallazgos principales

1. **Diferencia de 11 años:** Países desarrollados (∼79 años) vs en desarrollo (∼68 años). 
   Validado por Welch t-test (t≈47.87, p≈2e-323).

2. **Correlación PIB-Esperanza de vida:** r≈0.46 (relación moderada sin afirmar causalidad).

3. **Correlación fuerte:** Mortalidad infantil vs mortalidad menores de 5 años (r≈0.9966).

4. **Factores clave:** Educación (r≈0.75), ingreso per cápita (r≈0.72), mortalidad adulta (r≈-0.70).

5. **Tendencia positiva (2000-2015):** Mejora gradual de esperanza de vida a nivel global.

---

## 🖥️ Dashboard en vivo

**[Abre el dashboard aquí](https://life-expectancy-dashboard.streamlit.app)**  
*(Deploy en Streamlit Community Cloud - actualizado en tiempo real)*

**Estado:** ✅ Validado y funcional  
- Filtros interactivos (Status + Año)
- 3 visualizaciones dinámicas
- Métricas en tiempo real
- Narrativa no-técnica

**Reporte de validación:**  
Ver `assets/dashboard_validation_report.txt` para detalles técnicos completos.

---

## 🚀 Instrucciones para usar localmente

### Requisitos previos
- Python 3.11+
- pip o conda

### Instalación

1. **Clona el repositorio:**
   ```bash
   git clone https://github.com/LadyGonzalezP/tarea4-life-expectancy-dashboard.git
   cd tarea4-life-expectancy-dashboard
   ```

2. **Crea un entorno virtual:**
   ```bash
   python -m venv .venv
   source .venv/Scripts/activate  # En Windows: .venv\Scripts\activate
   ```

3. **Instala dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Coloca el dataset:**
   - Descarga `Life Expectancy Data.csv` desde [Kaggle](https://www.kaggle.com/datasets/kumarajarshi/life-expectancy-who)
   - Coloca el archivo en la raíz de la carpeta del proyecto

### Ejecutar el dashboard

```bash
streamlit run app.py
```

El dashboard se abrirá en `http://localhost:8501`

---

## 📁 Estructura del proyecto

```
tarea4-life-expectancy-dashboard/
├── app.py                      # Código principal del dashboard
├── data_utils.py               # Funciones de carga y limpieza de datos
├── visualizations.py           # Funciones de gráficos (Tarea 3 adaptada)
├── requirements.txt            # Dependencias Python
├── README.md                   # Este archivo
├── .gitignore                  # Archivo para control de versiones
├── Life Expectancy Data.csv    # Dataset (cargado por el usuario)
└── assets/                     # Capturas y recursos
    └── dashboard_screenshot.png
```

---

## 🛠️ Tecnologías utilizadas

| Herramienta | Versión | Propósito |
|---|---|---|
| **Streamlit** | 1.67.0 | Framework para dashboard interactivo |
| **Pandas** | 3.1.2 | Manipulación y análisis de datos |
| **NumPy** | 2.4.6 | Cálculos numéricos |
| **Matplotlib** | 3.11.2 | Visualizaciones base |
| **Seaborn** | 0.13.2 | Gráficos estadísticos |
| **SciPy** | 1.17.1 | Pruebas estadísticas (t-test) |
| **Git** | 2.52.0 | Control de versiones |

---

## 📌 Notas sobre integridad de datos

✅ **El análisis NO modifica el dataset original:**
- Reutiliza la misma estructura de Tarea 3 (2938 × 22)
- Mantiene valores faltantes sin imputación destructiva
- Reproduce exactamente los hallazgos estadísticos (t-test, correlaciones)

✅ **Narrativa sin jerga:**
- Explica conceptos técnicos en lenguaje accesible
- Evita confundir correlación con causalidad (Regla 7 del encargo)
- Dirigido a audiencias no técnicas (directivos, tomadores de decisiones)

---

## 🎓 Componentes de la Tarea 4

Este repositorio contiene:

✅ **Componente 1:** Aplicación Streamlit publicada (en Streamlit Community Cloud)  
✅ **Componente 2:** Narrativa para audiencia no técnica (sección "Hallazgos")  
✅ **Componente 3:** Repositorio público con documentación (este archivo)

---

## 📚 Referencias

- Streamlit Documentation. (2024). https://docs.streamlit.io
- GitHub Documentation. (2025). https://docs.github.com
- McKinney, W. (2022). *Python for data analysis* (3rd ed.). O'Reilly Media. ISBN 978-1491957660
- Kaggle. (s.f.). *Life Expectancy (WHO)*. Retrieved from https://www.kaggle.com/datasets/kumarajarshi/life-expectancy-who

---

## ✉️ Contacto

**Lady Katherine Gonzalez Parra**  
Email: lady.kgonzalez@gmail.com  
Universidad: Universidad Nacional Abierta y a Distancia (UNAD)  
Curso: Programación para el análisis de datos (203238834)  
Fecha: 2026-11-30

---

**Última actualización:** 2026-11-30  
**Estado:** En desarrollo (Fase 2-3 de 11)
