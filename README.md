# Serviço de Consulta Técnica: Boas Práticas Python

## Visão Geral do Projeto
Este projeto implementa um microserviço backend em Python usando o framework FastAPI. O objetivo é fornecer uma API REST simples e rápida para consultas sobre boas práticas e padrões de código Python

A aplicação atua como um endpoint de consulta, processando perguntas enviadas via JSON e retornando respostas técnicas detalhadas.

---

## 🚀 Arquitetura e Tecnologias

O serviço é construído sobre uma arquitetura moderna e assíncrona, garantindo alto desempenho e facilidade de manutenção.

Backend Principal: Python 3.10+
Framework Web: FastAPI (para definir as rotas e documentação)
Servidor: Uvicorn (servidor ASGI de alto desempenho)
Comunicação Externa: Integração via SDK com um Serviço de Processamento de Linguagem (para análise e geração de respostas técnicas).
Estrutura de Dados: Pydantic (para garantir a validação rigorosa dos dados de entrada e saída, conforme o padrão JSON).

---

## Configuração e Instalação

Siga os passos abaixo para configurar e rodar o microserviço em seu ambiente local.

### 1. Preparação do Ambiente

Crie e ative um ambiente virtual para isolar as dependências:

```bash
python -m venv venv
source venv/bin/activate    # Linux

.\venv\Scripts\activate     # Windows