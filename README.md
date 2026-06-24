# Santander Dev Week - Pipeline de ETL com FastAPI 🚀

Este projeto é uma API de ETL (Extract, Transform, Load) desenvolvida em Python utilizando o framework **FastAPI**. Ele foi construído para simular e solucionar o desafio de negócios da Santander Dev Week da DIO, contornando a indisponibilidade da API original através de dados simulados (*mock*).

## 🛠️ Tecnologias Utilizadas
* **Python 3**
* **FastAPI** & **Uvicorn** (Para a criação e gerenciamento do servidor da API)
* **Pandas** (Para manipulação e estruturação de dados)
* **JSON** (Para persistência da carga de dados)

## 📐 Como o Pipeline Funciona (ETL)
1. **Extract (Extração):** A API simula a coleta de dados de clientes do banco com base em uma lista de IDs.
2. **Transform (Transformação):** Utiliza lógica em Python para gerar e injetar mensagens de marketing personalizadas focadas em investimentos (CDB) para cada cliente.
3. **Load (Carga):** Descarrega e salva os dados enriquecidos e estruturados em um arquivo físico chamado `usuarios_com_marketing.json`.

## 🚀 Como Rodar o Projeto

1. Instale as dependências necessárias:
   ```bash
   pip install fastapi uvicorn pandas