# ============================================
# DASHBOARD FIJO - ANÁLISIS DE USO DE MOODLE Y SIRINGUERO NET
# ============================================
# Este script carga los datos directamente desde el CSV incrustado.
# No requiere subir archivo.
# ============================================

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import re
from io import BytesIO, StringIO
from scipy import stats

# ============================================
# DATOS DE LA ENCUESTA (incrustados)
# ============================================
CSV_DATA = """Marca temporal","1.-Edad:","2.-Sexo:","3.-¿En qué semestre te encuentras?  ","4.-¿Tienes conocimiento sobre el uso de la plataforma Moodle y la aplicación Siringuero Net?  ","5.-¿Con qué frecuencia utilizas Siringuero Net?","6.-¿Conoces la plataforma Moodle?","7.-¿Utilizas Siringuero Net para consultar tus notas académicas?  ","8.-¿Que plataformas utilizan con mayor frecuencia tus docentes?  ","9.-¿Utilizas Siringuero Net para revisar información académica?","10.-¿Consideras que el uso de otras plataformas educativas por parte de los docentes mejora el aprendizaje?","11.-¿Siringuero Net te ayuda a controlar tus actividades académicas?  ","12.-¿Con qué frecuencia tienes dificultades al usar Moodle o Siringuero Net? ","13.- ¿Prefieres utilizar plataformas virtuales para complementar tus clases presenciales?  ","14.-¿Las plataformas utilizadas por los docentes facilitan la entrega de tarea y al acceso al material de estudio?  ","15.-¿Consideras que el uso de Moodle y Siringuero Net mejora tu rendimiento académico?  "
"2026/04/27 7:28:16 p. m. GMT-4","18","Masculino","1° Semestre","No","A veces","Si","A veces","otra","Si","Si","Si","Frecuentemente","Si","Siempre","Si"
"2026/04/27 7:35:09 p. m. GMT-4","19 años ","Masculino","1° Semestre","Solo en Siriguero Net","A veces","No","Siempre","Classroom","Si","Si","Si","A veces","Si","A veces","Si"
"2026/04/27 7:35:57 p. m. GMT-4","19","Masculino","1° Semestre","Si","Frecuentemente","Si","Siempre","Classroom","Si","Si","Si","A veces","Si","A veces","Si"
"2026/04/28 8:08:48 a. m. GMT-4","19","Masculino","1° Semestre","Si","A veces","Si","Frecuentemente","Classroom","Si","Si","Si","A veces","Si","A veces","Si"
"2026/04/28 8:09:32 a. m. GMT-4","23","Masculino","3° Semestre","No","A veces","Si","Siempre","Classroom","Si","No","Si","A veces","Si","Siempre","No"
"2026/04/28 8:10:57 a. m. GMT-4","22","Masculino","1° Semestre","Solo en Siriguero Net","A veces","Si","Frecuentemente","Classroom","No","Si","Si","A veces","Si","A veces","Si"
"2026/04/28 8:15:52 a. m. GMT-4","18","Masculino","1° Semestre","No","Siempre","No","Siempre","Classroom","Si","Si","No","A veces","No","Siempre","Si"
"2026/04/28 8:16:10 a. m. GMT-4","18","Masculino","1° Semestre","Si","Frecuentemente","Si","Siempre","otra","No","Si","Si","A veces","Si","Frecuentemente","Si"
"2026/04/28 8:16:13 a. m. GMT-4","18","Prefiero no decirlo","1° Semestre","Solo en Siriguero Net","A veces","","Frecuentemente","otra","Si","Si","Si","Siempre","Si","A veces","Si"
"2026/04/28 8:16:54 a. m. GMT-4","18","Masculino","","No","A veces","Si","Frecuentemente","otra","No","Si","Si","Frecuentemente","No","Siempre","Si"
"2026/04/28 8:16:55 a. m. GMT-4","18","Masculino","1° Semestre","Si","Frecuentemente","Si","Frecuentemente","otra","Si","Si","Si","A veces","Si","Frecuentemente","Si"
"2026/04/28 8:17:15 a. m. GMT-4","","Masculino","1° Semestre","Si","A veces","Si","A veces","Classroom","Si","Si","Si","A veces","Si","",""
"2026/04/28 8:19:16 a. m. GMT-4","18","Femenino","1° Semestre","Si","A veces","Si","A veces","otra","No","Si","No","A veces","Si","A veces","Si"
"2026/04/28 8:24:15 a. m. GMT-4","19","Masculino","3° Semestre","Si","Frecuentemente","Si","Siempre","Classroom","Si","Si","Si","Frecuentemente","Si","Frecuentemente","Si"
"2026/04/28 8:26:55 a. m. GMT-4","18","Masculino","3° Semestre","Si","A veces","Si","Siempre","otra","Si","Si","Si","A veces","Si","Frecuentemente","Si"
"2026/04/28 8:27:07 a. m. GMT-4","20","Masculino","3° Semestre","Si","Frecuentemente","Si","Siempre","Classroom","Si","Si","Si","A veces","No","Siempre","Si"
"2026/04/28 8:27:47 a. m. GMT-4","20","Masculino","1° Semestre","Si","Frecuentemente","Si","Siempre","otra","Si","Si","Si","A veces","Si","Frecuentemente","Si"
"2026/04/28 8:27:56 a. m. GMT-4","20","Masculino","3° Semestre","Si","Siempre","Si","Siempre","otra","Si","Si","Si","A veces","No","Siempre","Si"
"2026/04/28 8:29:35 a. m. GMT-4","20","Masculino","3° Semestre","Si","A veces","Si","Frecuentemente","Classroom","Si","Si","Si","Frecuentemente","No","Frecuentemente","Si"
"2026/04/28 12:13:30 p. m. GMT-4","21","Femenino","7° Semestre","Si","A veces","Si","Siempre","Classroom","Si","Si","Si","A veces","Si","Frecuentemente","Si"
"2026/04/28 12:17:53 p. m. GMT-4","2738848","Prefiero no decirlo","","Solo en Siriguero Net","Nunca","No","Nunca","otra","No","No","No","Nunca","No","Nunca","No"
"2026/04/28 12:31:36 p. m. GMT-4","32","Femenino","7° Semestre","Si","Siempre","Si","Siempre","Classroom","Si","No","Si","Nunca","Si","Siempre","Si"
"2026/04/28 12:45:19 p. m. GMT-4","19","","","Si","","","","","","No","Si","Frecuentemente","Si","Siempre","Si"
"2026/04/28 1:46:07 p. m. GMT-4","","Masculino","7° Semestre","Si","Frecuentemente","Si","Siempre","Google Meet","Si","Si","Si","Nunca","No","Siempre","Si"
"2026/04/28 3:03:00 p. m. GMT-4","21","Femenino","7° Semestre","Si","Frecuentemente","Si","Siempre","Classroom","Si","No","Si","Nunca","No","A veces","No"
"2026/04/28 5:00:33 p. m. GMT-4","24","Masculino","7° Semestre","Si","Frecuentemente","Si","Siempre","Classroom","No","Si","No","A veces","Si","Frecuentemente","Si"
"2026/04/29 9:49:10 a. m. GMT-4","19","Masculino","1° Semestre","No","A veces","No","A veces","otra","Si","Si","Si","A veces","Si","Siempre","Si"
"2026/04/29 9:49:26 a. m. GMT-4","19","Masculino","1° Semestre","Si","A veces","No","Siempre","otra","Si","No","Si","A veces","Si","Frecuentemente","Si"
"2026/04/29 10:19:34 a. m. GMT-4","30","Femenino","5° Semestre","Si","Siempre","Si","Siempre","Classroom","No","Si","Si","A veces","Si","A veces","Si"
"2026/06/25 12:01:13 p. m. GMT-4","21","Masculino","5° Semestre","Si","Frecuentemente","Si","Siempre","Classroom","Si","Si","Si","Siempre","Si","Frecuentemente","Si"
"2026/06/26 8:28:09 a. m. GMT-4","22","Prefiero no decirlo","3° Semestre","Si","Frecuentemente","Si","Siempre","otra","Si","Si","Si","A veces","Si","Siempre","Si"
"2026/06/26 8:28:22 a. m. GMT-4","29","Masculino","3° Semestre","Si","Frecuentemente","Si","Siempre","otra","No","Si","No","Frecuentemente","Si","Frecuentemente","No"
"2026/06/26 8:33:20 a. m. GMT-4","20","Masculino","3° Semestre","Si","A veces","Si","Frecuentemente","otra","No","Si","No","A veces","Si","A veces","No"
"2026/06/26 8:37:13 a. m. GMT-4","20","Masculino","3° Semestre","Si","Frecuentemente","Si","Siempre","Classroom","No","Si","No","A veces","Si","Siempre","Si"
"2026/06/26 8:37:30 a. m. GMT-4","20","Masculino","3° Semestre","Si","A veces","Si","Siempre","Classroom","No","Si","Si","A veces","Si","A veces","No"
"2026/06/26 8:38:06 a. m. GMT-4","21","Masculino","3° Semestre","Si","A veces","Si","Siempre","otra","No","Si","No","A veces","Si","A veces","No"
"2026/06/26 9:04:58 a. m. GMT-4","19","Masculino","3° Semestre","Si","Frecuentemente","Si","Frecuentemente","otra","Si","Si","Si","A veces","Si","Frecuentemente","Si"
"2026/06/26 9:07:19 a. m. GMT-4","19","Femenino","3° Semestre","Solo en Siriguero Net","A veces","Si","A veces","otra","No","No","Si","A veces","Si","A veces","No"
"2026/06/26 9:12:51 a. m. GMT-4","19","Masculino","3° Semestre","Solo en Moodle","A veces","Si","Siempre","Google Meet","Si","Si","Si","A veces","Si","Siempre","Si"
"2026/06/26 9:23:18 a. m. GMT-4","16","Masculino","3° Semestre","Si","Frecuentemente","Si","Siempre","otra","Si","No","Si","Frecuentemente","No","Siempre","No"
"2026/06/26 9:26:07 a. m. GMT-4","20","Masculino","5° Semestre","Si","Frecuentemente","Si","Siempre","Classroom","Si","Si","Si","A veces","No","Frecuentemente","Si"
"2026/06/26 9:46:16 a. m. GMT-4","19","Masculino","3° Semestre","Si","Frecuentemente","Si","Siempre","Google Meet","Si","Si","Si","A veces","Si","Frecuentemente","Si"
"2026/06/26 9:49:33 a. m. GMT-4","19","Masculino","3° Semestre","Si","Frecuentemente","Si","Siempre","Google Meet","No","Si","Si","Nunca","Si","A veces","No"
"2026/06/26 10:40:12 a. m. GMT-4","19","Masculino","3° Semestre","Si","A veces","Si","Siempre","Google Meet","Si","Si","Si","A veces","No","Frecuentemente","No"
"2026/06/26 10:40:35 a. m. GMT-4","27","Masculino","3° Semestre","Si","Siempre","Si","Siempre","Microsotf Teams","Si","Si","Si","A veces","","Frecuentemente","Si"
"2026/06/26 10:41:05 a. m. GMT-4","26","Prefiero no decirlo","3° Semestre","No","Nunca","No","Nunca","otra","No","Si","No","Siempre","Si","Nunca","No"
"2026/06/26 10:44:33 a. m. GMT-4","22","Masculino","3° Semestre","Si","A veces","Si","Nunca","otra","Si","No","Si","Nunca","Si","Nunca","Si"
"2026/06/26 11:54:03 a. m. GMT-4","18","Masculino","1° Semestre","Si","A veces","Si","Frecuentemente","Classroom","Si","Si","Si","A veces","Si","A veces","Si"
"2026/06/27 6:41:52 a. m. GMT-4","19","Masculino","1° Semestre","Solo en Moodle","A veces","Si","Nunca","Classroom","No","No","No","Siempre","Si","Frecuentemente","No"
"2026/06/27 8:54:25 a. m. GMT-4","20","Masculino","1° Semestre","Si","Frecuentemente","Si","Frecuentemente","otra","Si","No","Si","A veces","No","A veces","Si"
"2026/06/27 5:24:46 p. m. GMT-4","20","Masculino","1° Semestre","Solo en Moodle","Nunca","Si","Nunca","otra","No","Si","No","Nunca","No","Frecuentemente","Si"
"2026/06/27 5:30:28 p. m. GMT-4","19","Masculino","1° Semestre","No","Frecuentemente","No","A veces","Classroom","No","No","No","Nunca","Si","Nunca","No"
"2026/06/27 5:31:39 p. m. GMT-4","19","Masculino","1° Semestre","Si","A veces","Si","A veces","Classroom","Si","Si","Si","Frecuentemente","No","A veces","Si"
"2026/06/27 5:35:00 p. m. GMT-4","20","Masculino","1° Semestre","Si","Siempre","Si","Siempre","otra","Si","Si","Si","Frecuentemente","No","Frecuentemente","Si"
"2026/06/27 5:35:31 p. m. GMT-4","21","Masculino","3° Semestre","Si","Siempre","Si","Siempre","Classroom","Si","Si","Si","Siempre","No","Siempre","Si"
"2026/06/27 5:36:37 p. m. GMT-4","19","Masculino","1° Semestre","No","A veces","Si","A veces","Classroom","Si","Si","Si","Siempre","No","Frecuentemente","Si"
"2026/06/27 5:36:37 p. m. GMT-4","18","Masculino","1° Semestre","Si","A veces","Si","A veces","Classroom","No","No","Si","Siempre","Si","","Si"
"2026/06/27 5:37:45 p. m. GMT-4","21","Masculino","1° Semestre","Solo en Moodle","Frecuentemente","No","Siempre","Classroom","No","No","No","Frecuentemente","Si","Frecuentemente","No"
"2026/06/27 5:37:47 p. m. GMT-4","22","Masculino","1° Semestre","Solo en Siriguero Net","Frecuentemente","Si","Frecuentemente","otra","Si","Si","Si","Siempre","Si","A veces","No"
"2026/06/27 5:39:36 p. m. GMT-4","26","Masculino","5° Semestre","Si","Siempre","Si","Siempre","otra","Si","Si","Si","Siempre","No","Frecuentemente","Si"
"2026/06/27 5:39:56 p. m. GMT-4","25","Masculino","7° Semestre","Si","Siempre","Si","Siempre","otra","Si","Si","Si","Siempre","No","Siempre","Si"
"2026/06/27 5:40:47 p. m. GMT-4","27","Femenino","7° Semestre","Si","A veces","Si","A veces","otra","Si","Si","Si","Siempre","No","A veces","Si"
"2026/06/27 5:41:24 p. m. GMT-4","28","Femenino","5° Semestre","Si","Siempre","Si","Siempre","otra","Si","No","Si","Siempre","No","A veces","Si"
"2026/06/27 5:42:16 p. m. GMT-4","24","Femenino","5° Semestre","Si","Siempre","Si","Frecuentemente","Classroom","Si","Si","Si","Siempre","No","Frecuentemente","Si"
"2026/06/27 5:43:09 p. m. GMT-4","22","Masculino","1° Semestre","Si","Frecuentemente","Si","A veces","Classroom","Si","Si","No","Nunca","Si","Nunca","No"
"2026/06/27 5:44:21 p. m. GMT-4","23","Masculino","1° Semestre","No","A veces","No","Siempre","otra","Si","Si","No","Siempre","Si","Frecuentemente","No"
"2026/06/27 5:44:48 p. m. GMT-4","23","Masculino","1° Semestre","Solo en Siriguero Net","Siempre","Si","Siempre","Microsotf Teams","Si","No","Si","A veces","No","Frecuentemente","No"
"2026/06/27 5:45:39 p. m. GMT-4","20","Masculino","1° Semestre","Solo en Moodle","Frecuentemente","Si","Frecuentemente","Microsotf Teams","No","Si","No","Nunca","Si","A veces","Si"
"2026/06/27 5:46:10 p. m. GMT-4","19","Masculino","3° Semestre","No","Siempre","No","A veces","Classroom","Si","Si","Si","Frecuentemente","Si","Siempre","Si"
"2026/06/27 5:46:43 p. m. GMT-4","22","Masculino","3° Semestre","Si","Frecuentemente","Si","Frecuentemente","Classroom","Si","Si","Si","Siempre","No","A veces","Si"
"2026/06/27 5:47:22 p. m. GMT-4","19","Femenino","1° Semestre","Si","Frecuentemente","Si","Frecuentemente","Classroom","Si","Si","Si","Frecuentemente","No","Frecuentemente","Si"
"2026/06/27 6:06:04 p. m. GMT-4","21","Masculino","3° Semestre","Si","Frecuentemente","Si","Siempre","Classroom","Si","Si","Si","Siempre","Si","Siempre","No"
"""

