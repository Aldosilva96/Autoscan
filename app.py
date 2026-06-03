import tkinter as tk
from tkinter import scrolledtext, messagebox
import obd
import time

# Diccionario para almacenar las definiciones de los códigos de falla
DTC_DEFINITIONS = {}

# Cargar las definiciones desde el archivo dtc_definitions.py
try:
    with open("dtc_definitions.py", "r", encoding="utf-8") as f:
        exec(f.read(), globals())
except FileNotFoundError:
    messagebox.showerror("Error", "No se encontró el archivo 'dtc_definitions.py'. Asegúrate de que esté en la misma carpeta que 'app.py'.")
    exit()

def get_dtc_info(dtc_code):
    """
    Busca la información de un código de falla (DTC) y la devuelve en un formato legible.
    """
    info = DTC_DEFINITIONS.get(dtc_code)
    if info:
        return (
            f"Código: {dtc_code}\n"
            f"Explicación: {info["explanation"]}\n"
            f"Causas: {", ".join(info["causes"])}\n"
            f"Gravedad: {info["severity"]}\n"
            f"Recomendación: {info["recommendation"]}\n"
        )
    else:
        return f"Código: {dtc_code}\nExplicación: Código desconocido. No tengo información detallada para este código.\nGravedad: Desconocida\nRecomendación: Consultá el manual de tu auto o un mecánico de confianza.\n"

def perform_real_scan():
    connection_log = ""
    dtc_codes = []
    baudrates = [38400, 9600] # Velocidades de baudios a probar
    retries = 3 # Número de intentos de conexión

    for baudrate in baudrates:
        for attempt in range(retries):
            connection_log += f"\nIntentando conectar al adaptador ELM327 en COM4 a {baudrate} bps (Intento {attempt + 1}/{retries})...\n"
            try:
                # Forzar la conexión al puerto COM4 con el baudrate actual, fast=False y un timeout más largo
                connection = obd.OBD("COM4", baudrate=baudrate, fast=False, timeout=30)

                if connection.is_connected():
                    connection_log += f"Conexión exitosa al puerto COM4 a {baudrate} bps. Estado: {connection.status()}\n"
                    time.sleep(2) # Esperar un poco para que la conexión se estabilice

                    # Leer los códigos de falla (DTCs)
                    command = obd.commands.GET_DTC
                    if connection.supports(command):
                        response = connection.query(command)
                        if response.is_null():
                            connection_log += "No se encontraron códigos de falla (DTCs) almacenados en el vehículo.\n"
                        else:
                            # Los DTCs vienen en tuplas (código, descripción). Solo queremos el código.
                            dtc_codes = [dtc[0] for dtc in response.value]
                            connection_log += f"Se encontraron {len(dtc_codes)} códigos de falla.\n"
                    else:
                        connection_log += "El comando GET_DTC no es soportado por el vehículo o el adaptador.\n"
                    
                    connection.close()
                    return dtc_codes, connection_log
                else:
                    connection_log += f"Fallo en la conexión al puerto COM4 a {baudrate} bps. Estado: {connection.status()}\n"

            except Exception as e:
                connection_log += f"Error durante el intento de conexión a {baudrate} bps: {type(e).__name__}: {e}\n"
            
            time.sleep(1) # Pequeña pausa antes de reintentar o cambiar de baudrate

    connection_log += "\nNo se pudo establecer conexión con el adaptador ELM327 después de varios intentos con diferentes baudrates y reintentos. Por favor, verifica el adaptador, el emparejamiento Bluetooth, el encendido del vehículo y si COM4 es el puerto correcto.\n"
    return [], connection_log

class AutoScanApp:
    def __init__(self, root):
        self.root = root
        self.root.title("AutoScan Simple")
        self.root.geometry("800x600")

        self.create_widgets()

    def create_widgets(self):
        # Título de la aplicación
        title_label = tk.Label(self.root, text="AutoScan Simple", font=("Arial", 24, "bold"))
        title_label.pack(pady=20)

        # Botón "Escanear auto"
        scan_button = tk.Button(self.root, text="Escanear Auto", command=self.perform_scan, font=("Arial", 18), bg="#4CAF50", fg="white", padx=20, pady=10)
        scan_button.pack(pady=20)

        # Área para mostrar los resultados
        self.results_text = scrolledtext.ScrolledText(self.root, wrap=tk.WORD, width=90, height=20, font=("Arial", 12))
        self.results_text.pack(pady=20)
        self.results_text.insert(tk.END, "Presiona 'Escanear Auto' para buscar códigos de falla.\n")
        self.results_text.config(state=tk.DISABLED) # Hacer el área de texto solo lectura

    def perform_scan(self):
        self.results_text.config(state=tk.NORMAL) # Habilitar para editar
        self.results_text.delete(1.0, tk.END) # Limpiar resultados anteriores
        self.results_text.insert(tk.END, "Escaneando el vehículo...\n\n")

        dtc_codes, connection_log = perform_real_scan()
        self.results_text.insert(tk.END, connection_log + "\n")

        if dtc_codes:
            self.results_text.insert(tk.END, "--- Códigos de Falla Encontrados ---\n")
            for code in dtc_codes:
                info = get_dtc_info(code.upper())
                self.results_text.insert(tk.END, f"\n{info}")
            self.results_text.insert(tk.END, "----------------------------------\n")
        else:
            self.results_text.insert(tk.END, "No se encontraron códigos de falla.\n")

        self.results_text.config(state=tk.DISABLED) # Volver a deshabilitar

if __name__ == "__main__":
    root = tk.Tk()
    app = AutoScanApp(root)
    root.mainloop()
