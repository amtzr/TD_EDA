import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Configurar estilo de gráficos en blanco y negro
plt.style.use('default')
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 10
plt.rcParams['axes.prop_cycle'] = plt.cycler('color', ['black', 'gray', 'dimgray', 'darkgray'])
plt.rcParams['axes.edgecolor'] = 'black'
plt.rcParams['axes.labelcolor'] = 'black'
plt.rcParams['xtick.color'] = 'black'
plt.rcParams['ytick.color'] = 'black'
plt.rcParams['text.color'] = 'black'

def crear_directorio_resultados():
    """Crear directorio de resultados si no existe."""
    ruta_base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ruta_resultados = os.path.join(ruta_base, 'results')
    if not os.path.exists(ruta_resultados):
        os.makedirs(ruta_resultados)
        print(f"Creado directorio: {ruta_resultados}")
    return ruta_resultados

def graficar_comparacion_variables(df_original, df_limpiado, ruta_resultados):
    """
    Crear gráficas comparativas en formato SVG para cada variable.
    Original y limpiado en un solo plano.
    """
    print("\nGenerando gráficas comparativas en formato SVG...")
    
    # Identificar columnas numéricas y sus unidades
    columnas_info = {
        'carbon_monoxide_Data': {'nombre': 'Monóxido de Carbono', 'unidad': 'mg/m³'},
        'ozone_Data': {'nombre': 'Ozono', 'unidad': 'ppbv'},
        'pm10_Data': {'nombre': 'PM10', 'unidad': 'μg/m³'},
        'pm25_Data': {'nombre': 'PM2.5', 'unidad': 'μg/m³'},
        'relative_humidity_Data': {'nombre': 'Humedad Relativa', 'unidad': '%'},
        'temperature_Data': {'nombre': 'Temperatura', 'unidad': '°C'}
    }
    
    columnas_numericas = df_original.select_dtypes(include=[np.number]).columns.tolist()
    
    for columna in columnas_numericas:
        if columna not in columnas_info:
            continue
            
        info = columnas_info[columna]
        nombre_completo = f"{info['nombre']} ({info['unidad']})"
        
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        # Eliminar el título principal
        # fig.suptitle(f'Análisis Comparativo: {columna}', fontsize=16, fontweight='bold', color='black')
        
        # Datos originales y limpiados
        datos_orig = df_original[columna].dropna()
        datos_limpios = df_limpiado[columna].dropna()
        
        # 1. Histogramas superpuestos
        axes[0, 0].hist(datos_orig, bins=50, alpha=0.5, label='Original', color='black', 
                       edgecolor='black', density=True)
        axes[0, 0].hist(datos_limpios, bins=50, alpha=0.3, label='Limpiado', color='gray', 
                       edgecolor='black', density=True)
        axes[0, 0].set_title('Distribución de Frecuencias', fontsize=12, fontweight='bold')
        axes[0, 0].set_xlabel(nombre_completo)
        axes[0, 0].set_ylabel('Densidad')
        axes[0, 0].legend()
        axes[0, 0].grid(True, alpha=0.3, color='gray')
        
        # 2. Boxplots comparativos
        box_data = [datos_orig, datos_limpios]
        bp = axes[0, 1].boxplot(box_data, labels=['Original', 'Limpiado'], 
                                patch_artist=True, boxprops=dict(facecolor='white', edgecolor='black'),
                                medianprops=dict(color='black'), whiskerprops=dict(color='black'),
                                capprops=dict(color='black'), flierprops=dict(marker='o', markerfacecolor='black'))
        axes[0, 1].set_title('Diagrama de Caja Comparativo', fontsize=12, fontweight='bold')
        axes[0, 1].set_ylabel(nombre_completo)
        axes[0, 1].grid(True, alpha=0.3, color='gray')
        
        # 3. Series temporales superpuestas
        if 'TimeStamp' in df_original.columns:
            df_original['TimeStamp'] = pd.to_datetime(df_original['TimeStamp'])
            df_limpiado['TimeStamp'] = pd.to_datetime(df_limpiado['TimeStamp'])
            
            axes[1, 0].plot(df_original['TimeStamp'], df_original[columna], 
                           alpha=0.7, label='Original', color='black', linewidth=0.8)
            axes[1, 0].plot(df_limpiado['TimeStamp'], df_limpiado[columna], 
                           alpha=0.5, label='Limpiado', color='gray', linewidth=0.8)
            axes[1, 0].set_title('Series Temporales', fontsize=12, fontweight='bold')
            axes[1, 0].set_xlabel('Fecha y Hora')
            axes[1, 0].set_ylabel(nombre_completo)
            axes[1, 0].legend()
            axes[1, 0].grid(True, alpha=0.3, color='gray')
            axes[1, 0].tick_params(axis='x', rotation=45)
        else:
            axes[1, 0].text(0.5, 0.5, 'No hay datos temporales', 
                           ha='center', va='center', transform=axes[1, 0].transAxes)
            axes[1, 0].set_title('Series Temporales', fontsize=12, fontweight='bold')
        
        # 4. Estadísticas comparativas
        stats_text = f"""Estadísticas Comparativas:
        
ORIGINAL:
  Media: {datos_orig.mean():.4f} {info['unidad']}
  Mediana: {datos_orig.median():.4f} {info['unidad']}
  Desv. Std: {datos_orig.std():.4f} {info['unidad']}
  Mínimo: {datos_orig.min():.4f} {info['unidad']}
  Máximo: {datos_orig.max():.4f} {info['unidad']}
  Faltantes: {df_original[columna].isna().sum()}
  Outliers (IQR): {len(datos_orig[(datos_orig < (datos_orig.quantile(0.25) - 1.5 * (datos_orig.quantile(0.75) - datos_orig.quantile(0.25)))) | (datos_orig > (datos_orig.quantile(0.75) + 1.5 * (datos_orig.quantile(0.75) - datos_orig.quantile(0.25))))])}

LIMPIADO:
  Media: {datos_limpios.mean():.4f} {info['unidad']}
  Mediana: {datos_limpios.median():.4f} {info['unidad']}
  Desv. Std: {datos_limpios.std():.4f} {info['unidad']}
  Mínimo: {datos_limpios.min():.4f} {info['unidad']}
  Máximo: {datos_limpios.max():.4f} {info['unidad']}
  Faltantes: {df_limpiado[columna].isna().sum()}
  Outliers (IQR): {len(datos_limpios[(datos_limpios < (datos_limpios.quantile(0.25) - 1.5 * (datos_limpios.quantile(0.75) - datos_limpios.quantile(0.25)))) | (datos_limpios > (datos_limpios.quantile(0.75) + 1.5 * (datos_limpios.quantile(0.75) - datos_limpios.quantile(0.25))))])}

MEJORA:
  Reducción faltantes: {df_original[columna].isna().sum() - df_limpiado[columna].isna().sum()}
  Cambio media: {((datos_limpios.mean() - datos_orig.mean()) / datos_orig.mean() * 100):.2f}%
  Cambio desv. std: {((datos_limpios.std() - datos_orig.std()) / datos_orig.std() * 100):.2f}%"""
        
        axes[1, 1].text(0.05, 0.95, stats_text, transform=axes[1, 1].transAxes,
                       verticalalignment='top', fontfamily='monospace', fontsize=8,
                       bbox=dict(boxstyle='round', facecolor='white', edgecolor='black', alpha=0.8))
        axes[1, 1].set_title('Resumen Estadístico', fontsize=12, fontweight='bold')
        axes[1, 1].axis('off')
        
        plt.tight_layout()
        
        # Guardar en formato SVG con alta calidad
        nombre_archivo = f'comparacion_{columna.lower()}.svg'
        ruta_guardado = os.path.join(ruta_resultados, nombre_archivo)
        plt.savefig(ruta_guardado, format='svg', dpi=300, bbox_inches='tight', 
                   facecolor='white', edgecolor='black')
        plt.close()
        
        print(f"  ✓ Guardada: {nombre_archivo}")

