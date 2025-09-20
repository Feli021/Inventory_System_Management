# Inventory Management System (Sem Banco de Dados)

## Descrição do Projeto

Este projeto foi criado para praticar conceitos de POO. É um sistema de gerenciamento de inventário simples, desenvolvido em Python, sem uso de banco de dados.  
Ele permite cadastrar produtos, associar fornecedores, processar pedidos e consultar o estoque atual.  
O sistema utiliza **programação orientada a objetos (POO)**, incluindo classes para Produtos, Fornecedores e Pedidos, além de herança para diferentes tipos de produtos (Eletrônicos, Roupas, Material Escolar).

---

## Funcionalidades

- Adicionar produtos ao inventário
- Adicionar fornecedores
- Associar produtos a fornecedores
- Consultar quantidade em estoque
- Processar pedidos e atualizar estoque
- Listar inventário completo

---

## Estrutura do Projeto
inventory-management/
│
├─ inventory/
│ ├─ init.py
│ ├─ product.py
│ ├─ order.py
│ ├─ inventory_system.py
│ ├─ eletronic.py
│ ├─ clothes.py
│ ├─ school_supplies.py
│ └─ supplier.py
│
├─ tests/
│ ├─ test_inventory.py
│ └─ test_product.py
│
└─ main.py

- `inventory/` – Contém todas as classes do sistema.
- `main.py` – Script principal para rodar o sistema e testar funcionalidades.

---

## Requisitos

- Python 3.8 ou superior
- (Opcional) Ambiente virtual para isolamento do projeto

---

## Como Rodar

1. Clone este repositório:

```bash
git clone <URL_DO_SEU_REPOSITORIO>
cd inventory-management
```
2. (Opcional) Crie e ative um ambiente virtual:
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/Mac
source .venv/bin/activate



3. Execute o sistema:
python main.py

## Exemplo de Saída
Após rodar main.py, você verá algo como:

Order successful: 1 x Iphone 12
Order successful: 2 x Blusa NBA
Blusa NBA, 300 reais, (3 in stock), size: M, color: Azul
Iphone 12, 3000 reais, (2 in stock), Warranty: 1 year(s)
Caderno, 50 reais, (10 in stock)
Iphone 12 em estoque: 2
Blusa NBA em estoque: 3

## Observações
Este projeto não utiliza banco de dados; os dados existem apenas em memória enquanto o programa roda.

Ideal para demonstração de POO, lógica de inventário e estrutura de código organizada.

Pode ser usado como base para evoluir para uma versão com Flask e interface web.

## Tecnologias
Python 3
Orientação a Objetos

## Autor
**Felipe Ferreira Drummond**  
Email: felidrummond84@gmail.com
LinkedIn: https://www.linkedin.com/in/felipe-drummond-8223a92bb/
