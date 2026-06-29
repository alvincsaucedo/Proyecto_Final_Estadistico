# ============================================
# MEDIDAS DE TENDENCIA CENTRAL
# ENCUESTA - MOODLE Y SIRINGUERO NET
# ============================================

print("=" * 70)
print("LABORATORIO DE ESTADÍSTICA DESCRIPTIVA")
print("MEDIDAS DE TENDENCIA CENTRAL - MOODLE Y SIRINGUERO NET")
print("ANÁLISIS COMPLETO DE LA ENCUESTA")
print("=" * 70)

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
import glob
import re  

# Configurar estilo
plt.style.use('ggplot')
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 10

print("\n✅ Librerías importadas correctamente")

# ============================================
# 1. CARGAR DATOS (detección automática)
# ============================================

archivos = glob.glob("*.csv") + glob.glob("*.CSV")
if not archivos:
    print("❌ No se encontraron archivos .csv en la carpeta actual.")
    print("   Coloca el archivo CSV en esta carpeta y vuelve a ejecutar.")
    exit()

# Buscar archivo que contenga "Siringuero" o "Moodle"
candidatos = [f for f in archivos if 'siringuero' in f.lower() or 'moodle' in f.lower()]
nombre_archivo = candidatos[0] if candidatos else archivos[0]
print(f"\n📂 Archivo encontrado: {nombre_archivo}")

# Leer con diferentes codificaciones
try:
    df = pd.read_csv(nombre_archivo, encoding='utf-8-sig')
except UnicodeDecodeError:
    try:
        df = pd.read_csv(nombre_archivo, encoding='latin-1')
    except Exception as e:
        print(f"❌ Error al leer el archivo: {e}")
        exit()

# Limpiar nombres de columnas (eliminar caracteres especiales y espacios)
df.columns = [col.strip().replace('"', '').replace('?', '').replace('¿', '').replace('¡', '') for col in df.columns]

print(f"\n📊 Total de encuestados: {len(df)}")
print(f"📊 Columnas disponibles: {len(df.columns)}")

print("\n=== COLUMNAS ENCONTRADAS ===")
for i, col in enumerate(df.columns):
    print(f"   {i+1}. {col}")

print("\n=== PRIMEROS 3 REGISTROS ===")
print(df.head(3))

# ============================================
# FUNCIONES AUXILIARES PARA GRÁFICOS
# ============================================

def crear_grafico_barras(datos, titulo, nombre_archivo, xlabel):
    try:
        if len(datos) == 0:
            print(f"      ⚠️ No hay datos para generar barras: {nombre_archivo}")
            return False
        fig, ax = plt.subplots(figsize=(12, 6))
        colores = plt.cm.Set3(np.linspace(0, 1, len(datos)))
        barras = ax.bar(range(len(datos)), datos.values, color=colores, edgecolor='black', alpha=0.8)
        ax.set_xticks(range(len(datos)))
        ax.set_xticklabels(datos.index, rotation=45, ha='right', fontsize=10)
        ax.set_title(titulo, fontsize=14, fontweight='bold')
        ax.set_xlabel(xlabel, fontsize=12)
        ax.set_ylabel('Frecuencia', fontsize=12)
        for barra, valor in zip(barras, datos.values):
            ax.text(barra.get_x() + barra.get_width()/2, barra.get_height() + 0.2,
                    str(valor), ha='center', va='bottom', fontweight='bold')
        plt.tight_layout()
        plt.savefig(f'graficos_moodle/{nombre_archivo}', dpi=300, bbox_inches='tight')
        plt.close()
        print(f"      ✅ Guardado: {nombre_archivo}")
        return True
    except Exception as e:
        print(f"      ❌ Error al guardar {nombre_archivo}: {e}")
        return False

