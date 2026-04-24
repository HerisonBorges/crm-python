# CRM Python (CLI)

Sistema simples de CRM desenvolvido em Python com arquitetura em camadas e banco de dados SQLite.

## 🚀 Funcionalidades

- Cadastrar cliente
- Listar clientes
- Atualizar status (pipeline de vendas)
- Excluir cliente
- Buscar cliente por nome
- Filtrar clientes por status
- Persistência com SQLite

## 🧠 Estrutura do Projeto

- models → estrutura de dados (Cliente)
- repositories → acesso ao banco (SQLite)
- services → regras de negócio
- main.py → interface no terminal

## 🗄️ Banco de Dados

SQLite com tabela:

clientes (id, nome, telefone, status)

## ▶️ Como rodar

```bash
python main.py