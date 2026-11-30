# Instrucciones para completar el Notebook Final

**Archivo a completar:** `Tarea4_LadyKatherineGonzalezParra_GrupoXX.ipynb`

---

## ¿Qué contiene el notebook?

El notebook debe incluir exactamente esto (según la guía oficial UNAD):

1. **Portada** ✓ (ya creada)
2. **Link verificado del dashboard** ← Actualizar con tu URL de Streamlit
3. **Link del repositorio GitHub** ✓ (https://github.com/LadyGonzalezP/tarea4-life-expectancy-dashboard)
4. **Captura del dashboard** ← Debes tomar una captura local
5. **Ejercicio IA T4-A** ← Ver EJERCICIOS_IA_T4.md
6. **Ejercicio IA T4-B** ← Ver EJERCICIOS_IA_T4.md
7. **Ejercicio IA T4-C** ← Ver EJERCICIOS_IA_T4.md
8. **Referencias en APA** ✓ (incluidas)

---

## Pasos para completar el notebook

### 1. Cambiar el nombre del archivo (IMPORTANTE)

Actualmente: `Tarea4_LadyKatherineGonzalezParra_GrupoXX.ipynb`

**DEBES CAMBIAR `XX` por tu número de grupo:**

Ejemplo: Si tu grupo es 03, el nombre debe ser:
```
Tarea4_LadyKatherineGonzalezParra_Grupo03.ipynb
```

**Comando:**
```bash
mv Tarea4_LadyKatherineGonzalezParra_GrupoXX.ipynb Tarea4_LadyKatherineGonzalezParra_Grupo##.ipynb
```

---

### 2. Actualizar link del dashboard

Una vez que hayas completado el deploy en Streamlit Community Cloud (Fase 9):

**En el notebook, busca:**
```
https://[tu-usuario]-tarea4-life-expectancy-dashboard.streamlit.app
```

**Y reemplázalo con tu URL real, por ejemplo:**
```
https://ladygonzalezp-tarea4-life-expectancy-dashboard.streamlit.app
```

---

### 3. Agregar captura de pantalla

Toma una captura local del dashboard:

```bash
# Ejecuta el dashboard localmente
streamlit run app.py
```

Luego:
1. Abre `http://localhost:8501` en tu navegador
2. Toma una captura de pantalla (Shift+Prt Scn)
3. Guárdala en la carpeta `assets/` como `dashboard_screenshot.png`

**En el notebook:**
```markdown
![Dashboard](assets/dashboard_screenshot.png)
```

---

### 4. Copiar Ejercicios de IA del archivo EJERCICIOS_IA_T4.md

Los 3 ejercicios (T4-A, T4-B, T4-C) están completamente documentados en:
```
EJERCICIOS_IA_T4.md
```

**Para cada ejercicio:**
1. Abre el archivo `EJERCICIOS_IA_T4.md`
2. Copia la sección correspondiente (T4-A, T4-B o T4-C)
3. Pégala como celdas Markdown en el notebook

**En Jupyter:**
- Crea celdas nuevas: `Esc` + `M` (Markdown)
- Pega el contenido de cada sección

---

### 5. Verificar que el notebook contenga TODO

**Checklist final:**
- [ ] Portada con tus datos (nombre, grupo, fecha)
- [ ] Link del dashboard (URL actualizada)
- [ ] Link del repositorio GitHub
- [ ] Captura del dashboard (`assets/dashboard_screenshot.png`)
- [ ] Ejercicio T4-A completo
- [ ] Ejercicio T4-B completo
- [ ] Ejercicio T4-C completo
- [ ] Referencias en APA
- [ ] Nombre del archivo con grupo correcto

---

## Archivos de referencia

| Archivo | Propósito |
|---|---|
| `EJERCICIOS_IA_T4.md` | Contiene los 3 ejercicios IA listos para copiar |
| `README.md` | Hallazgos principales y links |
| `INSTRUCCIONES_STREAMLIT_DEPLOY.md` | Pasos para publicar en Streamlit |

---

## Después de completar el notebook

1. **Guárdalo** en la carpeta del proyecto
2. **Verifica** que se abre sin errores:
   ```bash
   jupyter notebook Tarea4_LadyKatherineGonzalezParra_Grupo##.ipynb
   ```
3. **Crea un commit final:**
   ```bash
   git add Tarea4_LadyKatherineGonzalezParra_Grupo##.ipynb
   git commit -m "Fase 11: Notebook final completado y listo para entrega"
   git push
   ```
4. **Descarga** el notebook desde el repositorio GitHub
5. **Sube** a la plataforma UNAD en el entorno de evaluación

---

## Resumen del estado final

Cuando hayas completado TODO:

✅ Dashboard publicado en Streamlit (URL pública)  
✅ Código en GitHub (repositorio público)  
✅ Notebook con todas las secciones  
✅ Número de grupo en el nombre del archivo  
✅ Referencias en APA  

**Resultado:** Tarea 4 100% completada y lista para entregar.

---

**Preguntas frecuentes:**

**P: ¿Puedo cambiar el orden de los ejercicios?**  
R: NO. La guía exige: T4-A, luego T4-B, luego T4-C.

**P: ¿Debo incluir el código de Python?**  
R: NO. Los ejercicios de IA son texto/Markdown. El código está en GitHub.

**P: ¿Qué pasa si mi grupo tiene 2 dígitos?**  
R: Ejemplo: Grupo 03 → `Grupo03` (no Grupo3)

**P: ¿Necesito comentarios en las celdas?**  
R: NO. Las secciones Markdown explican todo. Las celdas de código (si las incluyes) deben tener docstrings.

---

**Cuando todo esté listo, ¡envialo!**
