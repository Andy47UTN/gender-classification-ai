from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.filechooser import FileChooserIconView
from kivy.uix.popup import Popup
import pandas as pd
import matplotlib.pyplot as plt


class MainApp(App):
    def build(self):
        self.layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
        self.filechooser = FileChooserIconView(filters=['*.xlsx'])
        self.layout.add_widget(self.filechooser)
        self.button = Button(text="Procesar Excel y mostrar estadísticas", size_hint=(1, 0.2), font_size=18)
        self.button.bind(on_press=self.procesar_excel)
        self.layout.add_widget(self.button)
        return self.layout

    def procesar_excel(self, instance):
        archivos = self.filechooser.selection
        if not archivos:
            popup = Popup(title="Error", content=Label(text="Seleccioná un archivo .xlsx"), size_hint=(0.6, 0.3))
            popup.open()
            return
        archivo = archivos[0]
        try:
            df = pd.read_excel(archivo, header=2)
            df = df.drop(index=0).reset_index(drop=True)
            df.columns = [
                "Legajo", "Alumno", "P1", "P2", "P3", "R1", "R2", "R3", "Final", "Asist.", "Puede Prom.", "Cond."
            ]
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
            plt.pie(cantidades, labels=labels, autopct="%1.1f%%", startangle=90)
            plt.title("Distribución de condiciones de los estudiantes")
            plt.tight_layout()
            plt.savefig("grafico_estadisticas.png")
            plt.close()

            resumen = (
                f"Abandonó: {cond_counts.get('Abandonó', 0)} alumnos ({porcentajes.get('Abandonó', 0)}%)\n"
                f"Ap. Directa: {cond_counts.get('Ap. Directa', 0)} alumnos ({porcentajes.get('Ap. Directa', 0)}%)\n"
                f"Libre: {cond_counts.get('Libre', 0)} alumnos ({porcentajes.get('Libre', 0)}%)\n"
                f"Regular: {cond_counts.get('Regular', 0)} alumno ({porcentajes.get('Regular', 0)}%)\n"
                f"Aprobó por Parcial: {len(aprobados_parcial)} alumnos ({porc_aprob_parcial}%)\n"
                f"Aprobó por Recuperatorio: {len(aprobados_recup)} alumnos ({porc_aprob_recup}%)"
            )
            popup = Popup(title="Resumen Estadístico", content=Label(text=resumen), size_hint=(0.8, 0.6))
            popup.open()
        except Exception as e:
            popup = Popup(title="Error", content=Label(text=f"Error al procesar el archivo:\n{str(e)}"), size_hint=(0.7, 0.4))
            popup.open()

if __name__ == "__main__":
    MainApp().run()
