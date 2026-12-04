import sqlite3
from contextlib import closing

BANCO_DE_DADOS = "foodexpress.db"


def conectar_banco():
    """Abre uma conexão com o banco de dados com integridade referencial ativa."""
    conexao = sqlite3.connect(BANCO_DE_DADOS)
    conexao.execute("PRAGMA foreign_keys = ON;")
    return conexao


def criar_tabelas():
    """Cria as tabelas necessárias quando o sistema é iniciado pela primeira vez."""
    with closing(conectar_banco()) as conexao:
        with conexao:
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
                    preco REAL NOT NULL CHECK (preco > 0)
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS pedidos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    cliente_id INTEGER NOT NULL,
                    data_pedido TEXT DEFAULT CURRENT_TIMESTAMP,
                    total REAL NOT NULL CHECK (total >= 0),
                    status TEXT DEFAULT 'Recebido',
                    FOREIGN KEY (cliente_id) REFERENCES clientes(id) ON DELETE RESTRICT
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS itens_pedido (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    pedido_id INTEGER NOT NULL,
                    produto_id INTEGER NOT NULL,
                    quantidade INTEGER NOT NULL CHECK (quantidade > 0),
                    preco_unitario REAL NOT NULL CHECK (preco_unitario > 0),
                    FOREIGN KEY (pedido_id) REFERENCES pedidos(id) ON DELETE CASCADE,
                    FOREIGN KEY (produto_id) REFERENCES produtos(id) ON DELETE RESTRICT
                )
            """)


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
        print("Erro: Todos os campos precisam ser preenchidos.")
        return

    if len(telefone) < 8:
        print("Erro: Digite um telefone válido (mínimo 8 dígitos).")
        return

    try:
        with closing(conectar_banco()) as conexao:
            with conexao:
                conexao.execute(
                    "INSERT INTO clientes (nome, telefone, endereco) VALUES (?, ?, ?)",
                    (nome, telefone, endereco)
                )
        print("Cliente cadastrado com sucesso!")
    except sqlite3.Error as erro:
        print(f"Erro ao cadastrar cliente: {erro}")


def listar_clientes():
    """Mostra os clientes que já estão cadastrados."""
    with closing(conectar_banco()) as conexao:
        cursor = conexao.cursor()
        cursor.execute("SELECT id, nome, telefone, endereco FROM clientes ORDER BY nome")
        clientes = cursor.fetchall()

    print("\n--- Clientes cadastrados ---")

    if not clientes:
        print("Ainda não há clientes cadastrados.")
        return False

    for cliente in clientes:
        print(f"ID: {cliente[0]} | Nome: {cliente[1]}")
        print(f"Telefone: {cliente[2]} | Endereço: {cliente[3]}")
        print("-" * 40)

    return True


def cadastrar_produto():
    """Cadastra um novo item no cardápio."""
    print("\n--- Cadastro de produto ---")

    nome = input("Nome do produto: ").strip()
    categoria = input("Categoria (ex.: lanche, bebida, sobremesa): ").strip()

    if not nome or not categoria:
        print("Erro: Nome e categoria são obrigatórios.")
        return

    try:
        preco = float(input("Preço (R$): ").strip().replace(",", "."))
    except ValueError:
        print("Erro: Digite um preço numérico válido.")
        return

    if preco <= 0:
        print("Erro: O preço deve ser maior que zero.")
        return

    try:
        with closing(conectar_banco()) as conexao:
            with conexao:
                conexao.execute(
                    "INSERT INTO produtos (nome, categoria, preco) VALUES (?, ?, ?)",
                    (nome, categoria, round(preco, 2))
                )
        print("Produto adicionado ao cardápio!")
    except sqlite3.Error as erro:
        print(f"Erro ao cadastrar produto: {erro}")


def listar_produtos():
    """Exibe o cardápio disponível."""
    with closing(conectar_banco()) as conexao:
        cursor = conexao.cursor()
        cursor.execute("SELECT id, nome, categoria, preco FROM produtos ORDER BY categoria, nome")
        produtos = cursor.fetchall()

    print("\n--- Cardápio FoodExpress ---")

    if not produtos:
        print("O cardápio está vazio.")
        return False

    for produto in produtos:
        print(
            f"{produto[0]} - {produto[1]} ({produto[2]}) "
            f"| R$ {produto[3]:.2f}"
        )

    return True


def editar_produto():
    """Permite atualizar as informações de um produto."""
    if not listar_produtos():
        return

    try:
        id_produto = int(input("\nDigite o ID do produto que deseja editar: "))
    except ValueError:
        print("Erro: ID inválido.")
        return

    with closing(conectar_banco()) as conexao:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT nome, categoria, preco FROM produtos WHERE id = ?",
            (id_produto,)
        )
        produto = cursor.fetchone()

        if produto is None:
            print("Produto não encontrado.")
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
                    print("Erro: O preço precisa ser maior que zero.")
                    return
                preco = round(preco, 2)
            except ValueError:
                print("Erro: Preço inválido.")
                return
        else:
            preco = produto[2]

        try:
            with conexao:
                conexao.execute("""
                    UPDATE produtos
                    SET nome = ?, categoria = ?, preco = ?
                    WHERE id = ?
                """, (nome, categoria, preco, id_produto))
            print("Produto atualizado com sucesso!")
        except sqlite3.Error as erro:
            print(f"Erro ao atualizar produto: {erro}")


def excluir_produto():
    """Remove um produto do cardápio, se ele não estiver em um pedido."""
    if not listar_produtos():
        return

    try:
        id_produto = int(input("\nID do produto que deseja excluir: "))
    except ValueError:
        print("Erro: ID inválido.")
        return

    with closing(conectar_banco()) as conexao:
        cursor = conexao.cursor()

        cursor.execute("SELECT nome FROM produtos WHERE id = ?", (id_produto,))
        produto = cursor.fetchone()

        if produto is None:
            print("Produto não encontrado.")
            return

        # Validação explícita antes de tentar excluir
        cursor.execute(
            "SELECT COUNT(*) FROM itens_pedido WHERE produto_id = ?",
            (id_produto,)
        )
        total_vinculos = cursor.fetchone()[0]

        if total_vinculos > 0:
            print(
                f"Não é possível excluir '{produto[0]}': "
                f"ele está vinculado a {total_vinculos} item(ns) de pedido(s)."
            )
            return

        confirmar = input(f"Tem certeza que deseja excluir '{produto[0]}'? (s/n): ").strip().lower()

        if confirmar == "s":
            try:
                with conexao:
                    conexao.execute("DELETE FROM produtos WHERE id = ?", (id_produto,))
                print("Produto excluído com sucesso.")
            except sqlite3.IntegrityError:
                print("Erro de integridade: Este produto está associado a pedidos existentes.")
            except sqlite3.Error as erro:
                print(f"Erro ao excluir produto: {erro}")
        else:
            print("Exclusão cancelada.")


def fazer_pedido():
    """Monta um pedido, calcula o total e salva os itens no banco."""
    if not listar_clientes():
        return

    try:
        id_cliente = int(input("\nDigite o ID do cliente que fará o pedido: "))
    except ValueError:
        print("Erro: ID inválido.")
        return

    with closing(conectar_banco()) as conexao:
        cursor = conexao.cursor()

        cursor.execute("SELECT nome FROM clientes WHERE id = ?", (id_cliente,))
        cliente = cursor.fetchone()

        if cliente is None:
            print("Cliente não encontrado. Cadastre-o antes de fazer um pedido.")
            return

        carrinho = {}

        while True:
            if not listar_produtos():
                print("Não há produtos disponíveis para fazer um pedido.")
                return

            try:
                id_produto = int(input("\nID do produto (0 para finalizar): "))
            except ValueError:
                print("Erro: Digite um número válido.")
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
                print("Erro: Digite uma quantidade válida.")
                continue

            # Agrupa itens repetidos no carrinho somando as quantidades
            if id_produto in carrinho:
                carrinho[id_produto]["quantidade"] += quantidade
            else:
                carrinho[id_produto] = {
                    "id": id_produto,
                    "nome": produto[0],
                    "preco": produto[1],
                    "quantidade": quantidade
                }

            print("Produto adicionado ao pedido!")

        if not carrinho:
            print("Pedido cancelado: nenhum produto foi selecionado.")
            return

        itens = list(carrinho.values())
        total = round(sum(item["preco"] * item["quantidade"] for item in itens), 2)

        print("\n--- Resumo do pedido ---")
        print(f"Cliente: {cliente[0]}")

        for item in itens:
            subtotal = item["preco"] * item["quantidade"]
            print(
                f"{item['quantidade']}x {item['nome']} "
                f"= R$ {subtotal:.2f}"
            )

        print(f"Total: R$ {total:.2f}")

        confirmar = input("Confirmar pedido? (s/n): ").strip().lower()

        if confirmar != "s":
            print("Pedido cancelado.")
            return

        try:
            with conexao:
                cursor.execute(
                    "INSERT INTO pedidos (cliente_id, total) VALUES (?, ?)",
                    (id_cliente, total)
                )
                id_pedido = cursor.lastrowid

                for item in itens:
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

            print(f"Pedido #{id_pedido} realizado com sucesso!")
        except sqlite3.Error as erro:
            print(f"Erro ao salvar o pedido: {erro}")


def listar_pedidos():
    """Consulta os pedidos e mostra o cliente, itens, valor e situação."""
    with closing(conectar_banco()) as conexao:
        cursor = conexao.cursor()

        cursor.execute("""
            SELECT pedidos.id, clientes.nome, pedidos.data_pedido,
                   pedidos.total, pedidos.status
            FROM pedidos
            INNER JOIN clientes ON pedidos.cliente_id = clientes.id
            ORDER BY pedidos.id DESC
        """)
        pedidos = cursor.fetchall()

        print("\n--- Pedidos realizados ---")

        if not pedidos:
            print("Nenhum pedido foi realizado ainda.")
            return

        for pedido in pedidos:
            print(f"\nPedido #{pedido[0]} | Status: {pedido[4]}")
            print(f"Cliente: {pedido[1]} | Data: {pedido[2]}")

            cursor.execute("""
                SELECT produtos.nome, itens_pedido.quantidade, itens_pedido.preco_unitario
                FROM itens_pedido
                INNER JOIN produtos ON itens_pedido.produto_id = produtos.id
                WHERE itens_pedido.pedido_id = ?
            """, (pedido[0],))
            itens = cursor.fetchall()

            for item in itens:
                print(f"  - {item[1]}x {item[0]} (R$ {item[2]:.2f} un.)")

            print(f"Total: R$ {pedido[3]:.2f}")
            print("-" * 40)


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


if __name__ == "__main__":
    menu_principal()