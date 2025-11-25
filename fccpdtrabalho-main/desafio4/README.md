# 🧩 Desafio 4 — Microsserviços Independentes (HTTP)

## 📌 Visão Geral

Este desafio consiste em criar **dois microsserviços independentes**, cada um com seu próprio Dockerfile, que se comunicam entre si via **requisições HTTP**.
O objetivo é demonstrar uma arquitetura desacoplada onde cada serviço possui sua própria responsabilidade, mas ainda assim coopera para entregar um resultado final.

---

## 🏗 Arquitetura da Solução

A solução contém **dois microsserviços**:

### **1️⃣ Microsserviço A — Users Service**

Responsável por fornecer dados de usuários.

* Endpoint principal:
  **GET /users** → retorna uma lista JSON contendo nome, email e data de criação.

### **2️⃣ Microsserviço B — Processor Service**

Consome o serviço A e processa suas informações.

* Endpoint principal:
  **GET /processed-users** → retorna frases como:
  `"Usuário João ativo desde 2022-01-01"`

### 📡 Comunicação

* Serviço B faz requisições HTTP ao serviço A utilizando o endereço interno do Docker Compose:
  `http://service-a:5001/users`

### 🐳 Containers

Cada microsserviço possui:

* Dockerfile próprio
* Dependências isoladas
* Execução independente

O docker-compose cria uma rede interna, permitindo comunicação direta entre os serviços.

---

## 📂 Estrutura de Pastas

```
desafio4/
│── service-a/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
│
│── service-b/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
│
└── docker-compose.yml
```

---

## ▶️ Como Executar

### 1. Subir toda a aplicação

```bash
docker compose up --build
```

### 2. Testar os endpoints

#### Microsserviço A:

```
GET http://localhost:5001/users
```

#### Microsserviço B:

```
GET http://localhost:5002/processed-users
```

---

## 📌 Endpoints Detalhados

### **🔵 Microsserviço A**

| Método | Rota     | Descrição                       |
| ------ | -------- | ------------------------------- |
| GET    | `/users` | Retorna lista JSON de usuários. |

**Exemplo de resposta:**

```json
[
  {
    "id": 1,
    "nome": "Rodrigo",
    "email": "Rodrigo@email.com",
    "desde": "2022-01-01"
  }
]
```

---

### **🟢 Microsserviço B**

| Método | Rota               | Descrição                                    |
| ------ | ------------------ | -------------------------------------------- |
| GET    | `/processed-users` | Retorna frases geradas a partir do serviço A |

**Exemplo de resposta:**

```json
[
  "Usuário Rodrigo ativo desde 2022-01-01"
]
```

---

## 🧪 Testes de Funcionamento

1. Acessar o endpoint do Serviço A → dados retornam corretamente
2. Serviço B consome esses dados via HTTP
3. Processamento e resposta final ocorrem sem falhas
4. Containers isolados, comunicando-se apenas pela rede interna

---