# ============================================
# CONFIGURACIÓN INICIAL
# ============================================

st.set_page_config(
    page_title="Análisis - Uso de Moodle y Siringuero Net",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

plt.style.use('ggplot')
sns.set_style("whitegrid")

# ============================================
# FUNCIÓN PARA CARGAR CSV DESDE STRING
# ============================================

@st.cache_data
def cargar_datos_desde_string(csv_string):
    try:
        df = pd.read_csv(StringIO(csv_string), encoding='latin-1', header=0)
        
        # Eliminar columna de marca temporal si existe
        for col in df.columns:
            if 'Marca temporal' in col or 'marca' in col.lower():
                df = df.drop(columns=[col])
                break
        
        # Limpiar nombres
        df.columns = [col.strip().strip('"').strip() for col in df.columns]
        df = df.dropna(axis=1, how='all')
        
        # Limpiar celdas de texto
        for col in df.columns:
            if df[col].dtype == 'object':
                df[col] = df[col].astype(str).str.strip()
                df[col] = df[col].replace(['', 'nan', 'NaN', 'None'], 'No especificado')
        
        # Convertir columna de edad a numérico (maneja errores)
        for col in df.columns:
            if 'edad' in col.lower() or 'Edad' in col:
                df[col] = pd.to_numeric(df[col], errors='coerce')
        
        return df
    except Exception as e:
        st.error(f"Error al cargar datos: {str(e)}")
        return None

# ============================================
# FUNCIONES AUXILIARES (igual que antes)
# ============================================

def clasificar_variable(df, col):
    if 'edad' in col.lower() or df[col].dtype in ['int64', 'float64']:
        try:
            numeros = pd.to_numeric(df[col], errors='coerce').dropna()
            if len(numeros) > 0:
                return 'Cuantitativa'
        except:
            pass
    if df[col].nunique() <= 20 or df[col].dtype == 'object':
        return 'Cualitativa'
    return 'Cualitativa'

def obtener_subtipo(df, col, tipo):
    if tipo == 'Cuantitativa':
        datos = pd.to_numeric(df[col], errors='coerce').dropna()
        if len(datos) > 0:
            if all(x.is_integer() for x in datos):
                return 'Discreta'
            else:
                return 'Continua'
        return 'No determinado'
    else:
        valores = df[col].dropna().unique()
        palabras_orden = ['nunca', 'siempre', 'frecuentemente', 'a veces', 
                         'excelente', 'bueno', 'regular', 'malo']
        for val in valores:
            if isinstance(val, str):
                if any(palabra in val.lower() for palabra in palabras_orden):
                    return 'Ordinal'
        return 'Nominal'

# ============================================
# CARGA DE DATOS
# ============================================

with st.spinner("📂 Cargando datos de la encuesta..."):
    df = cargar_datos_desde_string(CSV_DATA)

if df is None or len(df) == 0:
    st.error("❌ No se pudieron cargar los datos.")
    st.stop()

# ============================================
# TÍTULO PRINCIPAL
# ============================================

st.title("📚 Análisis de Uso de Moodle y Siringuero Net")
st.markdown("### Estudio sobre el aprendizaje en Ingeniería de Sistemas - UAP")
st.markdown("---")

# ============================================
# SIDEBAR
# ============================================

with st.sidebar:
    st.markdown("## 📚 Moodle & Siringuero Net")
    st.markdown("### 📋 Datos precargados")
    st.success(f"✅ {len(df)} estudiantes encuestados")
    st.caption(f"Archivo: analisis_moodle_siringuero.csv")
    
    st.markdown("---")
    st.markdown("### 🎯 Fase de análisis:")
    
    fase_analisis = st.radio(
        "",
        ["📊 Panel de Datos Base", "📊 Dashboard Ejecutivo", "📈 Variables Cualitativas", 
         "🔢 Variables Cuantitativas", "📊 Dashboard General", "📐 Análisis de Dispersión y Simetría", 
         "📋 Análisis por Pregunta"],
        index=0
    )
    
    st.markdown("---")
    st.markdown("### 👨‍🏫 Información")
    st.markdown("**Docente:** Lic. Eduardo Zubieta")
    st.markdown("**UAP - Estadística**")
    st.markdown("**Tema:** Uso de Moodle y Siringuero Net")
    st.markdown("**Carrera:** Ingeniería de Sistemas")

# ============================================
# VISTA PREVIA (siempre visible)
# ============================================

with st.expander("📋 Vista previa de datos", expanded=False):
    st.dataframe(df.head(10), use_container_width=True)
    st.caption(f"Total: {len(df)} filas, {len(df.columns)} columnas")

# ============================================
# SECCIONES DE ANÁLISIS (igual que antes)
# ============================================

# (Aquí se copia todo el bloque de análisis del código original,
#  pero sin la condición de archivo is not None.
#  Se mantienen todas las secciones: Panel de Datos Base, Dashboard Ejecutivo, etc.)
# ============================================
# PANEL DE DATOS BASE
# ============================================
if fase_analisis == "📊 Panel de Datos Base":
    st.header("📊 Panel de Datos Base")
    
    tipos = []
    subtipos = []
    for col in df.columns:
        tipo = clasificar_variable(df, col)
        subtipo = obtener_subtipo(df, col, tipo)
        tipos.append(tipo)
        subtipos.append(subtipo)
    
    preguntas_df = pd.DataFrame({
        'N°': range(1, len(df.columns) + 1),
        'Variable': df.columns,
        'Tipo': tipos,
        'Subtipo': subtipos,
        'Valores únicos': df.nunique().values
    })
    st.dataframe(preguntas_df, use_container_width=True)
    
    st.subheader("📊 Resumen de respuestas")
    for col in df.columns:
        with st.expander(f"📌 {col}"):
            if clasificar_variable(df, col) == 'Cuantitativa':
                datos_num = pd.to_numeric(df[col], errors='coerce').dropna()
                if len(datos_num) > 0:
                    st.write(f"Media: {datos_num.mean():.2f}")
                    st.write(f"Mediana: {datos_num.median():.2f}")
                    st.write(f"Desv. Estándar: {datos_num.std():.2f}")
                    st.write(f"Mínimo: {datos_num.min():.2f}")
                    st.write(f"Máximo: {datos_num.max():.2f}")
            else:
                valores = df[col].value_counts()
                st.dataframe(valores, use_container_width=True)

# ============================================
# DASHBOARD EJECUTIVO
# ============================================
elif fase_analisis == "📊 Dashboard Ejecutivo":
    st.header("📊 Dashboard Ejecutivo")
    st.markdown("### Resumen rápido de los datos principales")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("📋 Total estudiantes", len(df))
    with col2:
        st.metric("📊 Variables", len(df.columns))
    with col3:
        num_vars = sum(1 for col in df.columns if clasificar_variable(df, col) == 'Cuantitativa')
        st.metric("🔢 Variables cuantitativas", num_vars)
    with col4:
        cat_vars = len(df.columns) - num_vars
        st.metric("📈 Variables cualitativas", cat_vars)
    
    st.markdown("---")
    
    # Edad
    col_edad = None
    for col in df.columns:
        if 'edad' in col.lower() or 'Edad' in col:
            col_edad = col
            break
    
    if col_edad:
        st.subheader("👤 Distribución de Edad")
        datos_edad = pd.to_numeric(df[col_edad], errors='coerce').dropna()
        datos_edad = datos_edad[datos_edad > 0]
        
        if len(datos_edad) > 0:
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("📊 Media", f"{datos_edad.mean():.2f} años")
            with col2:
                st.metric("📈 Mediana", f"{datos_edad.median():.2f} años")
            with col3:
                st.metric("📉 Desv. Estándar", f"{datos_edad.std():.2f} años")
            
            col1, col2 = st.columns(2)
            with col1:
                fig, ax = plt.subplots(figsize=(6, 4))
                n_bins = min(int(np.ceil(1 + 3.322 * np.log10(len(datos_edad)))), 15)
                ax.hist(datos_edad, bins=n_bins, edgecolor='black', color='steelblue', alpha=0.7)
                ax.axvline(datos_edad.mean(), color='red', linestyle='--', label=f'Media: {datos_edad.mean():.2f}')
                ax.axvline(datos_edad.median(), color='green', linestyle='--', label=f'Mediana: {datos_edad.median():.2f}')
                ax.set_title('Distribución de edades')
                ax.set_xlabel('Edad (años)')
                ax.set_ylabel('Frecuencia')
                ax.legend()
                plt.tight_layout()
                st.pyplot(fig)
                plt.close()
            
            with col2:
                fig, ax = plt.subplots(figsize=(6, 3))
                ax.boxplot(datos_edad, vert=False, patch_artist=True,
                           boxprops=dict(facecolor='lightblue'),
                           medianprops=dict(color='red', linewidth=2))
                ax.set_title('Diagrama de caja')
                ax.set_xlabel('Edad (años)')
                plt.tight_layout()
                st.pyplot(fig)
                plt.close()
        else:
            st.warning("No hay datos válidos de edad")
    else:
        st.info("No se encontró la variable 'Edad' en el dataset")
    
    st.markdown("---")
    
    # Variables cualitativas relevantes
    st.subheader("📊 Distribución de variables clave")
    keywords = ['frecuencia', 'uso', 'moodle', 'siringuero', 'plataforma', 'herramienta']
    vars_interes = []
    for col in df.columns:
        if any(kw in col.lower() for kw in keywords):
            vars_interes.append(col)
    
    if not vars_interes:
        vars_interes = [col for col in df.columns if clasificar_variable(df, col) == 'Cualitativa'][:3]
    
    if vars_interes:
        cols = st.columns(min(3, len(vars_interes)))
        for i, var in enumerate(vars_interes[:3]):
            with cols[i]:
                st.markdown(f"**{var}**")
                datos = df[var].copy()
                datos = datos[datos != 'No especificado']
                datos = datos.dropna()
                if len(datos) > 0:
                    frec = datos.value_counts()
                    fig, ax = plt.subplots(figsize=(5, 3))
                    colores = plt.cm.Set3(np.linspace(0, 1, len(frec)))
                    ax.bar(range(len(frec)), frec.values, color=colores, edgecolor='black')
                    ax.set_xticks(range(len(frec)))
                    ax.set_xticklabels(frec.index, rotation=45, ha='right', fontsize=7)
                    ax.set_title(f'{var[:20]}...', fontsize=10)
                    ax.set_ylabel('Frecuencia')
                    for bar, val in zip(ax.patches, frec.values):
                        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.2,
                               str(val), ha='center', va='bottom', fontsize=8)
                    plt.tight_layout()
                    st.pyplot(fig)
                    plt.close()
                    
                    with st.expander("Ver tabla de frecuencias"):
                        st.dataframe(pd.DataFrame({
                            'Respuesta': frec.index,
                            'Frecuencia': frec.values,
                            '%': (frec.values / len(df) * 100).round(1)
                        }), use_container_width=True)
                else:
                    st.warning("Sin datos")
    else:
        st.info("No se encontraron variables cualitativas relevantes")
    
    st.markdown("---")
    
    # Matriz de correlación
    numeric_cols = []
    for col in df.columns:
        if clasificar_variable(df, col) == 'Cuantitativa':
            temp = pd.to_numeric(df[col], errors='coerce').dropna()
            if len(temp) > 1:
                numeric_cols.append(col)
    
    if len(numeric_cols) >= 2:
        st.subheader("📈 Correlación entre variables numéricas")
        corr_df = df[numeric_cols].apply(pd.to_numeric, errors='coerce').dropna()
        if len(corr_df) > 1:
            corr_matrix = corr_df.corr()
            fig, ax = plt.subplots(figsize=(8, 6))
            sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt='.2f', 
                        linewidths=0.5, ax=ax, cbar_kws={'shrink': 0.8})
            ax.set_title('Matriz de correlación')
            plt.tight_layout()
            st.pyplot(fig)
            plt.close()
        else:
            st.warning("No hay suficientes datos para calcular correlaciones")
    else:
        st.info("Se necesitan al menos dos variables numéricas para mostrar correlación")

