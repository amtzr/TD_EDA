import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Configurar estilo de gráficos
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 10

def crear_directorio_resultados():
    """Crear directorio de resultados si no existe."""
    ruta_base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ruta_resultados = os.path.join(ruta_base, 'results')
    if not os.path.exists(ruta_resultados):
        os.makedirs(ruta_resultados)
        print(f"Creado directorio: {ruta_resultados}")
    return ruta_resultados

def graficar_series_temporales(df, ruta_resultados):
    """
    Crear gráficas de series temporales para cada variable.
    """
    print("\nGenerando gráficas de series temporales...")
    
    # Convertir TimeStamp a datetime
    df['TimeStamp'] = pd.to_datetime(df['TimeStamp'])
    
    # Identificar columnas numéricas (excluyendo TimeStamp)
    columnas_numericas = df.select_dtypes(include=[np.number]).columns.tolist()
    
    for columna in columnas_numericas:
        plt.figure(figsize=(15, 6))
        
        # Graficar serie temporal
        plt.plot(df['TimeStamp'], df[columna], linewidth=0.5, alpha=0.7)
        plt.title(f'Serie Temporal: {columna}', fontsize=14, fontweight='bold')
        plt.xlabel('Fecha y Hora')
        plt.ylabel(columna)
        plt.grid(True, alpha=0.3)
        plt.xticks(rotation=45)
        
        # Ajustar layout
        plt.tight_layout()
        
        # Guardar gráfica
        nombre_archivo = f'serie_temporal_{columna.lower()}.png'
        ruta_guardado = os.path.join(ruta_resultados, nombre_archivo)
        plt.savefig(ruta_guardado, dpi=300, bbox_inches='tight')
        plt.close()
        
        print(f"  ✓ Guardada: {nombre_archivo}")

