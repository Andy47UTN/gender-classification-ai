import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("estadisticas_resumen.xlsx", index_col=0)

categorias = ["Abandonó", "Ap. Directa", "Libre", "Regular", "Aprobó por Parcial", "Aprobó por Recuperatorio"]
df_graf = df.loc[categorias]

plt.figure(figsize=(8, 6))
plt.pie(df_graf["Cantidad"], labels=df_graf.index, autopct='%1.1f%%', startangle=90, counterclock=False)
plt.title("Distribución de condiciones de los estudiantes")
plt.tight_layout()
plt.savefig("estadisticas_grafico.png")
plt.show()