# ============================================
# VARIABLES CUALITATIVAS
# ============================================
elif fase_analisis == "📈 Variables Cualitativas":
    st.header("📈 Análisis de Variables Cualitativas")
    vars_cualitativas = [col for col in df.columns if clasificar_variable(df, col) == 'Cualitativa']
    if vars_cualitativas:
        pregunta = st.selectbox("Selecciona una variable:", vars_cualitativas)
        if pregunta:
            datos = df[pregunta].copy()
            datos = datos[datos != 'No especificado']
            datos = datos.dropna()
            if len(datos) > 0:
                frecuencias = datos.value_counts()
                st.subheader(f"📊 Distribución: {pregunta}")
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("⭐ Moda", frecuencias.index[0] if len(frecuencias) > 0 else "N/A")
                with col2:
                    st.metric("📊 Total respuestas", len(datos))
                with col3:
                    st.metric("📋 Categorías", len(frecuencias))
                
                fig, ax = plt.subplots(figsize=(10, 5))
                colores = plt.cm.Set3(np.linspace(0, 1, len(frecuencias)))
                bars = ax.bar(range(len(frecuencias)), frecuencias.values, color=colores, edgecolor='black')
                ax.set_xticks(range(len(frecuencias)))
                ax.set_xticklabels(frecuencias.index, rotation=45, ha='right')
                ax.set_title(f'Distribución de {pregunta}', fontsize=14)
                ax.set_ylabel('Frecuencia')
                for bar, val in zip(bars, frecuencias.values):
                    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                           str(val), ha='center', va='bottom')
                plt.tight_layout()
                st.pyplot(fig)
                plt.close()
                
                st.subheader("📋 Tabla de Frecuencias")
                frec_df = pd.DataFrame({
                    'Respuesta': frecuencias.index,
                    'Frecuencia': frecuencias.values,
                    'Porcentaje (%)': (frecuencias.values / len(df) * 100).round(2)
                })
                st.dataframe(frec_df, use_container_width=True)
            else:
                st.warning("No hay datos válidos")
    else:
        st.warning("No se detectaron variables cualitativas")