def graficar_matriz_correlacion_comparativa(df_original, df_limpiado, ruta_resultados):
    """
    Crear matriz de correlación comparativa en formato SVG.
    """
    print("\nGenerando matriz de correlación comparativa...")
    
    # Mapeo de columnas a nombres con unidades
    columnas_info = {
        'carbon_monoxide_Data': 'Monóxido de Carbono (mg/m³)',
        'ozone_Data': 'Ozono (ppbv)',
        'pm10_Data': 'PM10 (μg/m³)',
        'pm25_Data': 'PM2.5 (μg/m³)',
        'relative_humidity_Data': 'Humedad Relativa (%)',
        'temperature_Data': 'Temperatura (°C)'
    }
    
    # Seleccionar columnas numéricas
    df_orig_numeric = df_original.select_dtypes(include=[np.number])
    df_limpias_numeric = df_limpiado.select_dtypes(include=[np.number])
    
    if df_orig_numeric.shape[1] > 1:
        # Renombrar columnas con unidades
        df_orig_renamed = df_orig_numeric.rename(columns=columnas_info)
        df_limpias_renamed = df_limpias_numeric.rename(columns=columnas_info)
        
        # Calcular correlaciones
        corr_orig = df_orig_renamed.corr()
        corr_limpias = df_limpias_renamed.corr()
        
        # Crear figura con dos subplots
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(24, 10))
        # Eliminar el título principal
        # fig.suptitle('Matrices de Correlación Comparativas', fontsize=16, fontweight='bold')
        
        # Matriz original
        mask1 = np.triu(np.ones_like(corr_orig, dtype=bool))
        sns.heatmap(corr_orig, mask=mask1, annot=True, cmap='gray', center=0,
                   square=True, fmt='.2f', cbar_kws={"shrink": .8}, ax=ax1,
                   linewidths=1, linecolor='black')
        ax1.set_title('Dataset Original', fontsize=14, fontweight='bold')
        ax1.tick_params(axis='x', rotation=45)
        ax1.tick_params(axis='y', rotation=0)
        
        # Matriz limpiada
        mask2 = np.triu(np.ones_like(corr_limpias, dtype=bool))
        sns.heatmap(corr_limpias, mask=mask2, annot=True, cmap='gray', center=0,
                   square=True, fmt='.2f', cbar_kws={"shrink": .8}, ax=ax2,
                   linewidths=1, linecolor='black')
        ax2.set_title('Dataset Limpiado', fontsize=14, fontweight='bold')
        ax2.tick_params(axis='x', rotation=45)
        ax2.tick_params(axis='y', rotation=0)
        
        plt.tight_layout()
        
        # Guardar en formato SVG
        nombre_archivo = 'matriz_correlacion_comparativa.svg'
        ruta_guardado = os.path.join(ruta_resultados, nombre_archivo)
        plt.savefig(ruta_guardado, format='svg', dpi=300, bbox_inches='tight',
                   facecolor='white', edgecolor='black')
        plt.close()
        
        print(f"  ✓ Guardada: {nombre_archivo}")

