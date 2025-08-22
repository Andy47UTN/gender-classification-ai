import pandas as pd
import sys

def calcular_estadisticas(file_path):
    
    df = pd.read_excel(file_path, header=2)
    df = df.drop(index=0).reset_index(drop=True)
    df.columns = [
        "Legajo", "Alumno", "P1", "P2", "P3", "R1", "R2", "R3", "Final", "Asist.", "Puede Prom.", "Cond."
    ]

    for col in ["P1", "P2", "P3", "R1", "R2", "R3"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    total_alumnos = len(df)
   
    cond_counts = df["Cond."].value_counts()
    porcentajes = (cond_counts / total_alumnos) * 100
    porcentajes = porcentajes.round(2)

 
    aprobados_parcial = df[(df[["P1", "P2", "P3"]].max(axis=1) >= 8)]
   
    aprobados_recup = df[
        (df[["P1", "P2", "P3"]].max(axis=1) < 8) &
        (df[["R1", "R2", "R3"]].max(axis=1) >= 8)
    ]
    porc_aprob_parcial = round((len(aprobados_parcial) / total_alumnos) * 100, 2)
    porc_aprob_recup = round((len(aprobados_recup) / total_alumnos) * 100, 2)

   
    print("\nResumen estadístico:\n")
    for key in cond_counts.index:
        print(f"{key}: {cond_counts[key]} alumnos ({porcentajes[key]}%)")
    print(f"Aprobó por Parcial: {len(aprobados_parcial)} alumnos ({porc_aprob_parcial}%)")
    print(f"Aprobó por Recuperatorio: {len(aprobados_recup)} alumnos ({porc_aprob_recup}%)")

   
    resumen = {
        "Cantidad": [
            cond_counts.get("Abandonó", 0),
            cond_counts.get("Ap. Directa", 0),
            cond_counts.get("Libre", 0),
            cond_counts.get("Regular", 0),
            len(aprobados_parcial),
            len(aprobados_recup)
        ],
        "Porcentaje (%)": [
            porcentajes.get("Abandonó", 0),
            porcentajes.get("Ap. Directa", 0),
            porcentajes.get("Libre", 0),
            porcentajes.get("Regular", 0),
            porc_aprob_parcial,
            porc_aprob_recup
        ]
    }
    etiquetas = [
        "Abandonó",
        "Ap. Directa",
        "Libre",
        "Regular",
        "Aprobó por Parcial",
        "Aprobó por Recuperatorio"
    ]
    df_resumen = pd.DataFrame(resumen, index=etiquetas)
    print("\nTabla resumen:")
    print(df_resumen)
   
    df_resumen.to_excel("estadisticas_resumen.xlsx")
    print("\nLa tabla resumen fue guardada como 'estadisticas_resumen.xlsx'.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python estadisticas_curso.py archivo.xlsx")
    else:
        calcular_estadisticas(sys.argv[1])