# ============================================
# VARIABLES CUANTITATIVAS
# ============================================
elif fase_analisis == "🔢 Variables Cuantitativas":
    st.header("🔢 Análisis de Variables Cuantitativas")
    vars_cuantitativas = [col for col in df.columns if clasificar_variable(df, col) == 'Cuantitativa']
    if vars_cuantitativas:
        pregunta = st.selectbox("Selecciona una variable:", vars_cuantitativas)
        if pregunta:
            datos = pd.to_numeric(df[pregunta], errors='coerce').dropna()
            datos = datos[datos > 0]
            if len(datos) > 0:
                st.subheader(f"📊 Análisis: {pregunta}")
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("📊 Media", f"{datos.mean():.2f}")
                with col2:
                    st.metric("📈 Mediana", f"{datos.median():.2f}")
                with col3:
                    moda = datos.mode()
                    st.metric("⭐ Moda", f"{moda.iloc[0]:.2f}" if len(moda) > 0 else "N/A")
                with col4:
                    st.metric("📉 Desv. Estándar", f"{datos.std():.2f}")
                
                fig, ax = plt.subplots(figsize=(10, 5))
                n_bins = min(int(np.ceil(1 + 3.322 * np.log10(len(datos)))), 20)
                ax.hist(datos, bins=n_bins, edgecolor='black', color='steelblue', alpha=0.7)
                ax.axvline(datos.mean(), color='red', linestyle='--', label=f'Media: {datos.mean():.2f}')
                ax.axvline(datos.median(), color='green', linestyle='--', label=f'Mediana: {datos.median():.2f}')
                ax.set_title(f'Distribución de {pregunta}', fontsize=14)
                ax.set_xlabel(pregunta)
                ax.set_ylabel('Frecuencia')
                ax.legend()
                plt.tight_layout()
                st.pyplot(fig)
                plt.close()
                
                fig2, ax2 = plt.subplots(figsize=(8, 4))
                ax2.boxplot(datos, vert=False, patch_artist=True,
                           boxprops=dict(facecolor='lightblue'),
                           medianprops=dict(color='red', linewidth=2))
                ax2.set_title(f'Boxplot de {pregunta}', fontsize=14)
                ax2.set_xlabel(pregunta)
                plt.tight_layout()
                st.pyplot(fig2)
                plt.close()
                
                st.subheader("📋 Resumen de Estadísticos")
                stats_df = pd.DataFrame({
                    'Medida': ['Media', 'Mediana', 'Moda', 'Desv. Estándar', 'Mínimo', 'Máximo', 'Rango', 'N° Datos'],
                    'Valor': [
                        f"{datos.mean():.2f}",
                        f"{datos.median():.2f}",
                        f"{datos.mode().iloc[0]:.2f}" if len(datos.mode()) > 0 else "N/A",
                        f"{datos.std():.2f}",
                        f"{datos.min():.2f}",
                        f"{datos.max():.2f}",
                        f"{datos.max() - datos.min():.2f}",
                        len(datos)
                    ]
                })
                st.dataframe(stats_df, use_container_width=True)
            else:
                st.warning("No hay datos válidos para esta variable")
    else:
        st.warning("No se detectaron variables cuantitativas")
        st.info("La variable 'Edad' debería ser detectada como cuantitativa")

