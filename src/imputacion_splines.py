import pandas as pd
import numpy as np
from scipy.interpolate import UnivariateSpline
import os
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

def imputar_splines_polinomiales(ruta_entrada, ruta_salida):
    """
    Realiza imputación de valores faltantes mediante splines polinomiales
    para cada columna numérica del dataset.
    
    Args:
        ruta_entrada (str): Ruta del archivo CSV de entrada
        ruta_salida (str): Ruta del archivo CSV de salida
    """
    print(f"Cargando datos desde: {ruta_entrada}")
    df = pd.read_csv(ruta_entrada)
    
    # Convertir TimeStamp a datetime y luego a timestamp numérico
    df['TimeStamp'] = pd.to_datetime(df['TimeStamp'])
    df['timestamp_num'] = df['TimeStamp'].astype(np.int64) // 10**9  # Convertir a segundos
    
    # Identificar columnas numéricas (excluyendo TimeStamp y timestamp_num)
    columnas_numericas = df.select_dtypes(include=[np.number]).columns.tolist()
    columnas_numericas = [col for col in columnas_numericas if col != 'timestamp_num']
    
    print(f"Columnas numéricas encontradas: {columnas_numericas}")
    
    # Crear copia para imputación
    df_imputado = df.copy()
    
    # Imputar cada columna usando splines
    for columna in columnas_numericas:
        print(f"\nProcesando columna: {columna}")
        
        # Contar valores faltantes antes de imputación
        valores_faltantes = df[columna].isna().sum()
        print(f"  Valores faltantes antes: {valores_faltantes}")
        
        if valores_faltantes > 0:
            # Obtener índices donde no hay valores faltantes
            indices_validos = df[columna].notna()
            
            if indices_validos.sum() >= 3:  # Necesitamos al menos 3 puntos para spline
                # Extraer coordenadas para el spline
                x_validos = df.loc[indices_validos, 'timestamp_num']
                y_validos = df.loc[indices_validos, columna]
                
                # Crear spline con suavizado
                try:
                    # Usar un factor de suavizado basado en la variabilidad de los datos
                    spline = UnivariateSpline(x_validos, y_validos, s=len(y_validos) * np.var(y_validos) * 0.1)
                    
                    # Obtener índices donde hay valores faltantes
                    indices_faltantes = df[columna].isna()
                    x_faltantes = df.loc[indices_faltantes, 'timestamp_num']
                    
                    # Imputar valores usando el spline
                    valores_imputados = spline(x_faltantes)
                    df_imputado.loc[indices_faltantes, columna] = valores_imputados
                    
                    print(f"  Valores imputados: {len(valores_imputados)}")
                    
                except Exception as e:
                    print(f"  Error en spline para {columna}: {e}")
                    # Usar interpolación lineal como fallback
                    df_imputado[columna] = df_imputado[columna].interpolate(method='linear')
            else:
                print(f"  Insuficientes datos válidos para spline en {columna}")
                # Usar interpolación lineal como fallback
                df_imputado[columna] = df_imputado[columna].interpolate(method='linear')
        else:
            print(f"  No hay valores faltantes en {columna}")
    
    # Eliminar columna temporal timestamp_num
    df_imputado = df_imputado.drop('timestamp_num', axis=1)
    
    # Guardar resultado
    print(f"\nGuardando datos imputados en: {ruta_salida}")
    df_imputado.to_csv(ruta_salida, index=False)
    
    # Resumen de imputación
    print("\n=== RESUMEN DE IMPUTACIÓN ===")
    for columna in columnas_numericas:
        faltantes_original = df[columna].isna().sum()
        faltantes_final = df_imputado[columna].isna().sum()
        print(f"{columna}: {faltantes_original} → {faltantes_final} valores faltantes")
    
    return df_imputado

def main():
    # Definir rutas absolutas
    ruta_base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ruta_entrada = os.path.join(ruta_base, 'DATA', 'DATA_COMBINED.csv')
    ruta_salida = os.path.join(ruta_base, 'DATA', 'DATA_LIMPIA.csv')
    
    print(f"Ruta base: {ruta_base}")
    print(f"Ruta entrada: {ruta_entrada}")
    print(f"Ruta salida: {ruta_salida}")
    
    # Verificar que el archivo de entrada existe
    if not os.path.exists(ruta_entrada):
        print(f"Error: No se encuentra el archivo {ruta_entrada}")
        return
    
    # Realizar imputación
    try:
        df_imputado = imputar_splines_polinomiales(ruta_entrada, ruta_salida)
        print("\n✅ Imputación completada exitosamente")
        print(f"Datos guardados en: {ruta_salida}")
        print(f"Dimensiones del dataset final: {df_imputado.shape}")
    except Exception as e:
        print(f"\n❌ Error durante la imputación: {e}")

if __name__ == "__main__":
    main()
