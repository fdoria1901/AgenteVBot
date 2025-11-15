from typing import List
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import csv
import os

# ---------------------------
# CONFIGURACIÓN DE LA APLICACIÓN
# ---------------------------
app = FastAPI(
    title="API Consulta TMP_GENIATON_DC_BE (CSV)",
    description="API para consultar clientes en un archivo CSV",
    version="1.1.0",
)

# ---------------------------
# MODELOS DE ENTRADA
# ---------------------------
class ClientesRequest(BaseModel):
    cu_clientes: List[str]

class ClienteRequest(BaseModel):
    cu_cliente: str

# ---------------------------
# CONFIGURACIÓN ARCHIVO CSV
# ---------------------------
CSV_FILE_PATH = os.getenv("CSV_FILE_PATH", "INPUT_GENIATON.csv")

# ---------------------------
# FUNCIONES AUXILIARES
# ---------------------------
def normalize_cu(cu: str) -> str:
    """
    Normaliza el CU para poder comparar valores como:
    '0000242348' y '242348' -> ambos se vuelven '242348'.
    """
    cu = (cu or "").strip()
    if cu == "":
        return ""
    return cu.lstrip("0") or "0"

def cargar_clientes_desde_csv():
    """
    Carga todos los registros desde el archivo CSV y
    los devuelve como una lista de diccionarios.
    Se asume que el archivo tiene cabecera y una columna 'CU'.
    """
    if not os.path.exists(CSV_FILE_PATH):
        raise FileNotFoundError(f"Archivo CSV no encontrado: {CSV_FILE_PATH}")

    with open(CSV_FILE_PATH, mode="r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, delimiter=';')
        return list(reader)

# ---------------------------
# ENDPOINT PARA LISTA DE CU
# ---------------------------
@app.post("/clientes", summary="Consultar clientes por lista de CU")
def obtener_clientes(request: ClientesRequest):
    if not request.cu_clientes:
        raise HTTPException(status_code=400, detail="La lista 'cu_clientes' no puede estar vacía.")

    try:
        registros = cargar_clientes_desde_csv()
        cu_buscados_normalizados = {normalize_cu(cu) for cu in request.cu_clientes}

        data = []
        for fila in registros:
            valor_cu_archivo = normalize_cu(str(fila.get("CU", "")))
            if valor_cu_archivo in cu_buscados_normalizados:
                data.append(fila)

        return {"cantidad": len(data), "data": data}

    except FileNotFoundError as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al leer el archivo CSV: {str(e)}")

# ---------------------------
# ENDPOINT PARA UN SOLO CU
# ---------------------------
@app.post("/cliente", summary="Consultar cliente por CU")
def obtener_cliente(request: ClienteRequest):
    try:
        registros = cargar_clientes_desde_csv()
        cu_normalizado = normalize_cu(request.cu_cliente)

        for fila in registros:
            if normalize_cu(str(fila.get("CU", ""))) == cu_normalizado:
                return fila

        raise HTTPException(status_code=404, detail="Cliente no encontrado")

    except FileNotFoundError as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al leer el archivo CSV: {str(e)}")

# ---------------------------
# ENDPOINT DE PRUEBA
# ---------------------------
@app.get("/", summary="Health check")
def read_root():
    return {
        "status": "ok",
        "message": "API de TMP_GENIATON_DC_BE funcionando con CSV",
        "csv_path": CSV_FILE_PATH
    }