# ============================================
# DASHBOARD GENERAL
# ============================================
elif fase_analisis == "📊 Dashboard General":
    st.header("📊 Dashboard General")
    for i, col in enumerate(df.columns):
        with st.container():
            st.markdown(f"### {i+1}. {col}")
            tipo = clasificar_variable(df, col)
            subtipo = obtener_subtipo(df, col, tipo)
            st.caption(f"📌 Tipo: {tipo} - {subtipo}")
            if tipo == 'Cuantitativa':
                datos = pd.to_numeric(df[col], errors='coerce').dropna()
                datos = datos[datos > 0]
                if len(datos) > 0:
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Media", f"{datos.mean():.2f}")
                    with col2:
                        st.metric("Mediana", f"{datos.median():.2f}")
                    with col3:
                        st.metric("Desv. Estándar", f"{datos.std():.2f}")
            else:
                datos = df[col].copy()
                datos = datos[datos != 'No especificado']
                datos = datos.dropna()
                if len(datos) > 0:
                    frecuencias = datos.value_counts()
                    st.metric("⭐ Moda", frecuencias.index[0] if len(frecuencias) > 0 else "N/A")
                    if len(frecuencias) <= 8:
                        fig, ax = plt.subplots(figsize=(8, 4))
                        colors = plt.cm.Set3(np.linspace(0, 1, len(frecuencias)))
                        ax.bar(range(len(frecuencias)), frecuencias.values, color=colors, edgecolor='black')
                        ax.set_xticks(range(len(frecuencias)))
                        ax.set_xticklabels(frecuencias.index, rotation=45, ha='right', fontsize=8)
                        ax.set_title(f'Distribución de {col}', fontsize=12)
                        ax.set_ylabel('Frecuencia')
                        for bar, val in zip(ax.patches, frecuencias.values):
                            ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.2,
                                   str(val), ha='center', va='bottom', fontsize=9)
                        plt.tight_layout()
                        st.pyplot(fig)
                        plt.close()
            st.markdown("---")

