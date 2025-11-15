import requests

API_URL = "http://127.0.0.1:8000/clientes"

def consultar_cu(lista_cu):
    payload = {
        "cu_clientes": lista_cu  # ["123", "456", ...]
    }

    response = requests.post(API_URL, json=payload)
    response.raise_for_status()  # Lanza error si no es 200

    data = response.json()
    return data  # aquí viene {"cantidad": X, "data": [...]}

# Ejemplo de uso:
if __name__ == "__main__":
    resultado = consultar_cu(["0000242348", "99999999"])
    print("Cantidad de registros:", resultado["cantidad"])
    for fila in resultado["data"]:
        print(fila)
