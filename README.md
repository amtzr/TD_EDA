# Imputación de Valores Faltantes y Análisis Estadístico

Este proyecto realiza la imputación de valores faltantes mediante el método de splines polinomiales y un análisis estadístico completo de datos ambientales.

## 📋 Descripción del Proyecto

El proyecto procesa datos de sensores ambientales que contienen valores faltantes, aplicando técnicas avanzadas de imputación y análisis estadístico para garantizar la integridad y calidad de los datos.

### 🎯 Objetivos

- Imputar valores faltantes utilizando splines polinomiales
- Realizar análisis estadístico descriptivo completo
- Detectar y analizar outliers en cada variable
- Generar visualizaciones comprensivas de los datos
- Comparar datasets original y procesado

## 📁 Estructura del Proyecto

```
IMPUTACION_VALORES_ELIMINACION_OUTLIERS/
├── DATA/
│   ├── DATA_COMBINED.csv          # Dataset original con valores faltantes
│   └── DATA_LIMPIA.csv            # Dataset con valores imputados (generado)
├── src/
│   └── imputacion_splines.py      # Script principal de imputación
├── notebooks/
│   ├── analisis_estadistico.py    # Análisis estadístico descriptivo
│   └── visualizacion.py           # Generación de gráficas
├── results/                       # Gráficas generadas (creado automáticamente)
├── requirements.txt               # Dependencias del proyecto
├── README.md                      # Este archivo
└── LICENSE                        # Licencia del proyecto
```

## 🚀 Instalación y Configuración

### Prerrequisitos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Pasos de Instalación

1. **Clonar o descargar el proyecto**
   ```bash
   # Si estás usando el proyecto localmente, asegúrate de tener todos los archivos
   ```

2. **Crear un entorno virtual (recomendado)**
   ```bash
   python -m venv venv
   
   # En Windows
   venv\Scripts\activate
   
   # En Unix/MacOS
   source venv/bin/activate
   ```

3. **Instalar las dependencias**
   ```bash
   pip install -r requirements.txt
   ```

## 📊 Datos de Entrada

El proyecto espera un archivo CSV con la siguiente estructura:

- **TimeStamp**: Marca de tiempo de las mediciones
- **carbon_monoxide_Data**: Niveles de monóxido de carbono
- **ozone_Data**: Niveles de ozono
- **pm10_Data**: Partículas PM10
- **pm25_Data**: Partículas PM2.5
- **relative_humidity_Data**: Humedad relativa
- **temperature_Data**: Temperatura

## 🔧 Uso del Proyecto

### 1. Imputación de Valores Faltantes

Ejecuta el script principal de imputación:

```bash
cd src
python imputacion_splines.py
```

Este script:
- Lee `DATA_COMBINED.csv`
- Aplica imputación mediante splines polinomiales a cada columna numérica
- Genera `DATA_LIMPIA.csv` con los valores imputados
- Muestra un resumen de la imputación realizada

### 2. Análisis Estadístico Descriptivo

Ejecuta el análisis estadístico:

```bash
cd notebooks
python analisis_estadistico.py
```

Este script genera:
- Estadísticas descriptivas para cada columna
- Detección de outliers usando métodos IQR y Z-score
- Comparación entre datasets original y limpiado
- Reporte completo en consola

### 3. Generación de Visualizaciones

Crea las gráficas del análisis:

```bash
cd notebooks
python visualizacion.py
```

Este script genera:
- Series temporales para cada variable
- Histogramas y diagramas de caja
- Gráficos de detección de outliers
- Matrices de correlación
- Comparaciones entre datasets original y limpiado

Las gráficas se guardan automáticamente en la carpeta `results/`.

## 📈 Metodología de Imputación

### Splines Polinomiales

El proyecto utiliza **splines polinomiales** para la imputación de valores faltantes:

1. **Conversión temporal**: Las marcas de tiempo se convierten a valores numéricos
2. **Creación de splines**: Se ajusta un spline polinomial a los datos válidos
3. **Imputación**: Se utilizan los splines para estimar valores faltantes
4. **Validación**: Se verifica la calidad de la imputación

