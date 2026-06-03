import json

# Diccionario para almacenar las definiciones de los códigos de falla
DTC_DEFINITIONS = {}

# Cargar las definiciones desde el archivo dtc_definitions.py
try:
    with open('c:/Users/Aldo/AutoScan Simple/dtc_definitions.py', 'r', encoding='utf-8') as f:
        exec(f.read(), globals())
except FileNotFoundError:
    print("Error: No se encontró el archivo 'dtc_definitions.py'. Asegúrate de que esté en la misma carpeta que 'main.py'.")
    exit()

def get_dtc_info(dtc_code):
    """
    Busca la información de un código de falla (DTC) y la devuelve en un formato legible.
    """
    info = DTC_DEFINITIONS.get(dtc_code)
    if info:
        return (
            f"Código de Falla: {dtc_code}\n"
            f"Explicación: {info['explanation']}\n"
            f"Posibles Causas: {', '.join(info['causes'])}\n"
            f"Gravedad: {info['severity']}\n"
            f"Recomendación: {info['recommendation']}\n"
        )
    else:
        return f"Código de Falla: {dtc_code}\nExplicación: Código desconocido. No tengo información detallada para este código.\nGravedad: Desconocida\nRecomendación: Consultá el manual de tu auto o un mecánico de confianza.\n"

def simulate_dtc_reading(dtc_code):
    """
    Simula la lectura de un código de falla y muestra su explicación.
    """
    print(f"--- Simulando lectura de código de falla ---")
    print(get_dtc_info(dtc_code))
    print(f"------------------------------------------")

if __name__ == "__main__":
    # Aquí puedes cambiar el código para simular diferentes fallas
    # Para probar todos los códigos definidos
    for dtc_code in DTC_DEFINITIONS.keys():
        simulate_dtc_reading(dtc_code)
        print("\n" * 2) # Para una mejor separación visual entre códigos

    # También puedes probar un código desconocido, si quieres
    # simulate_dtc_reading("P1234")