def crear_grafico_torta(datos, titulo, nombre_archivo):
    try:
        if len(datos) == 0:
            print(f"      ⚠️ No hay datos para generar torta: {nombre_archivo}")
            return False
        fig, ax = plt.subplots(figsize=(10, 8))
        colores = plt.cm.Pastel1(np.linspace(0, 1, len(datos)))
        explode = [0.02] * len(datos)
        wedges, texts, autotexts = ax.pie(datos.values, labels=datos.index, autopct='%1.1f%%',
                                            colors=colores, explode=explode, shadow=True, startangle=90)
        for autotext in autotexts:
            autotext.set_fontsize(10)
            autotext.set_fontweight('bold')
        ax.set_title(titulo, fontsize=14, fontweight='bold')
        plt.tight_layout()
        plt.savefig(f'graficos_moodle/{nombre_archivo}', dpi=300, bbox_inches='tight')
        plt.close()
        print(f"      ✅ Guardado: {nombre_archivo}")
        return True
    except Exception as e:
        print(f"      ❌ Error al guardar {nombre_archivo}: {e}")
        return False

def crear_histograma(datos, titulo, nombre_archivo):
    try:
        fig, ax = plt.subplots(figsize=(12, 6))
        n_bins = int(np.ceil(1 + 3.322 * np.log10(len(datos))))
        ax.hist(datos, bins=n_bins, edgecolor='black', color='steelblue', alpha=0.7)
        ax.axvline(datos.mean(), color='red', linestyle='--', linewidth=2, label=f'Media: {datos.mean():.2f}')
        ax.axvline(datos.median(), color='green', linestyle='--', linewidth=2, label=f'Mediana: {datos.median():.2f}')
        ax.set_title(titulo, fontsize=14, fontweight='bold')
        ax.set_xlabel('Edad (años)', fontsize=12)
        ax.set_ylabel('Frecuencia', fontsize=12)
        ax.legend()
        ax.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(f'graficos_moodle/{nombre_archivo}', dpi=300, bbox_inches='tight')
        plt.close()
        print(f"      ✅ Guardado: {nombre_archivo}")
        return True
    except Exception as e:
        print(f"      ❌ Error al guardar {nombre_archivo}: {e}")
        return False

# Crear carpeta para gráficos
if not os.path.exists("graficos_moodle"):
    os.makedirs("graficos_moodle")
    print("\n📁 Carpeta 'graficos_moodle' creada")

# ============================================
# FUNCIÓN PARA LIMPIAR TEXTO
# ============================================

def limpiar_texto(valor):
    if pd.isna(valor) or str(valor).strip() == "":
        return "No especificado"
    return str(valor).strip()

# ============================================
# SELECCIÓN DE COLUMNAS (excluir "Marca temporal")
# ============================================

columnas = [col for col in df.columns if 'Marca temporal' not in col and 'marca' not in col.lower()]
print(f"\n📋 Total de columnas a analizar: {len(columnas)}")
for i, col in enumerate(columnas, 1):
    print(f"   {i}. {col}")

# ============================================
# PROCESAR CADA COLUMNA
# ============================================

print("\n" + "=" * 70)
print("ANÁLISIS DE TODAS LAS PREGUNTAS")
print("=" * 70)

resultados = {}
graficos_generados = {'barras': 0, 'torta': 0, 'histograma': 0}

# Variable para saber si la columna de sexo ya fue procesada (por si hay más de una)
sexo_procesado = False

