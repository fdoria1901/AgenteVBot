# shared_code/csv_utils.py
from typing import List, Dict
import csv
import os

def normalize_cu(cu: str) -> str:
    """
    Normaliza el CU para comparar valores como: '0000242348' y '242348'.
    Ambos se vuelven '242348'.
    """
    cu = (cu or "").strip()
    if cu == "":
        return ""
    return cu.lstrip("0") or "0"


# Ruta base del proyecto (donde está host.json)
BASE_DIR = os.path.dirname(os.path.dirname(__file__))

# Si no se define CSV_FILE_PATH en las variables de aplicación,
# usará INPUT_GENIATON.csv en la raíz del proyecto.
CSV_FILE_PATH = os.getenv(
    "CSV_FILE_PATH",
    os.path.join(BASE_DIR, "INPUT_GENIATON.csv")
)

def cargar_clientes_desde_csv() -> list[Dict]:
    """
    Carga todos los registros desde el archivo CSV y los devuelve como una lista de diccionarios.
    Se asume que el archivo tiene cabecera y una columna 'CU'.
    """
    if not os.path.exists(CSV_FILE_PATH):
        raise FileNotFoundError(f"Archivo CSV no encontrado: {CSV_FILE_PATH}")

    with open(CSV_FILE_PATH, mode="r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, delimiter=';')
        return list(reader)
