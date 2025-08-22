from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.filechooser import FileChooserIconView
from kivy.uix.popup import Popup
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

class MainApp(App):
    def build(self):
        self.layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
        self.filechooser = FileChooserIconView(filters=['*.xlsx'])
        self.layout.add_widget(self.filechooser)
        self.button = Button(text="Procesar Excel y mostrar estadísticas por género", size_hint=(1, 0.2), font_size=18)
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
            popup = Popup(title="Resumen Estadístico por Género", content=Label(text=resumen), size_hint=(0.8, 0.8))
            popup.open()
        except Exception as e:
            popup = Popup(title="Error", content=Label(text=f"Error al procesar el archivo:\n{str(e)}"), size_hint=(0.7, 0.4))
            popup.open()

if __name__ == "__main__":
    MainApp().run()