for i, col in enumerate(columnas, 1):
    print(f"\n{'='*70}")
    print(f"PREGUNTA {i}: {col}")
    print(f"{'='*70}")
    
    # Depuración: mostrar si la columna contiene "sexo"
    es_sexo = 'sexo' in col.lower()
    print(f"   🔍 ¿Contiene 'sexo'? {es_sexo}")
    
    datos_raw = df[col]
    datos = datos_raw.apply(limpiar_texto)
    datos_filtrados = datos[datos != "No especificado"]
    
    # ====== TRATAMIENTO ESPECIAL PARA SEXO ======
    if es_sexo:
        def estandarizar_sexo(val):
            v = str(val).strip().upper()
            if v in ['MASCULINO', 'M', 'HOMBRE', 'VARON']:
                return 'Masculino'
            elif v in ['FEMENINO', 'F', 'MUJER', 'DAMA']:
                return 'Femenino'
            else:
                return val  # mantiene "Prefiero no decirlo" u otros
        datos_filtrados = datos_filtrados.apply(estandarizar_sexo)
        # Volver a filtrar valores no deseados
        datos_filtrados = datos_filtrados[datos_filtrados != "No especificado"]
        datos_filtrados = datos_filtrados[datos_filtrados != ""]
        print(f"   🧬 Datos de sexo después de estandarizar: {len(datos_filtrados)} registros")
        # Mostrar algunas frecuencias para depuración
        if len(datos_filtrados) > 0:
            print(f"   🧬 Primeras frecuencias:")
            print(datos_filtrados.value_counts().head(5))
        sexo_procesado = True
    
    if len(datos_filtrados) == 0:
        print(f"\n⚠️ No hay datos válidos para esta pregunta. Se usarán todos los datos (incluyendo 'No especificado').")
        datos_filtrados = datos
        if len(datos_filtrados) == 0:
            continue
    
    # ====== DETECTAR SI ES EDAD ======
    if 'Edad' in col or 'edad' in col.lower():
        try:
            datos_num = pd.to_numeric(datos_filtrados, errors='coerce')
            datos_num = datos_num.dropna()
            datos_num = datos_num[(datos_num >= 15) & (datos_num <= 80)]
            
            if len(datos_num) > 0:
                media = datos_num.mean()
                mediana = datos_num.median()
                moda = datos_num.mode().iloc[0] if len(datos_num.mode()) > 0 else "N/A"
                desv = datos_num.std()
                
                print(f"\n📊 ESTADÍSTICAS DE EDAD")
                print("-" * 70)
                print(f"   📊 Media: {media:.2f} años")
                print(f"   📈 Mediana: {mediana:.2f} años")
                print(f"   ⭐ Moda: {moda:.0f} años" if moda != "N/A" else "   ⭐ Moda: N/A")
                print(f"   📉 Desviación Estándar: {desv:.2f} años")
                print(f"   📏 Mínimo: {datos_num.min():.0f} años")
                print(f"   📏 Máximo: {datos_num.max():.0f} años")
                print(f"   📊 Total de datos: {len(datos_num)} estudiantes")
                
                resultados[f"{i}. {col}"] = {
                    'media': media,
                    'mediana': mediana,
                    'moda': moda,
                    'desviacion': desv,
                    'minimo': datos_num.min(),
                    'maximo': datos_num.max(),
                    'n': len(datos_num)
                }
                
                nombre_base = f"{i:02d}_Edad"
                
                # Histograma
                print(f"\n   📊 Generando histograma de edades...")
                if crear_histograma(datos_num, f"Distribución de Edad", f"{nombre_base}_histograma.png"):
                    graficos_generados['histograma'] += 1
                
                # Barras por rangos
                bins = list(range(15, 81, 5))
                etiquetas = [f"{b}-{b+4}" for b in bins[:-1]]
                cortes = pd.cut(datos_num, bins=bins, labels=etiquetas, right=False)
                frec_rangos = cortes.value_counts().sort_index()
                frec_rangos = frec_rangos[frec_rangos > 0]
                
                if len(frec_rangos) > 0:
                    print(f"   📊 Generando gráfico de barras por rangos de edad...")
                    if crear_grafico_barras(frec_rangos, 
                                            f"Distribución de Edad por Rangos",
                                            f"{nombre_base}_barras_rangos.png",
                                            'Rango de edad'):
                        graficos_generados['barras'] += 1
                    
                    if len(frec_rangos) <= 8:
                        if crear_grafico_torta(frec_rangos,
                                               f"Distribución de Edad por Rangos",
                                               f"{nombre_base}_torta_rangos.png"):
                            graficos_generados['torta'] += 1
                else:
                    print(f"   ⚠️ No se pudo generar barras de rangos (sin datos).")
                
                continue
        except Exception as e:
            print(f"   Error al procesar edad: {e}")
    
    # ====== VARIABLES CUALITATIVAS (incluye Sexo) ======
    frecuencias = datos_filtrados.value_counts()
    if len(frecuencias) == 0:
        frecuencias = datos.value_counts()
        frecuencias = frecuencias[frecuencias.index != "No especificado"]
    
    if len(frecuencias) == 0:
        print(f"\n⚠️ No se pudo obtener frecuencias para esta pregunta")
        continue
    
    # Si es sexo, mostrar las frecuencias para confirmar
    if es_sexo:
        print(f"\n   🧬 Frecuencias de Sexo encontradas:")
        print(frecuencias)
        print(f"   🧬 Total de categorías: {len(frecuencias)}")
    
    # Crear tabla de frecuencias
    frec_df = pd.DataFrame({
        'Respuesta': frecuencias.index,
        'Frecuencia (fi)': frecuencias.values,
        'Porcentaje (%)': (frecuencias.values / len(df) * 100).round(2)
    })
    frec_df['Frec. Acumulada (Fi)'] = frec_df['Frecuencia (fi)'].cumsum()
    frec_df['Porc. Acum. (%)'] = (frec_df['Frec. Acumulada (Fi)'] / len(df) * 100).round(2)
    
    print(f"\n📊 TABLA DE FRECUENCIAS")
    print("-" * 70)
    print(frec_df.to_string(index=False))
    print("-" * 70)
    
    moda_valor = frecuencias.index[0] if len(frecuencias) > 0 else "N/A"
    moda_frecuencia = frecuencias.values[0] if len(frecuencias) > 0 else 0
    moda_porcentaje = (moda_frecuencia / len(df)) * 100 if len(frecuencias) > 0 else 0
    
    print(f"\n⭐ MODA: {moda_valor}")
    print(f"   • Frecuencia: {moda_frecuencia} respuestas")
    print(f"   • Porcentaje: {moda_porcentaje:.1f}%")
    
    resultados[f"{i}. {col}"] = {
        'moda': moda_valor,
        'frecuencia': moda_frecuencia,
        'porcentaje': moda_porcentaje,
        'n': len(datos_filtrados)
    }
    
    # Limpiar nombre para archivo
    nombre_limpio = col[:30].replace('?', '').replace('.', '').replace('¿', '').replace('¡', '').replace(' ', '_')
    nombre_limpio = nombre_limpio.replace('á', 'a').replace('é', 'e').replace('í', 'i').replace('ó', 'o').replace('ú', 'u')
    nombre_limpio = nombre_limpio.replace('Ñ', 'N').replace('ñ', 'n')
    # Eliminar caracteres como ":" y "-" que puedan interferir
    nombre_limpio = re.sub(r'[^a-zA-Z0-9_]', '', nombre_limpio)
    nombre_limpio = f"{i:02d}_{nombre_limpio}"
    
    print(f"\n   📊 Generando gráficos para: {col[:30]}...")
    print(f"      Nombre base: {nombre_limpio}")
    
    # Generar barras
    if crear_grafico_barras(frecuencias, f"{i}. {col[:40]}", f'{nombre_limpio}_barras.png', 'Respuesta'):
        graficos_generados['barras'] += 1
    
    # Generar torta solo si hay pocas categorías
    if len(frecuencias) <= 8:
        if crear_grafico_torta(frecuencias, f"{i}. {col[:40]}", f'{nombre_limpio}_torta.png'):
            graficos_generados['torta'] += 1
    else:
        print(f"      ℹ️ No se genera torta (demasiadas categorías: {len(frecuencias)})")

