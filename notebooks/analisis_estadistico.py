import pandas as pd
import numpy as np
import os
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

def analizar_datos_csv(ruta_archivo, nombre_archivo):
    """
    Realiza análisis estadístico descriptivo completo de un archivo CSV.
    
    Args:
        ruta_archivo (str): Ruta del archivo CSV a analizar
        nombre_archivo (str): Nombre descriptivo del archivo para reportes
    
    Returns:
        dict: Diccionario con resultados del análisis
    """
    print(f"\n{'='*60}")
    print(f"ANÁLISIS ESTADÍSTICO DESCRIPTIVO: {nombre_archivo}")
    print(f"{'='*60}")
    
    # Cargar datos
    print(f"Cargando datos desde: {ruta_archivo}")
    df = pd.read_csv(ruta_archivo)
    
    print(f"Dimensiones del dataset: {df.shape}")
    print(f"Columnas: {list(df.columns)}")
    
    # Identificar columnas numéricas
    columnas_numericas = df.select_dtypes(include=[np.number]).columns.tolist()
    columnas_no_numericas = df.select_dtypes(exclude=[np.number]).columns.tolist()
    
    print(f"\nColumnas numéricas ({len(columnas_numericas)}): {columnas_numericas}")
    print(f"Columnas no numéricas ({len(columnas_no_numericas)}): {columnas_no_numericas}")
    
    # Análisis por cada columna numérica
    resultados = {
        'nombre_archivo': nombre_archivo,
        'dimensiones': df.shape,
        'columnas_numericas': columnas_numericas,
        'analisis_columnas': {}
    }
    
    print(f"\n{'='*60}")
    print("ANÁLISIS POR COLUMNA NUMÉRICA")
    print(f"{'='*60}")
    
    for columna in columnas_numericas:
        print(f"\n--- Análisis de columna: {columna} ---")
        
        # Estadísticas básicas
        datos_columna = df[columna].dropna()  # Eliminar NaN para estadísticas
        
        if len(datos_columna) > 0:
            stats = {
                'total_registros': len(df[columna]),
                'valores_validos': len(datos_columna),
                'valores_faltantes': df[columna].isna().sum(),
                'porcentaje_faltantes': (df[columna].isna().sum() / len(df)) * 100,
                'media': datos_columna.mean(),
                'mediana': datos_columna.median(),
                'moda': datos_columna.mode().iloc[0] if not datos_columna.mode().empty else np.nan,
                'desviacion_estandar': datos_columna.std(),
                'varianza': datos_columna.var(),
                'minimo': datos_columna.min(),
                'maximo': datos_columna.max(),
                'rango': datos_columna.max() - datos_columna.min(),
                'q1': datos_columna.quantile(0.25),
                'q3': datos_columna.quantile(0.75),
                'iqr': datos_columna.quantile(0.75) - datos_columna.quantile(0.25),
                'asimetria': datos_columna.skew(),
                'curtosis': datos_columna.kurtosis(),
                'coeficiente_variacion': datos_columna.std() / datos_columna.mean() if datos_columna.mean() != 0 else np.nan
            }
            
            # Detección de outliers usando método IQR
            q1 = stats['q1']
            q3 = stats['q3']
            iqr = stats['iqr']
            limite_inferior = q1 - 1.5 * iqr
            limite_superior = q3 + 1.5 * iqr
            
            outliers = datos_columna[(datos_columna < limite_inferior) | (datos_columna > limite_superior)]
            
            stats.update({
                'limite_inferior_outliers': limite_inferior,
                'limite_superior_outliers': limite_superior,
                'num_outliers': len(outliers),
                'porcentaje_outliers': (len(outliers) / len(datos_columna)) * 100,
                'valores_outliers': outliers.tolist()[:10]  # Primeros 10 outliers
            })
            
            # Detección de outliers usando método Z-score (más estricto)
            z_scores = np.abs((datos_columna - datos_columna.mean()) / datos_columna.std())
            outliers_z = datos_columna[z_scores > 3]
            
            stats.update({
                'num_outliers_zscore': len(outliers_z),
                'porcentaje_outliers_zscore': (len(outliers_z) / len(datos_columna)) * 100
            })
            
            # Imprimir resultados
            print(f"  Total registros: {stats['total_registros']:,}")
            print(f"  Valores válidos: {stats['valores_validos']:,}")
            print(f"  Valores faltantes: {stats['valores_faltantes']:,} ({stats['porcentaje_faltantes']:.2f}%)")
            print(f"  Media: {stats['media']:.4f}")
            print(f"  Mediana: {stats['mediana']:.4f}")
            print(f"  Desviación estándar: {stats['desviacion_estandar']:.4f}")
            print(f"  Mínimo: {stats['minimo']:.4f}")
            print(f"  Máximo: {stats['maximo']:.4f}")
            print(f"  Rango: {stats['rango']:.4f}")
            print(f"  Q1: {stats['q1']:.4f}")
            print(f"  Q3: {stats['q3']:.4f}")
            print(f"  IQR: {stats['iqr']:.4f}")
            print(f"  Asimetría: {stats['asimetria']:.4f}")
            print(f"  Curtosis: {stats['curtosis']:.4f}")
            print(f"  Coef. de variación: {stats['coeficiente_variacion']:.4f}")
            print(f"  Outliers (IQR): {stats['num_outliers']} ({stats['porcentaje_outliers']:.2f}%)")
            print(f"  Outliers (Z-score): {stats['num_outliers_zscore']} ({stats['porcentaje_outliers_zscore']:.2f}%)")
            
            if stats['num_outliers'] > 0:
                print(f"  Límites outliers: [{limite_inferior:.4f}, {limite_superior:.4f}]")
                print(f"  Primeros outliers: {outliers.head().tolist()}")
            
        else:
            stats = {
                'total_registros': len(df[columna]),
                'valores_validos': 0,
                'valores_faltantes': df[columna].isna().sum(),
                'porcentaje_faltantes': 100.0,
                'error': 'Todos los valores son NaN'
            }
            print(f"  ❌ Todos los valores son NaN")
        
        resultados['analisis_columnas'][columna] = stats
    
    # Análisis de columnas no numéricas
    if columnas_no_numericas:
        print(f"\n{'='*60}")
        print("ANÁLISIS DE COLUMNAS NO NUMÉRICAS")
        print(f"{'='*60}")
        
        for columna in columnas_no_numericas:
            print(f"\n--- Análisis de columna: {columna} ---")
            valores_unicos = df[columna].nunique()
            valores_faltantes = df[columna].isna().sum()
            
            print(f"  Total registros: {len(df):,}")
            print(f"  Valores únicos: {valores_unicos:,}")
            print(f"  Valores faltantes: {valores_faltantes:,} ({(valores_faltantes/len(df))*100:.2f}%)")
            
            if columna == 'TimeStamp':
                df[columna] = pd.to_datetime(df[columna], errors='coerce')
                fecha_min = df[columna].min()
                fecha_max = df[columna].max()
                print(f"  Rango de fechas: {fecha_min} a {fecha_max}")
                print(f"  Período: {(fecha_max - fecha_min).days} días")
            
            resultados['analisis_columnas'][columna] = {
                'tipo': 'no_numerica',
                'total_registros': len(df),
                'valores_unicos': valores_unicos,
                'valores_faltantes': valores_faltantes,
                'porcentaje_faltantes': (valores_faltantes/len(df))*100
            }
    
    return resultados

