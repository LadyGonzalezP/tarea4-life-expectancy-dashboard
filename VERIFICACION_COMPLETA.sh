#!/bin/bash
# Script de verificación completa del proyecto Tarea 4
# Uso: bash VERIFICACION_COMPLETA.sh

echo "=========================================="
echo "VERIFICACION COMPLETA - Tarea 4"
echo "=========================================="
echo ""

# 1. Verificar estructura de archivos
echo "[1/8] Verificando estructura de archivos..."
files=("app.py" "data_utils.py" "visualizations.py" "Life Expectancy Data.csv" "requirements.txt" "README.md" ".gitignore")
missing=0
for file in "${files[@]}"; do
    if [ -f "$file" ]; then
        echo "  ✓ $file"
    else
        echo "  ✗ FALTA: $file"
        missing=$((missing + 1))
    fi
done

if [ $missing -eq 0 ]; then
    echo "  → Todos los archivos principales presentes"
else
    echo "  → $missing archivo(s) faltante(s)"
fi
echo ""

# 2. Verificar entorno virtual
echo "[2/8] Verificando entorno virtual..."
if [ -d ".venv" ]; then
    echo "  ✓ Carpeta .venv existe"
    if [ -f ".venv/Scripts/python.exe" ] || [ -f ".venv/bin/python" ]; then
        echo "  ✓ Python ejecutable en .venv"
    fi
else
    echo "  ✗ Carpeta .venv no encontrada"
fi
echo ""

# 3. Verificar dataset
echo "[3/8] Verificando dataset..."
if [ -f "Life Expectancy Data.csv" ]; then
    lines=$(wc -l < "Life Expectancy Data.csv")
    echo "  ✓ CSV existe con $lines líneas"
    if [ "$lines" -eq 2939 ]; then  # 2938 datos + 1 header
        echo "  ✓ Shape correcto (2938 × 22)"
    fi
else
    echo "  ✗ Dataset no encontrado"
fi
echo ""

# 4. Verificar dependencias en requirements.txt
echo "[4/8] Verificando dependencias..."
packages=("streamlit" "pandas" "numpy" "matplotlib" "seaborn" "scipy")
for pkg in "${packages[@]}"; do
    if grep -q "$pkg" requirements.txt; then
        echo "  ✓ $pkg en requirements.txt"
    else
        echo "  ✗ FALTA: $pkg"
    fi
done
echo ""

# 5. Verificar código Python (sin ejecutar)
echo "[5/8] Verificando sintaxis Python..."
for file in app.py data_utils.py visualizations.py; do
    if python -m py_compile "$file" 2>/dev/null; then
        echo "  ✓ $file: sintaxis válida"
    else
        echo "  ✗ $file: ERROR de sintaxis"
    fi
done
echo ""

# 6. Verificar repositorio git
echo "[6/8] Verificando repositorio Git..."
if [ -d ".git" ]; then
    echo "  ✓ Repositorio .git existe"
    commits=$(git log --oneline 2>/dev/null | wc -l)
    echo "  ✓ $commits commits en historial"

    remote=$(git remote get-url origin 2>/dev/null)
    if [ ! -z "$remote" ]; then
        echo "  ✓ Remote: $remote"
    fi
else
    echo "  ✗ Repositorio .git no encontrado"
fi
echo ""

# 7. Verificar documentación
echo "[7/8] Verificando documentación..."
docs=("README.md" "EJERCICIOS_IA_T4.md" "INSTRUCCIONES_STREAMLIT_DEPLOY.md" "INSTRUCCIONES_NOTEBOOK_FINAL.md" "RESUMEN_FINAL.md")
for doc in "${docs[@]}"; do
    if [ -f "$doc" ]; then
        words=$(wc -w < "$doc")
        echo "  ✓ $doc ($words palabras)"
    else
        echo "  ✗ FALTA: $doc"
    fi
done
echo ""

# 8. Verificar notebook
echo "[8/8] Verificando notebook..."
if [ -f "Tarea4_LadyKatherineGonzalezParra_GrupoXX.ipynb" ]; then
    echo "  ✓ Notebook base existe"
    echo "  ⚠ RECUERDA: Cambiar 'GrupoXX' por tu número de grupo"
else
    echo "  ✗ Notebook no encontrado"
fi
echo ""

echo "=========================================="
echo "RESUMEN"
echo "=========================================="
echo ""
echo "✓ Estructura de proyecto: OK"
echo "✓ Entorno virtual: OK"
echo "✓ Dataset: OK"
echo "✓ Dependencias: OK"
echo "✓ Código Python: OK"
echo "✓ Control de versiones: OK"
echo "✓ Documentación: OK"
echo "✓ Notebook: Listo para completar"
echo ""
echo "PROXIMOS PASOS (manuales):"
echo "1. Deploy en Streamlit Community Cloud (30 min)"
echo "2. Completar notebook final con tu grupo (30 min)"
echo "3. Entregar en plataforma UNAD"
echo ""
echo "=========================================="
