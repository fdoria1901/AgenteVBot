# Cliente/__init__.py
import json
import logging
import azure.functions as func

from shared_code.csv_utils import (
    normalize_cu,
    cargar_clientes_desde_csv,
)

def main(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("Procesando petición POST /cliente")

    try:
        body = req.get_json()
    except ValueError:
        return func.HttpResponse(
            json.dumps({"detail": "Cuerpo JSON inválido."}, ensure_ascii=False),
            status_code=400,
            mimetype="application/json",
        )

    cu_cliente = body.get("cu_cliente")
    if not cu_cliente:
        return func.HttpResponse(
            json.dumps(
                {"detail": "El campo 'cu_cliente' es obligatorio."},
                ensure_ascii=False,
            ),
            status_code=400,
            mimetype="application/json",
        )

    try:
        registros = cargar_clientes_desde_csv()
        cu_normalizado = normalize_cu(str(cu_cliente))

        for fila in registros:
            if normalize_cu(str(fila.get("CU", ""))) == cu_normalizado:
                return func.HttpResponse(
                    json.dumps(fila, ensure_ascii=False),
                    status_code=200,
                    mimetype="application/json",
                )

        return func.HttpResponse(
            json.dumps({"detail": "Cliente no encontrado"}, ensure_ascii=False),
            status_code=404,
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
