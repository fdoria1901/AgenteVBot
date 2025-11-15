# Health/__init__.py
import json
import logging
import azure.functions as func

from shared_code.csv_utils import CSV_FILE_PATH

def main(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("Health check /")

    body = {
        "status": "ok",
        "message": "API de TMP_GENIATON_DC_BE funcionando con CSV",
        "csv_path": CSV_FILE_PATH,
    }

    return func.HttpResponse(
        json.dumps(body, ensure_ascii=False),
        status_code=200,
        mimetype="application/json",
    )