# ============================================
# DASHBOARD COMPLETO
# ============================================

print("\n" + "=" * 70)
print("GENERANDO DASHBOARD COMPLETO")
print("=" * 70)

n_preguntas = len(columnas)
n_filas = (n_preguntas + 3) // 4
fig, axes = plt.subplots(n_filas, 4, figsize=(24, 6 * n_filas))
axes = axes.flatten() if n_filas > 1 else [axes]

for idx, col in enumerate(columnas):
    if idx >= len(axes):
        break
    datos = df[col].apply(limpiar_texto)
    datos = datos[datos != "No especificado"]
    datos = datos[datos != ""]
    if len(datos) > 0:
        if 'Edad' in col or 'edad' in col.lower():
            try:
                datos_num = pd.to_numeric(datos, errors='coerce').dropna()
                datos_num = datos_num[(datos_num > 0) & (datos_num < 80)]
                if len(datos_num) > 0:
                    axes[idx].hist(datos_num, bins=8, edgecolor='black', color='steelblue', alpha=0.7)
                    axes[idx].axvline(datos_num.mean(), color='red', linestyle='--', label=f'Media: {datos_num.mean():.1f}')
                    axes[idx].axvline(datos_num.median(), color='green', linestyle='--', label=f'Mediana: {datos_num.median():.1f}')
                    axes[idx].set_title(f'{col[:25]}', fontsize=9, fontweight='bold')
                    axes[idx].set_xlabel('Edad', fontsize=7)
                    axes[idx].set_ylabel('Frecuencia', fontsize=7)
                    axes[idx].legend(fontsize=6)
                    continue
            except:
                pass
        frecuencias = datos.value_counts()
        if len(frecuencias) <= 10:
            colores = plt.cm.Set3(np.linspace(0, 1, len(frecuencias)))
            barras = axes[idx].bar(range(len(frecuencias)), frecuencias.values, 
                                  color=colores, edgecolor='black', alpha=0.8)
            axes[idx].set_xticks(range(len(frecuencias)))
            axes[idx].set_xticklabels(frecuencias.index, rotation=45, ha='right', fontsize=6)
            axes[idx].set_title(f'{col[:30]}', fontsize=9, fontweight='bold')
            axes[idx].set_ylabel('Frecuencia', fontsize=7)
            for barra, valor in zip(barras, frecuencias.values):
                axes[idx].text(barra.get_x() + barra.get_width()/2, barra.get_height() + 0.2,
                            str(valor), ha='center', va='bottom', fontsize=6)
        else:
            top = frecuencias.head(5)
            colores = plt.cm.Set3(np.linspace(0, 1, len(top)))
            barras = axes[idx].bar(range(len(top)), top.values, color=colores, edgecolor='black', alpha=0.8)
            axes[idx].set_xticks(range(len(top)))
            axes[idx].set_xticklabels(top.index, rotation=45, ha='right', fontsize=6)
            axes[idx].set_title(f'{col[:25]} (Top 5)', fontsize=9, fontweight='bold')
            axes[idx].set_ylabel('Frecuencia', fontsize=7)
            for barra, valor in zip(barras, top.values):
                axes[idx].text(barra.get_x() + barra.get_width()/2, barra.get_height() + 0.2,
                            str(valor), ha='center', va='bottom', fontsize=6)

