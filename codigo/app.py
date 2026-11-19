# FoodExpress - Sistema de Delivery de Comida
# Projeto escolar de Programação de Aplicativos
# Desenvolvido em Python com banco de dados SQLite.

import sqlite3

# O banco de dados será criado automaticamente na mesma pasta deste arquivo.
BANCO_DE_DADOS = "foodexpress.db"


def conectar_banco():
    """Abre uma conexão com o banco de dados."""
    return sqlite3.connect(BANCO_DE_DADOS)


def criar_tabelas():
    """Cria as tabelas necessárias quando o sistema é iniciado pela primeira vez."""
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            telefone TEXT NOT NULL,
            endereco TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            categoria TEXT NOT NULL,
            preco REAL NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pedidos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER NOT NULL,
            data_pedido TEXT DEFAULT CURRENT_TIMESTAMP,
            total REAL NOT NULL,
            status TEXT DEFAULT 'Recebido',
            FOREIGN KEY (cliente_id) REFERENCES clientes(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS itens_pedido (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            pedido_id INTEGER NOT NULL,
            produto_id INTEGER NOT NULL,
            quantidade INTEGER NOT NULL,
            preco_unitario REAL NOT NULL,
            FOREIGN KEY (pedido_id) REFERENCES pedidos(id),
            FOREIGN KEY (produto_id) REFERENCES produtos(id)
        )
    """)

    conexao.commit()
    conexao.close()


def mostrar_titulo():
    print("\n" + "=" * 45)
    print("          FOOD EXPRESS - DELIVERY")
    print("=" * 45)


def cadastrar_cliente():
    """Recebe os dados do cliente e salva no banco."""
    print("\n--- Cadastro de cliente ---")

    nome = input("Nome do cliente: ").strip()
    telefone = input("Telefone: ").strip()
    endereco = input("Endereço de entrega: ").strip()

    if not nome or not telefone or not endereco:
        print("Todos os campos precisam ser preenchidos.")
        return

    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute(
        "INSERT INTO clientes (nome, telefone, endereco) VALUES (?, ?, ?)",
        (nome, telefone, endereco)
    )

    conexao.commit()
    conexao.close()

    print("Cliente cadastrado com sucesso!")


def listar_clientes():
    """Mostra os clientes que já estão cadastrados."""
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("SELECT id, nome, telefone, endereco FROM clientes")
    clientes = cursor.fetchall()

    conexao.close()

    print("\n--- Clientes cadastrados ---")

    if not clientes:
        print("Ainda não há clientes cadastrados.")
        return

    for cliente in clientes:
        print(f"ID: {cliente[0]} | Nome: {cliente[1]}")
        print(f"Telefone: {cliente[2]} | Endereço: {cliente[3]}")
        print("-" * 40)


def cadastrar_produto():
    """Cadastra um novo item no cardápio."""
    print("\n--- Cadastro de produto ---")

    nome = input("Nome do produto: ").strip()
    categoria = input("Categoria (ex.: lanche, bebida, sobremesa): ").strip()

    try:
        preco = float(input("Preço (R$): ").replace(",", "."))
    except ValueError:
        print("Digite um preço válido.")
        return

    if not nome or not categoria or preco <= 0:
        print("Preencha os campos corretamente. O preço deve ser maior que zero.")
        return

    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute(
        "INSERT INTO produtos (nome, categoria, preco) VALUES (?, ?, ?)",
        (nome, categoria, preco)
    )

    conexao.commit()
    conexao.close()

    print("Produto adicionado ao cardápio!")


def listar_produtos():
    """Exibe o cardápio disponível."""
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("SELECT id, nome, categoria, preco FROM produtos ORDER BY nome")
    produtos = cursor.fetchall()

    conexao.close()

    print("\n--- Cardápio FoodExpress ---")

    if not produtos:
        print("O cardápio está vazio.")
        return

    for produto in produtos:
        print(
            f"{produto[0]} - {produto[1]} ({produto[2]}) "
            f"| R$ {produto[3]:.2f}"
        )


def editar_produto():
    """Permite atualizar as informações de um produto."""
    listar_produtos()

    try:
        id_produto = int(input("\nDigite o ID do produto que deseja editar: "))
    except ValueError:
        print("ID inválido.")
        return

    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute(
        "SELECT nome, categoria, preco FROM produtos WHERE id = ?",
        (id_produto,)
    )
    produto = cursor.fetchone()

    if produto is None:
        print("Produto não encontrado.")
        conexao.close()
        return

    print("Deixe um campo vazio para manter a informação atual.")
    novo_nome = input(f"Nome ({produto[0]}): ").strip()
    nova_categoria = input(f"Categoria ({produto[1]}): ").strip()
    novo_preco_texto = input(f"Preço ({produto[2]:.2f}): ").strip()

    nome = novo_nome if novo_nome else produto[0]
    categoria = nova_categoria if nova_categoria else produto[1]

    if novo_preco_texto:
        try:
            preco = float(novo_preco_texto.replace(",", "."))
            if preco <= 0:
                print("O preço precisa ser maior que zero.")
                conexao.close()
                return
        except ValueError:
            print("Preço inválido.")
            conexao.close()
            return
    else:
        preco = produto[2]

    cursor.execute("""
        UPDATE produtos
        SET nome = ?, categoria = ?, preco = ?
        WHERE id = ?
    """, (nome, categoria, preco, id_produto))

    conexao.commit()
    conexao.close()

    print("Produto atualizado com sucesso!")


def excluir_produto():
    """Remove um produto do cardápio, se ele não estiver em um pedido."""
    listar_produtos()

    try:
        id_produto = int(input("\nID do produto que deseja excluir: "))
    except ValueError:
        print("ID inválido.")
        return

    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("SELECT nome FROM produtos WHERE id = ?", (id_produto,))
    produto = cursor.fetchone()

    if produto is None:
        print("Produto não encontrado.")
        conexao.close()
        return

    confirmar = input(f"Tem certeza que deseja excluir {produto[0]}? (s/n): ").lower()

    if confirmar == "s":
        cursor.execute("DELETE FROM produtos WHERE id = ?", (id_produto,))
        conexao.commit()
        print("Produto excluído.")
    else:
        print("Exclusão cancelada.")

    conexao.close()


def fazer_pedido():
    """Monta um pedido, calcula o total e salva os itens no banco."""
    listar_clientes()

    try:
        id_cliente = int(input("\nDigite o ID do cliente que fará o pedido: "))
    except ValueError:
        print("ID inválido.")
        return

    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("SELECT nome FROM clientes WHERE id = ?", (id_cliente,))
    cliente = cursor.fetchone()

    if cliente is None:
        print("Cliente não encontrado. Cadastre-o antes de fazer um pedido.")
        conexao.close()
        return

    carrinho = []

    while True:
        listar_produtos()

        try:
            id_produto = int(input("\nID do produto (0 para finalizar): "))
        except ValueError:
            print("Digite um número válido.")
            continue

        if id_produto == 0:
            break

        cursor.execute(
            "SELECT nome, preco FROM produtos WHERE id = ?",
            (id_produto,)
        )
        produto = cursor.fetchone()

        if produto is None:
            print("Esse produto não existe.")
            continue

        try:
            quantidade = int(input("Quantidade: "))
            if quantidade <= 0:
                print("A quantidade deve ser maior que zero.")
                continue
        except ValueError:
            print("Digite uma quantidade válida.")
            continue

        carrinho.append({
            "id": id_produto,
            "nome": produto[0],
            "preco": produto[1],
            "quantidade": quantidade
        })

        print("Produto adicionado ao pedido!")

    if not carrinho:
        print("Pedido cancelado: nenhum produto foi selecionado.")
        conexao.close()
        return

    total = sum(item["preco"] * item["quantidade"] for item in carrinho)

    print("\n--- Resumo do pedido ---")
    print(f"Cliente: {cliente[0]}")

    for item in carrinho:
        subtotal = item["preco"] * item["quantidade"]
        print(
            f"{item['quantidade']}x {item['nome']} "
            f"= R$ {subtotal:.2f}"
        )

    print(f"Total: R$ {total:.2f}")

    confirmar = input("Confirmar pedido? (s/n): ").lower()

    if confirmar != "s":
        print("Pedido cancelado.")
        conexao.close()
        return

    # Primeiro salvamos o pedido principal.
    cursor.execute(
        "INSERT INTO pedidos (cliente_id, total) VALUES (?, ?)",
        (id_cliente, total)
    )

    id_pedido = cursor.lastrowid

    # Depois salvamos cada produto que faz parte desse pedido.
    for item in carrinho:
        cursor.execute("""
            INSERT INTO itens_pedido
            (pedido_id, produto_id, quantidade, preco_unitario)
            VALUES (?, ?, ?, ?)
        """, (
            id_pedido,
            item["id"],
            item["quantidade"],
            item["preco"]
        ))

    conexao.commit()
    conexao.close()

    print(f"Pedido #{id_pedido} realizado com sucesso!")


def listar_pedidos():
    """Consulta os pedidos e mostra o cliente, valor e situação."""
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT pedidos.id, clientes.nome, pedidos.data_pedido,
               pedidos.total, pedidos.status
        FROM pedidos
        INNER JOIN clientes ON pedidos.cliente_id = clientes.id
        ORDER BY pedidos.id DESC
    """)

    pedidos = cursor.fetchall()
    conexao.close()

    print("\n--- Pedidos realizados ---")

    if not pedidos:
        print("Nenhum pedido foi realizado ainda.")
        return

    for pedido in pedidos:
        print(f"\nPedido #{pedido[0]}")
        print(f"Cliente: {pedido[1]}")
        print(f"Data: {pedido[2]}")
        print(f"Total: R$ {pedido[3]:.2f}")
        print(f"Status: {pedido[4]}")


def menu_principal():
    """Apresenta as opções e mantém o sistema funcionando."""
    criar_tabelas()

    while True:
        mostrar_titulo()

        print("1 - Cadastrar cliente")
        print("2 - Listar clientes")
        print("3 - Cadastrar produto")
        print("4 - Ver cardápio")
        print("5 - Editar produto")
        print("6 - Excluir produto")
        print("7 - Fazer pedido")
        print("8 - Consultar pedidos")
        print("0 - Sair")

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_cliente()
        elif opcao == "2":
            listar_clientes()
        elif opcao == "3":
            cadastrar_produto()
        elif opcao == "4":
            listar_produtos()
        elif opcao == "5":
            editar_produto()
        elif opcao == "6":
            excluir_produto()
        elif opcao == "7":
            fazer_pedido()
        elif opcao == "8":
            listar_pedidos()
        elif opcao == "0":
            print("\nObrigado por usar o FoodExpress. Até mais!")
            break
        else:
            print("Opção não reconhecida. Tente novamente.")

        input("\nPressione Enter para voltar ao menu...")


# Este trecho só executa o menu quando abrimos este arquivo diretamente.
if __name__ == "__main__":
    menu_principal()