### Ventajas del Método

- **Preserva tendencias temporales**: Mantiene la estructura temporal de los datos
- **Suavizado natural**: Evita saltos bruscos en los valores imputados
- **Adaptable**: Se ajusta a diferentes patrones de datos
- **Robusto**: Maneja correctamente múltiples valores faltantes consecutivos

## 📊 Análisis Estadístico

El proyecto realiza un análisis completo que incluye:

### Estadísticas Descriptivas
- Media, mediana, moda
- Desviación estándar y varianza
- Cuartiles y rango intercuartílico
- Asimetría y curtosis
- Coeficiente de variación

### Detección de Outliers
- **Método IQR**: Valores fuera de [Q1-1.5×IQR, Q3+1.5×IQR]
- **Método Z-score**: Valores con |Z| > 3
- Visualización de outliers
- Porcentaje de outliers por variable

### Análisis Comparativo
- Comparación antes/después de la imputación
- Cambios en distribuciones
- Impacto en estadísticas clave

## 📈 Visualizaciones Generadas

### Series Temporales
- Evolución de cada variable en el tiempo
- Identificación visual de patrones y tendencias

### Análisis de Distribución
- Histogramas de frecuencia
- Diagramas de caja (boxplots)
- Gráficos Q-Q para normalidad
- Gráficos de densidad

### Detección de Outliers
- Scatter plots con outliers destacados
- Límites de detección visualizados
- Estadísticas de outliers

### Correlaciones
- Matriz de correlación entre variables
- Mapa de calor visual

### Comparaciones
- Antes/después de la imputación
- Cambios en distribuciones
- Impacto en outliers

## 🔍 Resultados Esperados

Al ejecutar el proyecto completo, obtendrás:

1. **Dataset limpio**: `DATA_LIMPIA.csv` con valores imputados
2. **Reporte estadístico**: Análisis completo en consola
3. **Visualizaciones**: Múltiples gráficas en `results/`
4. **Comparación**: Análisis antes/después de la imputación

## ⚙️ Configuración Avanzada

### Parámetros de Imputación

Puedes ajustar los parámetros en `src/imputacion_splines.py`:

```python
# Factor de suavizado del spline
spline = UnivariateSpline(x_validos, y_validos, s=len(y_validos) * np.var(y_validos) * 0.1)

# Límites para detección de outliers
limite_inferior = q1 - 1.5 * iqr
limite_superior = q3 + 1.5 * iqr
```

### Personalización de Gráficas

Modifica los estilos en `notebooks/visualizacion.py`:

```python
# Configurar estilo
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")
plt.rcParams['figure.figsize'] = (12, 8)
```

## 🐛 Solución de Problemas

### Problemas Comunes

1. **Error de importación**: Asegúrate de instalar todas las dependencias
   ```bash
   pip install -r requirements.txt
   ```

2. **Archivo no encontrado**: Verifica que `DATA_COMBINED.csv` exista en `DATA/`

3. **Error de memoria**: Para datasets muy grandes, considera procesar por chunks

4. **Problemas con fechas**: Verifica el formato de la columna `TimeStamp`

### Requisitos del Sistema

- **RAM**: Mínimo 4GB (8GB recomendado para datasets grandes)
- **Almacenamiento**: Espacio suficiente para datasets y gráficas
- **Python**: 3.8+ con todas las dependencias instaladas

## 📝 Licencia

Este proyecto está licenciado bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 🤝 Contribución

Las contribuciones son bienvenidas. Por favor:

1. Fork del proyecto
2. Crear una rama de características
3. Realizar los cambios
4. Enviar un pull request

## 📞 Contacto

Para preguntas o soporte, por favor abre un issue en el repositorio del proyecto.

## 🔄 Versiones

- **v1.0.0**: Versión inicial con imputación por splines y análisis estadístico completo

---

**Nota**: Este proyecto está diseñado para datasets de series temporales ambientales, pero puede adaptarse para otros tipos de datos con valores faltantes.