def generar_reporte_comparativo(resultados_original, resultados_limpiado):
    """
    Genera un reporte comparativo entre los datasets original y limpiado.
    """
    print(f"\n{'='*80}")
    print("REPORTE COMPARATIVO: ORIGINAL vs LIMPIADO")
    print(f"{'='*80}")
    
    columnas_orig = resultados_original['columnas_numericas']
    columnas_limpias = resultados_limpiado['columnas_numericas']
    
    print(f"\nDimensiones:")
    print(f"  Original: {resultados_original['dimensiones']}")
    print(f"  Limpiado: {resultados_limpiado['dimensiones']}")
    
    print(f"\nComparación de valores faltantes:")
    print(f"{'Columna':<25} {'Faltantes Orig':<15} {'Faltantes Lim':<15} {'Mejora':<10}")
    print("-" * 70)
    
    for columna in columnas_orig:
        if columna in columnas_limpias:
            faltantes_orig = resultados_original['analisis_columnas'][columna]['valores_faltantes']
            faltantes_limpios = resultados_limpiado['analisis_columnas'][columna]['valores_faltantes']
            mejora = faltantes_orig - faltantes_limpios
            mejora_pct = (mejora / faltantes_orig * 100) if faltantes_orig > 0 else 0
            
            print(f"{columna:<25} {faltantes_orig:<15} {faltantes_limpios:<15} {mejora_pct:>6.1f}%")

def main():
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
    
    print("INICIO DEL ANÁLISIS ESTADÍSTICO DESCRIPTIVO")
    print(f"Fecha y hora: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Analizar archivo original
    resultados_original = analizar_datos_csv(ruta_original, "DATA_COMBINED.csv")
    
    # Analizar archivo limpiado si existe
    if os.path.exists(ruta_limpiado):
        resultados_limpiado = analizar_datos_csv(ruta_limpiado, "DATA_LIMPIA.csv")
        
        # Generar reporte comparativo
        generar_reporte_comparativo(resultados_original, resultados_limpiado)
    else:
        print(f"\n⚠️  No se encontró el archivo limpiado: {ruta_limpiado}")
        print("Ejecuta primero el script de imputación para generar DATA_LIMPIA.csv")
    
    print(f"\n{'='*80}")
    print("ANÁLISIS COMPLETADO")
    print(f"Fecha y hora: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*80}")

if __name__ == "__main__":
    main()