def generar_resumen_svg(ruta_resultados):
    """
    Generar un resumen de las gráficas SVG creadas.
    """
    print(f"\n{'='*60}")
    print("RESUMEN DE VISUALIZACIONES SVG GENERADAS")
    print(f"{'='*60}")
    
    archivos = os.listdir(ruta_resultados)
    archivos_svg = [f for f in archivos if f.endswith('.svg')]
    
    if archivos_svg:
        print(f"\nTotal de gráficas SVG generadas: {len(archivos_svg)}")
        print(f"Ubicación: {ruta_resultados}")
        print(f"Formato: SVG vectorial con 300 DPI")
        print(f"Estilo: Blanco y negro")
        
        print("\nLista de gráficas:")
        for i, archivo in enumerate(sorted(archivos_svg), 1):
            print(f"  {i:2d}. {archivo}")
    else:
        print("No se generaron gráficas SVG.")

def main():
    print("INICIO DEL PROCESO DE VISUALIZACIÓN SVG")
    print(f"Fecha y hora: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("Características: SVG vectorial, 300 DPI, blanco y negro")
    
    # Crear directorio de resultados
    ruta_resultados = crear_directorio_resultados()
    
    # Definir rutas absolutas
    ruta_base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ruta_original = os.path.join(ruta_base, 'DATA', 'DATA_COMBINED.csv')
    ruta_limpiado = os.path.join(ruta_base, 'DATA', 'DATA_LIMPIA.csv')
    
    print(f"Ruta base: {ruta_base}")
    print(f"Ruta original: {ruta_original}")
    print(f"Ruta limpiado: {ruta_limpiado}")
    
    # Verificar archivos
    if not os.path.exists(ruta_original):
        print(f"Error: No se encuentra el archivo {ruta_original}")
        return
    
    # Cargar datos
    print(f"\nCargando datos...")
    df_original = pd.read_csv(ruta_original)
    print(f"Dataset original cargado: {df_original.shape}")
    
    if not os.path.exists(ruta_limpiado):
        print(f"Error: No se encuentra el archivo {ruta_limpiado}")
        return
        
    df_limpiado = pd.read_csv(ruta_limpiado)
    print(f"Dataset limpiado cargado: {df_limpiado.shape}")
    
    # Generar gráficas comparativas
    graficar_comparacion_variables(df_original, df_limpiado, ruta_resultados)
    
    # Generar matriz de correlación comparativa
    graficar_matriz_correlacion_comparativa(df_original, df_limpiado, ruta_resultados)
    
    # Generar resumen
    generar_resumen_svg(ruta_resultados)
    
    print(f"\n{'='*60}")
    print("PROCESO DE VISUALIZACIÓN SVG COMPLETADO")
    print(f"Fecha y hora: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}")

if __name__ == "__main__":
    main()
