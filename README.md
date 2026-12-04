
O FoodExpress é um sistema de delivery desenvolvido em Python, utilizando o banco de dados SQLite.

Ele permite que uma pessoa administre um pequeno serviço de delivery, realizando operações como:

Cadastrar clientes.

Consultar clientes cadastrados.

Cadastrar produtos no cardápio.

Visualizar os produtos disponíveis.

Editar produtos.

Excluir produtos.

Fazer pedidos.

Consultar os pedidos realizados. projeto utiliza duas tecnologias principais:

Python: é a linguagem de programação utilizada para desenvolver toda a lógica do sistema, como cadastros, cálculos, consultas e menus.

SQLite: é o banco de dados responsável por armazenar as informações, como clientes, produtos e pedidos.

Uma parte importante do código é:import sqlite3

BANCO_DE_DADOS = "foodexpress.db" 
