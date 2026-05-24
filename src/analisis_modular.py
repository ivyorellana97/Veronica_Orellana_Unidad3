import pandas as pd
import numpy as np
from scipy import stats
from joblib import dump
import os

def calcular_estadisticas_dbo(datos_dbo):
    """
    Calcula estadísticas clave de la DBO usando NumPy y SciPy.
    """
    media = np.mean(datos_dbo)
    desviacion = np.std(datos_dbo, ddof=1)
    
    n = len(datos_dbo)
    ic_95 = stats.t.interval(
        0.95, 
        df=n-1, 
        loc=media, 
        scale=stats.sem(datos_dbo)
    )
    
    return {
        "dbo_media": float(media),
        "dbo_std": float(desviacion),
        "ic_95_inferior": float(ic_95[0]),
        "ic_95_superior": float(ic_95[1])
    }

if __name__ == "__main__":
    print("Iniciando análisis modular con NumPy y SciPy...")
    
    df = pd.read_excel('dataset_set_A_aguas_residuales.xlsx')
    
    resultados_estadisticos = calcular_estadisticas_dbo(df['DBO_salida_mg_L'])
    
    print("\nResultados del Análisis Estadístico de DBO de Salida:")
    for clave, valor in resultados_estadisticos.items():
        print(f" - {clave}: {valor:.2f}")
    
    if not os.path.exists('outputs'):
        os.makedirs('outputs')
        
    ruta_joblib = 'outputs/resultados_dbo.joblib'
    dump(resultados_estadisticos, ruta_joblib)
    print(f"\nResultados guardados exitosamente en: '{ruta_joblib}' mediante Joblib.")