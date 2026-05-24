import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os
from openpyxl.styles import PatternFill, Font

def crear_directorios():
    if not os.path.exists('outputs'):
        os.makedirs('outputs')

def guardar_excel_con_formato(df, ruta, nombre_hoja):
    """Guarda un DataFrame en Excel con títulos de color y columnas ajustadas."""
    with pd.ExcelWriter(ruta, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name=nombre_hoja)
        worksheet = writer.sheets[nombre_hoja]
        
        relleno_titulo = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
        fuente_titulo = Font(color="FFFFFF", bold=True)
        
        for celda in worksheet[1]:
            celda.fill = relleno_titulo
            celda.font = fuente_titulo
            
        for col in worksheet.columns:
            max_length = 0
            col_letra = col[0].column_letter 
            for celda in col:
                try:
                    if len(str(celda.value)) > max_length:
                        max_length = len(str(celda.value))
                except:
                    pass
            worksheet.column_dimensions[col_letra].width = max_length + 2

def procesar_datos_y_exportar(ruta_archivo):
    df = pd.read_excel(ruta_archivo)
    
    columnas_operaciones = [
        'fecha_registro', 'planta', 'caudal_entrada_m3_d', 
        'DBO_entrada_mg_L', 'DBO_salida_mg_L', 
        'energia_aeracion_kWh', 'lodos_generados_kg_d'
    ]
    df_operaciones = df[columnas_operaciones].copy()
    guardar_excel_con_formato(df_operaciones, 'outputs/reporte_operaciones.xlsx', 'Operaciones')
    
    columnas_ambiental = [
        'fecha_registro', 'planta', 'DBO_salida_mg_L', 'cumplimiento_norma'
    ]
    df_ambiental = df[columnas_ambiental].copy()
    guardar_excel_con_formato(df_ambiental, 'outputs/reporte_gestion_ambiental.xlsx', 'Ambiental')
    
    print("Archivos Excel (.xlsx) exportados con diseño profesional en la carpeta 'outputs'.")
    return df

def generar_dashboard(df):
    resumen_planta = df.groupby('planta')[['caudal_entrada_m3_d', 'DBO_salida_mg_L']].mean().reset_index()
    
    # Dashboard interactivo con subplots
    fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=("Promedio de Caudal de Entrada por Planta", "Distribución de DBO de Salida por Planta")
    )

    # Barras (Caudal)
    fig.add_trace(
        go.Bar(x=resumen_planta['planta'], y=resumen_planta['caudal_entrada_m3_d'], name="Caudal Promedio", marker_color='#1f77b4'),
        row=1, col=1
    )

    # Boxplot (Dispersión DBO Salida)
    fig.add_trace(
        go.Box(x=df['planta'], y=df['DBO_salida_mg_L'], name="DBO de Salida", marker_color='#d62728'),
        row=1, col=2
    )

    fig.update_layout(
        title_text="Dashboard Exploratorio: Desempeño Plantas AquaLimpia S.A.",
        height=500,
        showlegend=False
    )
    
    fig.write_html('outputs/dashboard_aqualimpia.html', auto_open=True)
    print("Dashboard generado: 'outputs/dashboard_aqualimpia.html'.")

if __name__ == "__main__":
    crear_directorios()
    dataset_path = 'dataset_set_A_aguas_residuales.xlsx' 
    df_principal = procesar_datos_y_exportar(dataset_path)
    generar_dashboard(df_principal)