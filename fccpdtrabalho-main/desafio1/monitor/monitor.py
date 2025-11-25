import time
import requests

time.sleep(3)  # Espera o servidor iniciar

while True:
    try:
        print("[MONITOR] Enviando requisição para o servidor...")
        response = requests.get("http://server:8080")
        print("[MONITOR] Resposta:", response.status_code)
        print(response.text[:60] + "...")
    except Exception as e:
        print("[ERRO] Não foi possível conectar:", e)

    print("-" * 40)
    time.sleep(4)