# ============================================
# ANÁLISIS DE DISPERSIÓN Y SIMETRÍA
# ============================================
elif fase_analisis == "📐 Análisis de Dispersión y Simetría":
    st.header("📐 Análisis de Dispersión y Simetría")
    col_edad = None
    for col in df.columns:
        if 'edad' in col.lower() or 'Edad' in col:
            col_edad = col
            break
    if col_edad:
        datos = pd.to_numeric(df[col_edad], errors='coerce').dropna()
        datos = datos[datos > 0]
        if len(datos) > 0:
            st.subheader("📊 Análisis de Edad de los Estudiantes")
            st.markdown("### 📊 Medidas de Dispersión")
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("📏 Rango", f"{datos.max() - datos.min():.2f} años")
                st.metric("📐 Varianza", f"{datos.var():.2f}")
            with col2:
                st.metric("📊 Desv. Estándar", f"{datos.std():.2f} años")
                cv = (datos.std() / datos.mean() * 100) if datos.mean() > 0 else 0
                st.metric("🎯 CV", f"{cv:.1f}%")
            with col3:
                q1 = datos.quantile(0.25)
                q3 = datos.quantile(0.75)
                st.metric("📦 IQR", f"{q3 - q1:.2f} años")
                st.metric("📈 Media", f"{datos.mean():.2f} años")
            
            if cv < 15:
                st.success(f"✅ Baja dispersión (CV = {cv:.1f}%)")
            elif cv < 30:
                st.warning(f"⚠️ Dispersión moderada (CV = {cv:.1f}%)")
            else:
                st.error(f"❌ Alta dispersión (CV = {cv:.1f}%)")
            
            st.markdown("### 📐 Medidas de Simetría")
            skew = stats.skew(datos)
            kurt = stats.kurtosis(datos)
            col1, col2 = st.columns(2)
            with col1:
                st.metric("📊 Sesgo (Skewness)", f"{skew:.3f}")
                if skew > 0.5:
                    st.info("Sesgo positivo - Cola a la derecha")
                elif skew < -0.5:
                    st.info("Sesgo negativo - Cola a la izquierda")
                else:
                    st.info("Distribución simétrica")
            with col2:
                st.metric("📈 Curtosis", f"{kurt:.3f}")
                if kurt > 0:
                    st.info("Leptocúrtica - Colas pesadas")
                elif kurt < 0:
                    st.info("Platicúrtica - Colas ligeras")
                else:
                    st.info("Mesocúrtica - Similar a normal")
            
            fig, ax = plt.subplots(figsize=(10, 4))
            ax.boxplot(datos, vert=False, patch_artist=True,
                      boxprops=dict(facecolor='lightblue'),
                      medianprops=dict(color='red', linewidth=2))
            ax.set_title('Distribución de Edades', fontsize=14)
            ax.set_xlabel('Edad (años)')
            plt.tight_layout()
            st.pyplot(fig)
            plt.close()
            
            fig, ax = plt.subplots(figsize=(10, 5))
            n_bins = min(int(np.ceil(1 + 3.322 * np.log10(len(datos)))), 15)
            ax.hist(datos, bins=n_bins, density=True, alpha=0.6, 
                   color='steelblue', edgecolor='black', label='Datos')
            sns.kdeplot(datos, ax=ax, color='red', linewidth=2, label='Densidad')
            ax.axvline(datos.mean(), color='red', linestyle='--', label=f'Media: {datos.mean():.2f}')
            ax.axvline(datos.median(), color='green', linestyle='--', label=f'Mediana: {datos.median():.2f}')
            ax.set_title('Distribución de Edad de Estudiantes', fontsize=14)
            ax.set_xlabel('Edad (años)')
            ax.set_ylabel('Densidad')
            ax.legend()
            plt.tight_layout()
            st.pyplot(fig)
            plt.close()
        else:
            st.warning("No hay datos válidos de edad")
    else:
        st.info("No se encontró la variable 'Edad' en el dataset")