def graficar_distribuciones(df, ruta_resultados, nombre_dataset):
    """
    Crear gráficas de distribución para cada variable.
    """
    print(f"\nGenerando gráficas de distribución para {nombre_dataset}...")
    
    columnas_numericas = df.select_dtypes(include=[np.number]).columns.tolist()
    
    for columna in columnas_numericas:
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        fig.suptitle(f'Análisis de Distribución: {columna} ({nombre_dataset})', fontsize=16, fontweight='bold')
        
        # Eliminar valores NaN para gráficos
        datos = df[columna].dropna()
        
        if len(datos) > 0:
            # Histograma
            axes[0, 0].hist(datos, bins=50, alpha=0.7, color='skyblue', edgecolor='black')
            axes[0, 0].set_title('Histograma')
            axes[0, 0].set_xlabel(columna)
            axes[0, 0].set_ylabel('Frecuencia')
            axes[0, 0].grid(True, alpha=0.3)
            
            # Boxplot
            axes[0, 1].boxplot(datos)
            axes[0, 1].set_title('Boxplot')
            axes[0, 1].set_ylabel(columna)
            axes[0, 1].grid(True, alpha=0.3)
            
            # Q-Q plot
            from scipy import stats
            stats.probplot(datos, dist="norm", plot=axes[1, 0])
            axes[1, 0].set_title('Q-Q Plot (Normal)')
            axes[1, 0].grid(True, alpha=0.3)
            
            # Density plot
            sns.kdeplot(data=datos, ax=axes[1, 1], fill=True, alpha=0.7)
            axes[1, 1].set_title('Density Plot')
            axes[1, 1].set_xlabel(columna)
            axes[1, 1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        # Guardar gráfica
        nombre_archivo = f'distribucion_{columna.lower()}_{nombre_dataset.lower()}.png'
        ruta_guardado = os.path.join(ruta_resultados, nombre_archivo)
        plt.savefig(ruta_guardado, dpi=300, bbox_inches='tight')
        plt.close()
        
        print(f"  ✓ Guardada: {nombre_archivo}")

def graficar_outliers(df, ruta_resultados, nombre_dataset):
    """
    Crear gráficas específicas para visualización de outliers.
    """
    print(f"\nGenerando gráficas de outliers para {nombre_dataset}...")
    
    columnas_numericas = df.select_dtypes(include=[np.number]).columns.tolist()
    
    for columna in columnas_numericas:
        plt.figure(figsize=(15, 8))
        
        datos = df[columna].dropna()
        
        if len(datos) > 0:
            # Calcular límites de outliers (IQR)
            q1 = datos.quantile(0.25)
            q3 = datos.quantile(0.75)
            iqr = q3 - q1
            limite_inferior = q1 - 1.5 * iqr
            limite_superior = q3 + 1.5 * iqr
            
            # Identificar outliers
            outliers = datos[(datos < limite_inferior) | (datos > limite_superior)]
            datos_normales = datos[(datos >= limite_inferior) & (datos <= limite_superior)]
            
            # Crear scatter plot
            plt.scatter(range(len(datos_normales)), datos_normales, 
                       alpha=0.6, s=10, label='Datos normales', color='blue')
            plt.scatter(outliers.index, outliers, 
                       alpha=0.8, s=20, label='Outliers', color='red', marker='x')
            
            # Agregar líneas de límites
            plt.axhline(y=limite_inferior, color='orange', linestyle='--', 
                       alpha=0.7, label=f'Límite inferior: {limite_inferior:.2f}')
            plt.axhline(y=limite_superior, color='orange', linestyle='--', 
                       alpha=0.7, label=f'Límite superior: {limite_superior:.2f}')
            
            plt.title(f'Detección de Outliers: {columna} ({nombre_dataset})', 
                     fontsize=14, fontweight='bold')
            plt.xlabel('Índice')
            plt.ylabel(columna)
            plt.legend()
            plt.grid(True, alpha=0.3)
            
            # Agregar información de outliers
            info_text = f'Outlers detectados: {len(outliers)} ({len(outliers)/len(datos)*100:.1f}%)'
            plt.text(0.02, 0.98, info_text, transform=plt.gca().transAxes, 
                    verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
        
        plt.tight_layout()
        
        # Guardar gráfica
        nombre_archivo = f'outliers_{columna.lower()}_{nombre_dataset.lower()}.png'
        ruta_guardado = os.path.join(ruta_resultados, nombre_archivo)
        plt.savefig(ruta_guardado, dpi=300, bbox_inches='tight')
        plt.close()
        
        print(f"  ✓ Guardada: {nombre_archivo}")

def graficar_matriz_correlacion(df, ruta_resultados, nombre_dataset):
    """
    Crear matriz de correlación entre variables.
    """
    print(f"\nGenerando matriz de correlación para {nombre_dataset}...")
    
    # Seleccionar solo columnas numéricas
    df_numericas = df.select_dtypes(include=[np.number])
    
    if df_numericas.shape[1] > 1:  # Necesitamos al menos 2 columnas
        # Calcular matriz de correlación
        correlacion = df_numericas.corr()
        
        # Crear heatmap
        plt.figure(figsize=(12, 10))
        mask = np.triu(np.ones_like(correlacion, dtype=bool))
        
        sns.heatmap(correlacion, mask=mask, annot=True, cmap='coolwarm', center=0,
                   square=True, fmt='.2f', cbar_kws={"shrink": .8})
        
        plt.title(f'Matriz de Correlación ({nombre_dataset})', fontsize=16, fontweight='bold')
        plt.tight_layout()
        
        # Guardar gráfica
        nombre_archivo = f'matriz_correlacion_{nombre_dataset.lower()}.png'
        ruta_guardado = os.path.join(ruta_resultados, nombre_archivo)
        plt.savefig(ruta_guardado, dpi=300, bbox_inches='tight')
        plt.close()
        
        print(f"  ✓ Guardada: {nombre_archivo}")
    else:
        print("  ⚠️  No hay suficientes columnas numéricas para matriz de correlación")

def graficar_comparacion_datasets(df_original, df_limpiado, ruta_resultados):
    """
    Crear gráficas comparativas entre datasets original y limpiado.
    """
    print("\nGenerando gráficas comparativas...")
    
    columnas_numericas = df_original.select_dtypes(include=[np.number]).columns.tolist()
    
    for columna in columnas_numericas:
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        fig.suptitle(f'Comparación Original vs Limpiado: {columna}', fontsize=16, fontweight='bold')
        
        # Datos originales
        datos_orig = df_original[columna].dropna()
        datos_limpios = df_limpiado[columna].dropna()
        
        # Comparación de histogramas
        axes[0, 0].hist(datos_orig, bins=50, alpha=0.5, label='Original', color='blue')
        axes[0, 0].hist(datos_limpios, bins=50, alpha=0.5, label='Limpiado', color='green')
        axes[0, 0].set_title('Comparación de Histogramas')
        axes[0, 0].set_xlabel(columna)
        axes[0, 0].set_ylabel('Frecuencia')
        axes[0, 0].legend()
        axes[0, 0].grid(True, alpha=0.3)
        
        # Comparación de boxplots
        datos_boxplot = [datos_orig, datos_limpios]
        bp = axes[0, 1].boxplot(datos_boxplot, labels=['Original', 'Limpiado'])
        axes[0, 1].set_title('Comparación de Boxplots')
        axes[0, 1].set_ylabel(columna)
        axes[0, 1].grid(True, alpha=0.3)
        
        # Series temporales (si hay TimeStamp)
        if 'TimeStamp' in df_original.columns:
            df_original['TimeStamp'] = pd.to_datetime(df_original['TimeStamp'])
            df_limpiado['TimeStamp'] = pd.to_datetime(df_limpiado['TimeStamp'])
            
            axes[1, 0].plot(df_original['TimeStamp'], df_original[columna], 
                           alpha=0.5, label='Original', color='blue', linewidth=0.5)
            axes[1, 0].plot(df_limpiado['TimeStamp'], df_limpiado[columna], 
                           alpha=0.5, label='Limpiado', color='green', linewidth=0.5)
            axes[1, 0].set_title('Comparación de Series Temporales')
            axes[1, 0].set_xlabel('Fecha y Hora')
            axes[1, 0].set_ylabel(columna)
            axes[1, 0].legend()
            axes[1, 0].grid(True, alpha=0.3)
            axes[1, 0].tick_params(axis='x', rotation=45)
        else:
            axes[1, 0].text(0.5, 0.5, 'No hay datos temporales', 
                           ha='center', va='center', transform=axes[1, 0].transAxes)
            axes[1, 0].set_title('Comparación de Series Temporales')
        
        # Estadísticas comparativas
        stats_text = f"""Estadísticas Comparativas:
        
Original:
  Media: {datos_orig.mean():.2f}
  Mediana: {datos_orig.median():.2f}
  Desv. Std: {datos_orig.std():.2f}
  Faltantes: {df_original[columna].isna().sum()}

Limpiado:
  Media: {datos_limpios.mean():.2f}
  Mediana: {datos_limpios.median():.2f}
  Desv. Std: {datos_limpios.std():.2f}
  Faltantes: {df_limpiado[columna].isna().sum()}"""
        
        axes[1, 1].text(0.05, 0.95, stats_text, transform=axes[1, 1].transAxes,
                       verticalalignment='top', fontfamily='monospace', fontsize=9)
        axes[1, 1].set_title('Resumen Estadístico')
        axes[1, 1].axis('off')
        
        plt.tight_layout()
        
        # Guardar gráfica
        nombre_archivo = f'comparacion_{columna.lower()}.png'
        ruta_guardado = os.path.join(ruta_resultados, nombre_archivo)
        plt.savefig(ruta_guardado, dpi=300, bbox_inches='tight')
        plt.close()
        
        print(f"  ✓ Guardada: {nombre_archivo}")

def generar_resumen_visualizacion(ruta_resultados):
    """
    Generar un resumen de todas las gráficas creadas.
    """
    print(f"\n{'='*60}")
    print("RESUMEN DE VISUALIZACIONES GENERADAS")
    print(f"{'='*60}")
    
    archivos = os.listdir(ruta_resultados)
    archivos_png = [f for f in archivos if f.endswith('.png')]
    
    if archivos_png:
        print(f"\nTotal de gráficas generadas: {len(archivos_png)}")
        print(f"Ubicación: {ruta_resultados}")
        
        print("\nLista de gráficas:")
        for i, archivo in enumerate(sorted(archivos_png), 1):
            print(f"  {i:2d}. {archivo}")
    else:
        print("No se generaron gráficas.")

def main():
    print("INICIO DEL PROCESO DE VISUALIZACIÓN")
    print(f"Fecha y hora: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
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
    
    # Generar visualizaciones para dataset original
    graficar_series_temporales(df_original, ruta_resultados)
    graficar_distribuciones(df_original, ruta_resultados, "Original")
    graficar_outliers(df_original, ruta_resultados, "Original")
    graficar_matriz_correlacion(df_original, ruta_resultados, "Original")
    
    # Procesar dataset limpiado si existe
    if os.path.exists(ruta_limpiado):
        print(f"\nCargando datos limpiados...")
        df_limpiado = pd.read_csv(ruta_limpiado)
        print(f"Dataset limpiado cargado: {df_limpiado.shape}")
        
        # Generar visualizaciones para dataset limpiado
        graficar_distribuciones(df_limpiado, ruta_resultados, "Limpiado")
        graficar_outliers(df_limpiado, ruta_resultados, "Limpiado")
        graficar_matriz_correlacion(df_limpiado, ruta_resultados, "Limpiado")
        
        # Generar comparaciones
        graficar_comparacion_datasets(df_original, df_limpiado, ruta_resultados)
    else:
        print(f"\n⚠️  No se encontró el archivo limpiado: {ruta_limpiado}")
        print("Ejecuta primero el script de imputación para generar DATA_LIMPIA.csv")
    
    # Generar resumen
    generar_resumen_visualizacion(ruta_resultados)
    
    print(f"\n{'='*60}")
    print("PROCESO DE VISUALIZACIÓN COMPLETADO")
    print(f"Fecha y hora: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}")

if __name__ == "__main__":
    main()
