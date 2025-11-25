# **Desafio 5 — Arquitetura de Microsserviços com API Gateway**

Este projeto demonstra uma arquitetura moderna baseada em **microsserviços**, onde dois serviços independentes são expostos ao cliente por meio de um **API Gateway** que centraliza e organiza todas as requisições externas.

O objetivo é apresentar, de forma simples e funcional, como um Gateway pode atuar como **único ponto de entrada** para múltiplos serviços internos.

---

# 🚀 **🎯 Objetivo do Desafio**

Implementar uma solução composta por:

* **Microsserviço 1 (Users):** disponibiliza uma lista de usuários.
* **Microsserviço 2 (Orders):** retorna pedidos vinculados aos usuários.
* **API Gateway:** recebe as chamadas externas e repassa para os serviços internos.

Toda a aplicação deve ser executada por meio de **containers Docker**, sendo orquestrada por um arquivo **docker-compose.yml**.

---

# 📂 **Estrutura do Projeto**

```
desafio5/
│── gateway/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app.py
│
│── service-users/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app.py
│
│── service-orders/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app.py
│
└── docker-compose.yml
```

Cada serviço possui seu **Dockerfile** separado e suas próprias dependências.

---

# 🔧 **Como Executar o Projeto**

### 1️⃣ Clonar ou entrar na pasta do desafio

Abra o terminal dentro da pasta `desafio5`.

### 2️⃣ Construir e subir os containers

Execute:

```bash
docker compose up --build
```

Os três serviços serão iniciados automaticamente:

* `users-service` → porta interna 5001
* `orders-service` → porta interna 5002
* `api-gateway` → porta externa 8000

---

# 📡 **Testando os Endpoints**

### ▶ Gateway – Verificar funcionamento

```
GET http://localhost:8000/
```

Retorno esperado:

```json
{
  "message": "API Gateway funcionando! Endpoints: /users e /orders"
}
```

---

### ▶ Endpoint de Usuários via Gateway

```
GET http://localhost:8000/users
```

Exemplo de resposta:

```json
[
  { "id": 1, "name": "Rodrigo", "email": "rodrigo@email.com" },
  { "id": 2, "name": "Maria", "email": "maria@email.com" }
]
```

---

### ▶ Endpoint de Pedidos via Gateway

```
GET http://localhost:8000/orders
```

Resposta esperada:

```json
[
  { "id": 101, "user_id": 1, "product": "Notebook" },
  { "id": 102, "user_id": 2, "product": "Headset" }
]
```

---

# 🧩 **Principais Conceitos Demonstrados**

### ✔ **API Gateway**

Ponto único de entrada que controla e organiza o acesso aos microsserviços.

### ✔ **Microsserviços Independentes**

Cada API possui código, dependências e container isolado.

### ✔ **Comunicação via HTTP Interno**

O Gateway acessa `service-users` e `service-orders` diretamente dentro da rede Docker.

### ✔ **Orquestração com Docker Compose**

Todos os serviços são levantados com apenas um comando.

---

# 🏁 **Conclusão**

Este desafio demonstra, de forma prática e profissional, como estruturar uma arquitetura baseada em microsserviços com um **API Gateway** centralizando o acesso.
É um modelo amplamente utilizado em empresas que trabalham com sistemas escaláveis, distribuídos e de alta disponibilidade.

Se quiser, posso gerar também **prints simulados**, diagramas visuais ou até uma **versão mais avançada** usando Nginx Gateway ou Kong API Gateway.

Quer adicionar mais alguma coisa?
