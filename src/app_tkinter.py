import tkinter as tk
from tkinter import filedialog, messagebox
import pandas as pd

def inferir_genero(cadena):
    partes = cadena.split(',')
    if len(partes) < 2:
        return "No determinado"
    nombres = partes[1].strip()
    primer_nombre = nombres.split()[0].capitalize()
    if primer_nombre[-1:] == "a":
        return "Femenino"
    elif primer_nombre[-1:] in ["o", "l", "s"] or primer_nombre in ["Joel", "Tomas", "Nicolas", "Lucas", "David", "Ismael"]:
        return "Masculino"
    else:
        return "No determinado"

def procesar_excel(ruta_archivo):
    df = pd.read_excel(ruta_archivo, header=2)
    df = df.drop(index=0).reset_index(drop=True)
    df.columns = ["Legajo", "Alumno", "P1", "P2", "P3", "R1", "R2", "R3", "Final", "Asist.", "Puede Prom.", "Cond."]
    df["Género"] = df["Alumno"].apply(inferir_genero)

    resumen = ""
    for genero in ["Femenino", "Masculino", "No determinado"]:
        df_gen = df[df["Género"] == genero]
        total_gen = len(df_gen)
        if total_gen == 0:
            continue
        cond_counts = df_gen["Cond."].value_counts()
        porcentajes = (cond_counts / total_gen) * 100
        porcentajes = porcentajes.round(2)
        resumen += f"\n{genero}:\n"
        for cond in cond_counts.index:
            resumen += f"  {cond}: {cond_counts[cond]} alumnos ({porcentajes[cond]}%)\n"
    return resumen

def abrir_archivo():
    ruta_archivo = filedialog.askopenfilename(
        title="Seleccioná el archivo Excel",
        filetypes=[("Archivos Excel", "*.xlsx")]
    )
    if ruta_archivo:
        resultado = procesar_excel(ruta_archivo)
        messagebox.showinfo("Resultados por Género", resultado)

ventana = tk.Tk()
ventana.title("Estadísticas Académicas UTN - Por Género")
boton_cargar = tk.Button(ventana, text="Cargar Excel y mostrar estadísticas por género", command=abrir_archivo, font=("Arial", 12), width=45)
boton_cargar.pack(padx=20, pady=40)
ventana.mainloop()
