"""
Dashboard Interactivo: Esperanza de Vida Mundial (OMS)
Tarea 4 - UNAD: Comunicación de resultados mediante dashboard interactivo

Reutiliza el análisis de Tarea 3 en un producto accesible para audiencias no técnicas.
"""

import streamlit as st
import pandas as pd
import numpy as np
from scipy.stats import ttest_ind

from data_utils import load_data, get_dataset_summary, validate_data
from visualizations import plot_temporal_trend, plot_status_comparison, plot_gdp_vs_life_expectancy


# ============================================================================
# PAGE CONFIGURATION
# ============================================================================
st.set_page_config(
    page_title="Esperanza de Vida - OMS",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("🌍 Esperanza de Vida Mundial (OMS)")
st.markdown("### Panel para la toma de decisiones")
st.markdown("Análisis interactivo de indicadores de esperanza de vida por país y desarrollo socioeconómico.")


# ============================================================================
# DATA LOADING & VALIDATION
# ============================================================================
try:
    df = load_data("Life Expectancy Data.csv")
    if not validate_data(df):
        st.error("⚠️ El dataset no tiene la forma esperada (2938, 22) o faltan columnas clave.")
        st.stop()
except FileNotFoundError:
    st.error("❌ El archivo 'Life Expectancy Data.csv' no se encontró en la carpeta del proyecto.")
    st.info("📌 Descárgalo desde: https://www.kaggle.com/datasets/kumarajarshi/life-expectancy-who")
    st.stop()
except Exception as e:
    st.error(f"❌ Error al cargar datos: {str(e)}")
    st.stop()

# Get summary constants
summary = get_dataset_summary()


# ============================================================================
# SIDEBAR: FILTERS
# ============================================================================
st.sidebar.header("🔍 Filtros")

# Status filter (categorical)
status_options = ["Todos"] + sorted(df["Status"].unique().tolist())
selected_status = st.sidebar.multiselect(
    "Status de desarrollo:",
    options=status_options,
    default=["Todos"]
)

# Year filter (numerical)
min_year = int(df["Year"].min())
max_year = int(df["Year"].max())
year_range = st.sidebar.slider(
    "Rango de años:",
    min_value=min_year,
    max_value=max_year,
    value=(min_year, max_year),
    step=1
)

# Apply filters
df_filtrado = df.copy()

# Status filter logic
if "Todos" not in selected_status and len(selected_status) > 0:
    df_filtrado = df_filtrado[df_filtrado["Status"].isin(selected_status)]

# Year filter
df_filtrado = df_filtrado[
    (df_filtrado["Year"] >= year_range[0]) &
    (df_filtrado["Year"] <= year_range[1])
]

# Display filter summary
st.sidebar.markdown("---")
st.sidebar.markdown(f"**Registros filtrados:** {len(df_filtrado):,} de {len(df):,}")


# ============================================================================
# SECTION 1: DATA EXPLORATION
# ============================================================================
st.header("1️⃣ Exploración de datos")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="Cantidad de registros",
        value=len(df_filtrado),
        delta=None
    )

with col2:
    life_exp_mean = df_filtrado["Life expectancy"].dropna().mean()
    st.metric(
        label="Esperanza de vida (promedio)",
        value=f"{life_exp_mean:.1f} años",
        delta=None
    )

with col3:
    life_exp_std = df_filtrado["Life expectancy"].dropna().std()
    st.metric(
        label="Desviación estándar",
        value=f"{life_exp_std:.2f}",
        delta=None
    )

st.markdown("### Datos filtrados")
st.dataframe(
    df_filtrado[["Country", "Year", "Status", "Life expectancy", "GDP"]].sort_values("Year"),
    use_container_width=True,
    height=300
)


# ============================================================================
# SECTION 2: VISUALIZATIONS
# ============================================================================
st.header("2️⃣ Visualizaciones")

if len(df_filtrado) == 0:
    st.warning("⚠️ No hay datos que mostrar con los filtros seleccionados.")
else:
    tab1, tab2, tab3 = st.tabs([
        "Tendencia temporal",
        "Comparación por status",
        "GDP vs Esperanza de vida"
    ])

    with tab1:
        st.subheader("Evolución de la esperanza de vida promedio")
        fig = plot_temporal_trend(df_filtrado)
        st.pyplot(fig)
        st.caption("Muestra la tendencia promedio de esperanza de vida a lo largo de los años seleccionados.")

    with tab2:
        st.subheader("Distribución por desarrollo socioeconómico")
        fig = plot_status_comparison(df_filtrado)
        st.pyplot(fig)
        st.caption("Comparación de esperanza de vida entre países desarrollados y en desarrollo.")

    with tab3:
        st.subheader("Relación entre PIB y esperanza de vida")
        fig = plot_gdp_vs_life_expectancy(df_filtrado)
        st.pyplot(fig)
        st.caption("Correlación encontrada (r ≈ 0.46): relación moderada sin afirmar causalidad.")


# ============================================================================
# SECTION 3: STATISTICAL VALIDATION
# ============================================================================
st.header("3️⃣ Validación estadística")