# ============================================
# ANÁLISIS POR PREGUNTA
# ============================================
elif fase_analisis == "📋 Análisis por Pregunta":
    st.header("📋 Análisis por Pregunta")
    
    pregunta = st.selectbox("Selecciona una pregunta:", df.columns)
    
    if pregunta:
        st.markdown(f"## 📊 {pregunta}")
        
        tipo = clasificar_variable(df, pregunta)
        subtipo = obtener_subtipo(df, pregunta, tipo)
        st.caption(f"📌 Tipo: {tipo} - {subtipo}")
        
        if tipo == 'Cuantitativa':
            opciones_grafico = ["📊 Histograma", "📦 Boxplot", "📊 Barras por intervalos", "📋 Solo tabla"]
            tipo_grafico = st.radio(
                "Selecciona el tipo de representación:",
                opciones_grafico,
                index=0,
                horizontal=True
            )
        else:
            opciones_grafico = ["📊 Barras", "🥧 Torta", "📋 Solo tabla"]
            tipo_grafico = st.radio(
                "Selecciona el tipo de representación:",
                opciones_grafico,
                index=0,
                horizontal=True
            )
        
        st.markdown("---")
        
        if tipo == 'Cuantitativa':
            datos = pd.to_numeric(df[pregunta], errors='coerce').dropna()
            datos = datos[datos > 0]
            
            if len(datos) == 0:
                st.warning("No hay datos numéricos válidos para esta pregunta.")
            else:
                moda = datos.mode()
                stats_df = pd.DataFrame({
                    'Medida': ['Media', 'Mediana', 'Moda', 'Desv. Estándar', 'Mínimo', 'Máximo', 'Rango', 'N° Datos'],
                    'Valor': [
                        f"{datos.mean():.2f}",
                        f"{datos.median():.2f}",
                        f"{moda.iloc[0]:.2f}" if len(moda) > 0 else "N/A",
                        f"{datos.std():.2f}",
                        f"{datos.min():.2f}",
                        f"{datos.max():.2f}",
                        f"{datos.max() - datos.min():.2f}",
                        len(datos)
                    ]
                })
                
                st.subheader("📊 Estadísticos descriptivos")
                st.dataframe(stats_df, use_container_width=True)
                
                if tipo_grafico == "📊 Histograma":
                    st.subheader("📊 Histograma de distribución")
                    fig, ax = plt.subplots(figsize=(10, 5))
                    n_bins = min(int(np.ceil(1 + 3.322 * np.log10(len(datos)))), 20)
                    ax.hist(datos, bins=n_bins, edgecolor='black', color='steelblue', alpha=0.7)
                    ax.axvline(datos.mean(), color='red', linestyle='--', label=f'Media: {datos.mean():.2f}')
                    ax.axvline(datos.median(), color='green', linestyle='--', label=f'Mediana: {datos.median():.2f}')
                    ax.set_title(f'Distribución de {pregunta}', fontsize=14)
                    ax.set_xlabel(pregunta)
                    ax.set_ylabel('Frecuencia')
                    ax.legend()
                    plt.tight_layout()
                    st.pyplot(fig)
                    plt.close()
                
                elif tipo_grafico == "📦 Boxplot":
                    st.subheader("📦 Diagrama de caja (Boxplot)")
                    fig, ax = plt.subplots(figsize=(10, 4))
                    ax.boxplot(datos, vert=False, patch_artist=True,
                               boxprops=dict(facecolor='lightblue'),
                               medianprops=dict(color='red', linewidth=2))
                    ax.set_title(f'Boxplot de {pregunta}', fontsize=14)
                    ax.set_xlabel(pregunta)
                    plt.tight_layout()
                    st.pyplot(fig)
                    plt.close()
                
                elif tipo_grafico == "📊 Barras por intervalos":
                    st.subheader("📊 Barras por intervalos")
                    n_bins = min(int(np.ceil(1 + 3.322 * np.log10(len(datos)))), 10)
                    bins = np.histogram_bin_edges(datos, bins=n_bins)
                    etiquetas = [f"{bins[i]:.0f}-{bins[i+1]:.0f}" for i in range(len(bins)-1)]
                    cortes = pd.cut(datos, bins=bins, labels=etiquetas, include_lowest=True)
                    frec_rangos = cortes.value_counts().sort_index()
                    frec_rangos = frec_rangos[frec_rangos > 0]
                    
                    fig, ax = plt.subplots(figsize=(10, 5))
                    colores = plt.cm.Set3(np.linspace(0, 1, len(frec_rangos)))
                    bars = ax.bar(range(len(frec_rangos)), frec_rangos.values, color=colores, edgecolor='black')
                    ax.set_xticks(range(len(frec_rangos)))
                    ax.set_xticklabels(frec_rangos.index, rotation=45, ha='right')
                    ax.set_title(f'Distribución por intervalos de {pregunta}', fontsize=14)
                    ax.set_ylabel('Frecuencia')
                    for bar, val in zip(bars, frec_rangos.values):
                        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.2,
                               str(val), ha='center', va='bottom')
                    plt.tight_layout()
                    st.pyplot(fig)
                    plt.close()
                
                else:
                    st.info("Se ha seleccionado solo la tabla de estadísticos (ya mostrada arriba).")
        
        else:  # Cualitativa
            datos = df[pregunta].copy()
            datos = datos[datos != 'No especificado']
            datos = datos.dropna()
            
            if len(datos) == 0:
                st.warning("No hay datos válidos para esta pregunta.")
            else:
                frecuencias = datos.value_counts()
                moda_valor = frecuencias.index[0] if len(frecuencias) > 0 else "N/A"
                
                frec_df = pd.DataFrame({
                    'Respuesta': frecuencias.index,
                    'Frecuencia': frecuencias.values,
                    'Porcentaje (%)': (frecuencias.values / len(df) * 100).round(2)
                })
                frec_df['Frec. Acumulada'] = frec_df['Frecuencia'].cumsum()
                frec_df['Porc. Acum. (%)'] = (frec_df['Frec. Acumulada'] / len(df) * 100).round(2)
                
                st.subheader("📋 Tabla de frecuencias")
                st.dataframe(frec_df, use_container_width=True)
                
                st.metric("⭐ Moda", f"{moda_valor} ({frecuencias.values[0]} respuestas)")
                
                if tipo_grafico == "📊 Barras":
                    st.subheader("📊 Gráfico de barras")
                    fig, ax = plt.subplots(figsize=(10, 5))
                    colores = plt.cm.Set3(np.linspace(0, 1, len(frecuencias)))
                    bars = ax.bar(range(len(frecuencias)), frecuencias.values, color=colores, edgecolor='black')
                    ax.set_xticks(range(len(frecuencias)))
                    ax.set_xticklabels(frecuencias.index, rotation=45, ha='right')
                    ax.set_title(f'Distribución de {pregunta}', fontsize=14)
                    ax.set_ylabel('Frecuencia')
                    for bar, val in zip(bars, frecuencias.values):
                        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                               str(val), ha='center', va='bottom')
                    plt.tight_layout()
                    st.pyplot(fig)
                    plt.close()
                
                elif tipo_grafico == "🥧 Torta":
                    if len(frecuencias) <= 8:
                        st.subheader("🥧 Gráfico de torta")
                        fig, ax = plt.subplots(figsize=(8, 8))
                        colores = plt.cm.Pastel1(np.linspace(0, 1, len(frecuencias)))
                        explode = [0.02] * len(frecuencias)
                        wedges, texts, autotexts = ax.pie(frecuencias.values, labels=frecuencias.index,
                                                          autopct='%1.1f%%', colors=colores,
                                                          explode=explode, shadow=True, startangle=90)
                        for autotext in autotexts:
                            autotext.set_fontsize(10)
                            autotext.set_fontweight('bold')
                        ax.set_title(f'Distribución de {pregunta}', fontsize=14)
                        plt.tight_layout()
                        st.pyplot(fig)
                        plt.close()
                    else:
                        st.warning("⚠️ Hay demasiadas categorías para un gráfico de torta (máximo 8). Se recomienda usar barras.")
                
                else:
                    st.info("Se ha seleccionado solo la tabla de frecuencias (ya mostrada arriba).")

