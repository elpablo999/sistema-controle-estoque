
estoque = {}

def cadastrar_produto():
    nome = input("Digite o nome do produto: ").strip().lower()

    if not nome:
        print("Nome do produto inválido!")
        return

    try:
        valor = int(input("Digite a quantidade que deseja adicionar: "))

        if valor <= 0:
            print("A quantidade deve ser maior que zero!")
            return

        if nome in estoque:
            estoque[nome] += valor
            print("Quantidade adicionada ao estoque!")
        else:
            estoque[nome] = valor
            print("Produto cadastrado com sucesso!")

    except ValueError:
        print("Digite apenas números inteiros!")


def fazer_pedido():
    nome_produto = input("Digite o nome do produto: ").strip().lower()

    if nome_produto not in estoque:
        print("Produto não encontrado!")
        return

    try:
        venda = int(input("Digite a quantidade que deseja comprar: "))

        if venda <= 0:
            print("A quantidade deve ser maior que zero!")
            return

        disponivel = estoque[nome_produto]

        if venda > disponivel:
            print("Estoque insuficiente!")
        else:
            soma_final = disponivel - venda
            estoque[nome_produto] = soma_final

            print("Compra realizada com sucesso!")
            print(f"Quantidade restante de {nome_produto}: {soma_final}")

    except ValueError:
        print("Digite apenas números inteiros!")


def mostrar_estoque():
    if not estoque:
        print("Estoque vazio!")
    else:
        print("\n===== ESTOQUE ATUAL =====")

        for nome, quantidade in estoque.items():
            print(f"{nome}: {quantidade} unidades")


def menu():
    print("\n===== CONTROLE DE ESTOQUE =====")
    print("1 - Adicionar produto")
    print("2 - Fazer pedido")
    print("3 - Mostrar estoque")
    print("4 - Sair do sistema")


while True:
    menu()

    try:
        opcao = int(input("Escolha uma opção: "))

        if opcao == 1:
            cadastrar_produto()

        elif opcao == 2:
            fazer_pedido()

        elif opcao == 3:
            mostrar_estoque()

        elif opcao == 4:
            print("Sistema encerrado!")
            break

        else:
            print("Opção inválida!")

    except ValueError:
        print("Digite uma opção numérica!")