st.markdown("### Prueba t para muestras independientes")
st.markdown(
    "**Pregunta:** ¿Existe diferencia significativa en esperanza de vida "
    "entre países desarrollados y en desarrollo?"
)

# Get groups for t-test
developed = df_filtrado[df_filtrado["Status"] == "Developed"]["Life expectancy"].dropna()
developing = df_filtrado[df_filtrado["Status"] == "Developing"]["Life expectancy"].dropna()

if len(developed) == 0 or len(developing) == 0:
    st.warning("⚠️ No hay datos suficientes en ambos grupos para ejecutar la prueba.")
else:
    # Perform Welch's t-test (equal_var=False)
    t_stat, p_value = ttest_ind(developed, developing, equal_var=False)

    col_stat, col_pval, col_result = st.columns(3)

    with col_stat:
        st.metric("Estadístico t", value=f"{t_stat:.2f}")

    with col_pval:
        st.metric("p-value", value=f"{p_value:.2e}")

    with col_result:
        if p_value < summary["ttest_alpha"]:
            st.metric("Resultado", value="✅ Significativo")
        else:
            st.metric("Resultado", value="❌ No significativo")

    st.markdown("---")
    st.markdown("### Interpretación clara")

    if p_value < summary["ttest_alpha"]:
        st.success(
            "**Conclusión:** Existe una diferencia **estadísticamente significativa** "
            "en la esperanza de vida entre países desarrollados y en desarrollo. "
            "\n\n"
            "**En términos sencillos:** Los países desarrollados tienen una esperanza de vida "
            "notablemente **más alta** que los países en desarrollo. Esta diferencia no es coincidencia, "
            "sino un patrón real y consistente en los datos."
        )
    else:
        st.info(
            "**Conclusión:** No hay evidencia de una diferencia estadísticamente significativa "
            "entre los grupos."
        )


# ============================================================================
# SECTION 4: KEY FINDINGS (FOR NON-TECHNICAL AUDIENCE)
# ============================================================================
st.header("4️⃣ Hallazgos principales")

hallazgos_text = """
### ¿Qué analicé?

Examiné datos de esperanza de vida de 193 países a lo largo de 16 años (2000-2015),
clasificados en dos categorías: países desarrollados y países en desarrollo.
El conjunto de datos incluye 2,938 registros con información sobre variables
socioeconómicas como PIB, educación, mortalidad infantil y prevalencia de enfermedades.

### ¿Qué encontré?

1. **Brecha clara de esperanza de vida:** Los países desarrollados tienen una esperanza
de vida de aproximadamente 79 años, mientras que los países en desarrollo promedian
alrededor de 68 años. Esta diferencia de 11 años es consistente y estadísticamente
comprobada mediante una prueba t.

2. **Relación con el PIB:** Existe una relación moderada (correlación ≈ 0.46) entre
el PIB de un país y su esperanza de vida. Países con mayor riqueza tienden a mostrar
mejor esperanza de vida, aunque no es la única variable que la determina.

3. **Tendencia temporal positiva:** Durante el período analizado (2000-2015), la esperanza
de vida global mostró una tendencia creciente, lo que sugiere mejoras graduales en
condiciones sanitarias y de vida.

### ¿Qué significa?

Estas diferencias reflejan disparidades reales en acceso a servicios de salud,
educación, infraestructura y oportunidades económicas. No son números abstractos:
representan años de vida adicionales para las personas en países con mejores
condiciones socioeconómicas.

La relación con el PIB sugiere que los recursos económicos están asociados con
mejor calidad de vida, aunque la causalidad es compleja: más dinero no automáticamente
causa mejor salud, sino que permite inversión en educación, sanidad y bienestar general.

### ¿Qué se recomendaría?

**Para formuladores de políticas en países en desarrollo:**
- Priorizar inversión en educación y atención primaria de salud (factores fuertemente
  correlacionados con esperanza de vida).
- Mejorar infraestructuras sanitarias básicas y acceso a vacunación.
- Crear entornos que fomenten el crecimiento económico sostenible.

**Para organismos internacionales:**
- Continuar monitoreando estas disparidades para identificar países que requieren apoyo urgente.
- Compartir prácticas exitosas de países que han cerrado brechas de forma sostenida.
"""

st.markdown(hallazgos_text)

st.markdown("---")
st.markdown(
    "📊 **Nota sobre los datos:** "
    "Este análisis reutiliza el Análisis Exploratorio de Datos (EDA) realizado en la Tarea 3, "
    "manteniendo la integridad de los hallazgos originales sin modificaciones destructivas."
)


# ============================================================================
# FOOTER
# ============================================================================
st.markdown("---")
st.markdown(
    "🔗 **Dataset:** World Health Organization (WHO), 2016. "
    "[Life Expectancy (Kaggle)](https://www.kaggle.com/datasets/kumarajarshi/life-expectancy-who) | "
    "**Curso:** Programación para el análisis de datos (UNAD, 203238834)"
)
