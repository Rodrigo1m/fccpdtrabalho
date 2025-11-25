# 🧩 Desafio 1 — Containers em Rede (Versão 2 – Original)

# 📌 1. Visão Geral do Projeto

O objetivo é mostrar como dois containers se comunicam entre si usando uma **rede Docker nomeada**.
Nesta solução:

* O container **server** roda um servidor **Nginx** servindo uma página HTML simples.
* O container **monitor** executa um script Python que envia requisições HTTP periódicas ao servidor.
* Ambos estão conectados à mesma rede personalizada chamada `network-projeto1`.
* Os logs demonstram a troca de mensagens entre cliente e servidor.

---

### Componentes usados:

| Container   | Tecnologia            | Porta | Função                         |
| ----------- | --------------------- | ----- | ------------------------------ |
| **server**  | Nginx (HTML estático) | 8080  | Responde às requisições        |
| **monitor** | Python + requests     | —     | Envia HTTP requests periódicos |

---

# 🚀 3. Estrutura de Pastas

```
desafio1-v2/
│
├── monitor/
│   ├── monitor.py
│   └── Dockerfile
│
└── server/
    ├── index.html
    └── Dockerfile
```

---

# 🧩 4. Código-Fonte

### 📁 `server/Dockerfile`

```dockerfile
FROM nginx:alpine

COPY index.html /usr/share/nginx/html/index.html

EXPOSE 8080

CMD ["nginx", "-g", "daemon off;"]
```

---

### 📄 `server/index.html`

```html
<!DOCTYPE html>
<html>
<head>
    <title>Servidor Nginx</title>
</head>
<body>
    <h1>Servidor ativo!</h1>
    <p>Resposta enviada pelo container Nginx na rede interna.</p>
</body>
</html>
```

---

### 📁 `monitor/Dockerfile`

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY monitor.py .

RUN pip install requests

CMD ["python", "monitor.py"]
```

---

### 📄 `monitor/monitor.py`

```python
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
```

---

# 🌐 5. Criando a Rede Docker Personalizada

```bash
docker network create network-projeto1
```

---

# 🏗 6. Construindo as Imagens

### Construir o servidor:

```bash
cd server
docker build -t nginx-custom .
```

### Construir o monitor:

```bash
cd monitor
docker build -t python-monitor .
```

---

# ▶️ 7. Executando os Containers

### Subir o servidor:

```bash
docker run -d --name servidor-web --network network-projeto1 -p 8080:80 nginx-custom
```

### Subir o monitor:

```bash
docker run -d --name monitor-cliente --network network-projeto1 python-monitor
```

---

# 📡 8. Testar Comunicação

### 1️⃣ Acesse o servidor no navegador:

[http://localhost:8080](http://localhost:8080)

### 2️⃣ Veja os logs da troca de mensagens:

```bash
docker logs -f monitor-cliente
```

Exemplo:

```
[MONITOR] Enviando requisição para o servidor...
[MONITOR] Resposta: 200
<html><head><title>Servidor Nginx</titl...
----------------------------------------
```

---
