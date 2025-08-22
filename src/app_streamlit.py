import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Estadísticas Académicas UTN", layout="centered")

st.title("📊 Estadísticas Académicas UTN-FRGP")
st.write("Subí tu archivo Excel y visualizá las estadísticas y el gráfico de condiciones.")

uploaded_file = st.file_uploader("Seleccioná el archivo Excel (.xlsx)", type="xlsx")

if uploaded_file is not None:
    df = pd.read_excel(uploaded_file, header=2)
    df = df.drop(index=0).reset_index(drop=True)
    df.columns = [
        "Legajo", "Alumno", "P1", "P2", "P3", "R1", "R2", "R3", "Final", "Asist.", "Puede Prom.", "Cond."
    ]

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

    df["Género"] = df["Alumno"].apply(inferir_genero)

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

    st.subheader("Resumen Estadístico")
    st.markdown(f"""
    - **Abandonó:** {cond_counts.get('Abandonó', 0)} alumnos ({porcentajes.get('Abandonó', 0)}%)
    - **Ap. Directa:** {cond_counts.get('Ap. Directa', 0)} alumnos ({porcentajes.get('Ap. Directa', 0)}%)
    - **Libre:** {cond_counts.get('Libre', 0)} alumnos ({porcentajes.get('Libre', 0)}%)
    - **Regular:** {cond_counts.get('Regular', 0)} alumnos ({porcentajes.get('Regular', 0)}%)
    - **Aprobó por Parcial:** {len(aprobados_parcial)} alumnos ({porc_aprob_parcial}%)
    - **Aprobó por Recuperatorio:** {len(aprobados_recup)} alumnos ({porc_aprob_recup}%)
    """)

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
    fig, ax = plt.subplots()
    ax.pie(cantidades, labels=labels, autopct="%1.1f%%", startangle=90)
    ax.set_title("Distribución de condiciones de los estudiantes")
    st.pyplot(fig)

    st.subheader("Estadísticas por Género")
    for genero in ["Femenino", "Masculino"]:
        df_genero = df[df["Género"] == genero]
        total_gen = len(df_genero)
        if total_gen == 0:
            continue
        cond_counts_gen = df_genero["Cond."].value_counts()
        porcentajes_gen = (cond_counts_gen / total_gen) * 100
        porcentajes_gen = porcentajes_gen.round(2)
        aprobados_parcial_gen = df_genero[(df_genero[["P1", "P2", "P3"]].max(axis=1) >= 8)]
        aprobados_recup_gen = df_genero[
            (df_genero[["P1", "P2", "P3"]].max(axis=1) < 8) & (df_genero[["R1", "R2", "R3"]].max(axis=1) >= 8)
        ]
        porc_aprob_parcial_gen = round((len(aprobados_parcial_gen) / total_gen) * 100, 2)
        porc_aprob_recup_gen = round((len(aprobados_recup_gen) / total_gen) * 100, 2)
        st.markdown(f"**{genero}:**")
        st.markdown(f"""
        - **Abandonó:** {cond_counts_gen.get('Abandonó', 0)} alumnos ({porcentajes_gen.get('Abandonó', 0)}%)
        - **Ap. Directa:** {cond_counts_gen.get('Ap. Directa', 0)} alumnos ({porcentajes_gen.get('Ap. Directa', 0)}%)
        - **Libre:** {cond_counts_gen.get('Libre', 0)} alumnos ({porcentajes_gen.get('Libre', 0)}%)
        - **Regular:** {cond_counts_gen.get('Regular', 0)} alumnos ({porcentajes_gen.get('Regular', 0)}%)
        - **Aprobó por Parcial:** {len(aprobados_parcial_gen)} alumnos ({porc_aprob_parcial_gen}%)
        - **Aprobó por Recuperatorio:** {len(aprobados_recup_gen)} alumnos ({porc_aprob_recup_gen}%)
        """)
