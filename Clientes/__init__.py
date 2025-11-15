# Clientes/__init__.py
import json
import logging
import azure.functions as func

from shared_code.csv_utils import (
    normalize_cu,
    cargar_clientes_desde_csv,
)

def main(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("Procesando petición POST /clientes")

    # Leer body JSON
    try:
        body = req.get_json()
    except ValueError:
        return func.HttpResponse(
            json.dumps({"detail": "Cuerpo JSON inválido."}, ensure_ascii=False),
            status_code=400,
            mimetype="application/json",
        )

    cu_clientes = body.get("cu_clientes")

    if not isinstance(cu_clientes, list) or len(cu_clientes) == 0:
        return func.HttpResponse(
            json.dumps(
                {"detail": "La lista 'cu_clientes' no puede estar vacía."},
                ensure_ascii=False,
            ),
            status_code=400,
            mimetype="application/json",
        )

    try:
        registros = cargar_clientes_desde_csv()
        cu_buscados_normalizados = {normalize_cu(str(cu)) for cu in cu_clientes}

        data = []
        for fila in registros:
            valor_cu_archivo = normalize_cu(str(fila.get("CU", "")))
            if valor_cu_archivo in cu_buscados_normalizados:
                data.append(fila)

        respuesta = {"cantidad": len(data), "data": data}

        return func.HttpResponse(
            json.dumps(respuesta, ensure_ascii=False),
            status_code=200,
            mimetype="application/json",
        )

    except FileNotFoundError as e:
        return func.HttpResponse(
            json.dumps({"detail": str(e)}, ensure_ascii=False),
            status_code=500,
            mimetype="application/json",
        )
    except Exception as e:
        return func.HttpResponse(
            json.dumps(
                {"detail": f"Error al leer el archivo CSV: {str(e)}"},
                ensure_ascii=False,
            ),
            status_code=500,
            mimetype="application/json",
        )
