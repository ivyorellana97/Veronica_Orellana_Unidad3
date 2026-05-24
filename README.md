# Análisis de Eficiencia y Cumplimiento Normativo - AquaLimpia S.A.

## 🎯 Objetivo del Proyecto
Desarrollar un flujo de trabajo analítico, colaborativo y reproducible para diagnosticar el desempeño operativo y ambiental de las plantas de tratamiento de aguas residuales de AquaLimpia S.A., identificando las causas de los incumplimientos en los niveles de Demanda Biológica de Oxígeno (DBO).

## 📊 Datos Utilizados
El análisis se basa en el registro histórico de las plantas (`dataset_set_A_aguas_residuales.xlsx`), el cual contiene información estructurada sobre:
* **Operaciones:** Caudal de entrada, energía de aireación, lodos generados y pH.
* **Calidad:** Carga contaminante de DBO y SST de entrada.
* **Cumplimiento:** DBO de salida y estado binario de cumplimiento normativo (1 = Cumple, 0 = No cumple).

## ⚙️ Metodología y Flujo de Trabajo
1. **Carga y exploración de datos:** Uso de `pandas` para la lectura y segmentación de los registros.
2. **Modularización:** Implementación de funciones con `NumPy` y `SciPy` para análisis estadístico, guardando los artefactos generados mediante `Joblib`.
3. **Generación de reportes:** Exportación automatizada de archivos CSV diferenciados para el **Área de Operaciones** y el **Área de Gestión Ambiental**.
4. **Visualización:** Construcción de un *dashboard* interactivo con `Plotly` para comparar el caudal y la dispersión del DBO de salida entre plantas.

## 📈 Resultados Principales
* Se ha automatizado la entrega de reportes específicos por área, optimizando el tiempo de respuesta ante fiscalizaciones.
* El *dashboard* generado permite a la gerencia monitorear visualmente las tendencias históricas y detectar anomalías en la calidad del efluente de manera proactiva.
* El análisis estadístico modular (disponible en `/src`) expone las métricas de variabilidad en el consumo energético y la generación de lodos.

## 🛠️ Requisitos de Ejecución (Reproducibilidad)
Para ejecutar este análisis localmente, instale las dependencias mediante el siguiente comando:
"pip install -r requirements.txt"

Posteriormente, ejecute el script principal ubicado en la carpeta fuente:
"python src/main.py"