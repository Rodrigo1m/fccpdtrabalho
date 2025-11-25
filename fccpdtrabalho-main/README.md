# FCCPD — Projeto Completo de Containers, Serviços e Arquiteturas Distribuídas

> 🔥 Conjunto de 5 desafios práticos explorando **Docker**, **orquestração**, **microsserviços**, **API Gateway** e **persistência de dados**.

---

## 📘 Visão Geral do Projeto

Este repositório reúne uma série de desafios criados para demonstrar domínio em:

* Construção de containers individualizados
* Comunicação em redes internas do Docker
* Persistência com volumes
* Orquestração com Docker Compose
* Arquitetura baseada em microsserviços
* API Gateway integrando múltiplos serviços

Cada desafio representa um cenário real encontrado em pipelines de DevOps e desenvolvimento backend moderno.

---

## 🧩 Desafios Desenvolvidos

---

## **🧱 Desafio 1 — Comunicação entre Containers**

Criação de dois serviços isolados que se comunicam através de uma **rede Docker personalizada**:

* **Servidor HTTP (Flask)** exibindo uma página estática.
* **Container monitor** (Python) fazendo requisições periódicas e registrando respostas.

🛠️ Tecnologias:
`Docker`, `Flask`, `Python`, `Docker Network`, `HTTP Requests`

📁 Pasta: `desafio1/`

---

## **🗃️ Desafio 2 — Persistência e Banco de Dados**

Implementação de um ambiente de banco de dados com:

* **PostgreSQL 15** rodando em container
* **Volume persistente** para manter dados mesmo após remoção do container
* Script SQL de inicialização criando tabela e dados reais

🛠️ Tecnologias:
`Docker Compose`, `PostgreSQL`, `Volumes`, `SQL`

📁 Pasta: `desafio2/`

---

## **🔗 Desafio 3 — Orquestração com Compose**

Ambiente com três serviços interoperando:

* **Back-end (Flask)**
* **Banco de Dados (PostgreSQL)**
* **Redis (cache interno)**

A comunicação é gerenciada por uma rede interna do Compose, com dependências explicitadas via `depends_on`.

🛠️ Tecnologias:
`Flask`, `PostgreSQL`, `Redis`, `Docker Compose`

📁 Pasta: `desafio3/`

---

## **⚙️ Desafio 4 — Microsserviços Independentes**

Arquitetura com dois microsserviços separados:

* **Users Service**: retorna dados de usuários em JSON
* **Report Service**: consome o Users Service e monta relatórios dinâmicos

Cada serviço possui seu próprio Dockerfile e executa de forma totalmente isolada.

🛠️ Tecnologias:
`Flask`, `Requests`, `Docker`, `REST`

📁 Pasta: `desafio4/`

---

## **🌐 Desafio 5 — API Gateway Unificando Serviços**

Estrutura completa com 3 containers:

* **Service-Users**
* **Service-Orders**
* **Gateway (ponto único de entrada)**

O Gateway expõe rotas:

```
GET /users
GET /orders
```

Ele orquestra as chamadas, conecta múltiplos serviços e entrega uma abstração simplificada ao cliente.

🛠️ Tecnologias:
`Flask`, `API Gateway`, `HTTP`, `Docker Compose`

📁 Pasta: `desafio5/`

---

## 🚀 Como Rodar Qualquer Desafio

Entre em uma pasta, por exemplo:

```bash
cd desafio5
```

Suba os serviços:

```bash
docker compose up --build -d
```

Verifique containers:

```bash
docker ps
```

Testes via terminal:

```bash
curl http://localhost:8080/users
curl http://localhost:8080/orders
```

Desligar tudo:

```bash
docker compose down
```

---

## 🧱 Estrutura do Repositório

```
FCCPD/
│
├── desafio1/        # Containers em rede
├── desafio2/        # Persistência com PostgreSQL
├── desafio3/        # Compose com múltiplos serviços
├── desafio4/        # Microsserviços independentes
├── desafio5/        # Microsserviços com API Gateway
└── README.md        # Este arquivo
```

---

## ⭐ Conclusão

Este projeto demonstra:

✔ Domínio completo de **Docker básico e avançado**
✔ Construção de microsserviços independentes
✔ Orquestração profissional com Compose
✔ Uso de API Gateway para integrar múltiplos serviços
✔ Boas práticas de organização, documentação e estrutura
