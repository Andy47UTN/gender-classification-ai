import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import filedialog, messagebox
import pandas as pd

def procesar_excel(ruta_archivo):
    try:
        df = pd.read_excel(ruta_archivo, header=2)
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
        resumen = f"""
Abandonó: {cond_counts.get('Abandonó', 0)} alumnos ({porcentajes.get('Abandonó', 0)}%)
Ap. Directa: {cond_counts.get('Ap. Directa', 0)} alumnos ({porcentajes.get('Ap. Directa', 0)}%)
Libre: {cond_counts.get('Libre', 0)} alumnos ({porcentajes.get('Libre', 0)}%)
Regular: {cond_counts.get('Regular', 0)} alumnos ({porcentajes.get('Regular', 0)}%)
Aprobó por Parcial: {len(aprobados_parcial)} alumnos ({porc_aprob_parcial}%)
Aprobó por Recuperatorio: {len(aprobados_recup)} alumnos ({porc_aprob_recup}%)
"""

        labels = [
            "Abandonó",
            "Ap. Directa",
            "Libre",
            "Regular",
            "Aprobó por Parcial",
            "Aprobó por Recuperatorio"
        ]
        cantidades = [
            cond_counts.get("Abandonó", 0),
            cond_counts.get("Ap. Directa", 0),
            cond_counts.get("Libre", 0),
            cond_counts.get("Regular", 0),
            len(aprobados_parcial),
            len(aprobados_recup)
        ]
        plt.figure(figsize=(6,6))
        plt.pie(
            cantidades,
            labels=labels,
            autopct="%1.1f%%",
            startangle=90
        )
        plt.title("Distribución de condiciones de los estudiantes")
        plt.tight_layout()
        plt.show() 
        return resumen

    except Exception as e:
        return f"Error al procesar el archivo: {str(e)}"

def abrir_archivo():
    ruta_archivo = filedialog.askopenfilename(
        title="Seleccioná el archivo Excel",
        filetypes=[("Archivos Excel", "*.xlsx")]
    )
    if ruta_archivo:
        resultado = procesar_excel(ruta_archivo)
        messagebox.showinfo("Resultados", resultado)

ventana = tk.Tk()
ventana.title("Estadísticas Académicas - UTN")
boton_cargar = tk.Button(ventana, text="Cargar Excel y mostrar estadísticas", command=abrir_archivo, font=("Arial", 12), width=40)
boton_cargar.pack(padx=20, pady=40)

ventana.mainloop()
