# COPY-PASTE RÁPIDO — Notebook en 15 minutos

## OPCIÓN 1: Usar Jupyter (MÁS FÁCIL)

### Paso 1: Renombrar archivo
```bash
# Cambiar GrupoXX por tu número (ejemplo: Grupo03)
mv Tarea4_LadyKatherineGonzalezParra_GrupoXX.ipynb Tarea4_LadyKatherineGonzalezParra_Grupo03.ipynb
```

### Paso 2: Abrir en Jupyter
```bash
jupyter notebook Tarea4_LadyKatherineGonzalezParra_Grupo03.ipynb
```

### Paso 3: Copiar ejercicios IA

En el notebook abierto en Jupyter:

**Para cada ejercicio (T4-A, T4-B, T4-C):**

1. Crea una celda nueva: `Esc + M` (te cambia a Markdown)
2. Abre el archivo `EJERCICIOS_IA_T4.md`
3. Busca la sección del ejercicio:
   - `# EJERCICIO IA T4-A` 
   - `# EJERCICIO IA T4-B`
   - `# EJERCICIO IA T4-C`
4. Copia TODO el contenido de esa sección
5. Pega en la celda Markdown del notebook
6. Presiona Ctrl+Enter para confirmar

### Paso 4: Agregar captura

1. Ejecuta en una terminal:
```bash
streamlit run app.py
```

2. En tu navegador se abre `http://localhost:8501`

3. Toma captura: **Shift + Prt Scn** (o lo que uses en tu sistema)

4. Guarda la captura como: `assets/dashboard_screenshot.png`

5. En el notebook, crea una celda Markdown y escribe:
```markdown
![Dashboard](assets/dashboard_screenshot.png)
```

### Paso 5: Actualizar link del dashboard

En la sección "Enlaces" del notebook, busca:
```
https://[tu-usuario]-tarea4-life-expectancy-dashboard.streamlit.app
```

Y reemplázalo con tu URL real de Streamlit (tras hacer el deploy).

### Paso 6: Guardar
```
Ctrl+S en Jupyter
```

---

## OPCIÓN 2: Script automático (ALTERNATIVA)

```bash
# Este script prepara la carpeta estructura
python3 << 'EOF'
import shutil
import os

# Crear estructura de carpetas
os.makedirs("assets", exist_ok=True)

# Copiar archivo de referencia
shutil.copy("EJERCICIOS_IA_T4.md", "assets/EJERCICIOS_IA_T4_REFERENCIA.md")

print("✓ Estructura preparada")
print("✓ Abre EJERCICIOS_IA_T4_REFERENCIA.md en assets/")
print("✓ Copia secciones al notebook manualmente")
EOF
```

---

## COPIAR-PEGAR RÁPIDO (CTRL+C, CTRL+V)

### De este archivo:
```
D:\tarea4-life-expectancy-dashboard\EJERCICIOS_IA_T4.md
```

### A este archivo:
```
D:\tarea4-life-expectancy-dashboard\Tarea4_LadyKatherineGonzalezParra_Grupo##.ipynb
```

**Secciones a copiar:**
- `# EJERCICIO IA T4-A — COMPARACIÓN DE PROMPTS`
- `# EJERCICIO IA T4-B — IA COMO REVISORA DEL CÓDIGO`
- `# EJERCICIO IA T4-C — COMUNICACIÓN DE RESULTADOS ESTADÍSTICOS`

---

## CHECKLIST FINAL (5 min)

- [ ] Notebook renombrado con tu grupo
- [ ] Captura del dashboard en `assets/dashboard_screenshot.png`
- [ ] T4-A copiado en Markdown
- [ ] T4-B copiado en Markdown
- [ ] T4-C copiado en Markdown
- [ ] Link del dashboard actualizado (tras deploy)
- [ ] Guardado con Ctrl+S
- [ ] Sin errores de Markdown

---

## TOTAL DE TIEMPO

- **Renombrar archivo:** 1 min
- **Copiar ejercicios (3 × 2 min):** 6 min
- **Tomar captura:** 2 min
- **Guardar:** 1 min
- **Buffer:** 5 min

**TOTAL: ~15 minutos**

---

## ¿ATASCADO?

Si no funciona algo:

1. Ejecuta verificación:
```bash
bash VERIFICACION_COMPLETA.sh
```

2. Lee el error y revisa:
   - `INSTRUCCIONES_NOTEBOOK_FINAL.md`
   - `ENTREGA_LISTA.md`

3. Contacta con soporte UNAD

---

**¡LISTO! Después de esto, solo falta el deploy en Streamlit (manual en la web).**