for idx in range(len(columnas), len(axes)):
    axes[idx].axis('off')

fig.suptitle('DASHBOARD COMPLETO - ENCUESTA MOODLE Y SIRINGUERO NET\nAnálisis de uso de plataformas educativas en Ingeniería de Sistemas - UAP', 
             fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('graficos_moodle/00_dashboard_completo.png', dpi=300, bbox_inches='tight')
plt.close()
print("   ✅ Guardado: graficos_moodle/00_dashboard_completo.png")

# ============================================
# RESUMEN DE MODAS (CORREGIDO)
# ============================================

print("\n" + "=" * 70)
print("RESUMEN DE MODAS (TENDENCIA CENTRAL)")
print("=" * 70)
print("\n📊 MODA DE CADA PREGUNTA:")
print("-" * 80)

for titulo, info in resultados.items():
    if 'frecuencia' in info:
        print(f"   {titulo[:50]:<50} → {info['moda']:<20} ({info['frecuencia']} respuestas - {info['porcentaje']:.1f}%)")
    elif 'media' in info:
        print(f"   {titulo[:50]:<50} → Media: {info['media']:.1f} años, Mediana: {info['mediana']:.1f} años")
    else:
        print(f"   {titulo[:50]:<50} → Moda: {info.get('moda', 'N/A')}")

# ============================================
# RESUMEN FINAL
# ============================================

print("\n" + "=" * 70)
print("RESUMEN FINAL")
print("=" * 70)
print(f"\n📊 TOTAL DE GRÁFICOS GENERADOS:")
print(f"   • {graficos_generados['barras']} gráficos de barras")
print(f"   • {graficos_generados['torta']} gráficos de torta")
print(f"   • {graficos_generados['histograma']} histograma de edades")
print(f"   • 1 Dashboard completo")
print(f"   • TOTAL: {graficos_generados['barras'] + graficos_generados['torta'] + graficos_generados['histograma'] + 1} gráficos")
print(f"\n📁 Todos los gráficos guardados en: graficos_moodle/")
print(f"\n📋 Total de preguntas analizadas: {len(columnas)}")
print("\n📋 GRÁFICOS GENERADOS:")
archivos = sorted(os.listdir('graficos_moodle'))
for archivo in archivos:
    print(f"   • {archivo}")
print("\n" + "=" * 70)
print("✅ LABORATORIO COMPLETADO EXITOSAMENTE")
print("✅ Análisis completo de la encuesta sobre Moodle y Siringuero Net")
print("=" * 70)