# ============================================
# EXPORTAR REPORTE (opcional)
# ============================================
st.markdown("---")
st.header("📥 Exportar Resultados")
if st.button("📊 Generar Reporte"):
    resultados = []
    for col in df.columns:
        tipo = clasificar_variable(df, col)
        if tipo == 'Cuantitativa':
            datos = pd.to_numeric(df[col], errors='coerce').dropna()
            datos = datos[datos > 0]
            if len(datos) > 0:
                moda = datos.mode()
                resultados.append({
                    'Variable': col,
                    'Tipo': tipo,
                    'Media': f"{datos.mean():.2f}",
                    'Mediana': f"{datos.median():.2f}",
                    'Moda': f"{moda.iloc[0]:.2f}" if len(moda) > 0 else "N/A",
                    'Desv. Estándar': f"{datos.std():.2f}",
                    'N': len(datos)
                })
        else:
            datos = df[col].copy()
            datos = datos[datos != 'No especificado']
            if len(datos) > 0:
                frecuencias = datos.value_counts()
                resultados.append({
                    'Variable': col,
                    'Tipo': tipo,
                    'Media': 'N/A',
                    'Mediana': 'N/A',
                    'Moda': frecuencias.index[0] if len(frecuencias) > 0 else "N/A",
                    'Desv. Estándar': 'N/A',
                    'N': len(datos)
                })
    if resultados:
        reporte_df = pd.DataFrame(resultados)
        st.dataframe(reporte_df, use_container_width=True)
        csv = reporte_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Descargar reporte (CSV)",
            data=csv,
            file_name="reporte_moodle.csv",
            mime="text/csv"
        )

# ============================================
# PIE DE PÁGINA
# ============================================

st.markdown("---")
st.markdown("### 📚 **Uso de Moodle y Siringuero Net en el aprendizaje de estudiantes de Ingeniería de Sistemas**")
st.markdown("### 📌 **Docente: Lic. Eduardo Zubieta | UAP**")