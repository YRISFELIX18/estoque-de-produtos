# Função para adicionar produto
def adicionar_produto(estoque):
    nome = input("Digite o nome do produto: ").strip().title()
    try:
        quantidade = int(input("Digite a quantidade disponível: "))
        preco = float(input("Digite o preço do produto: "))
    except ValueError:
        print("Erro: Digite valores numéricos válidos para quantidade e preço.\n")
        return

    estoque[nome] = {"Quantidade disponível": quantidade, "Preço": preco}
    print(f"Produto '{nome}' adicionado com sucesso!\n")


# Função para listar produtos
def listar_produtos(estoque):
    if not estoque:
        print("O estoque está vazio.\n")
        return

    print("\n--- LISTA DE PRODUTOS ---")
    for nome, info in sorted(estoque.items(), key=lambda item: item[0]):
        print(f"{nome}: {info['Quantidade disponível']} unidades - R$ {info['Preço']:.2f}")
    print()


# Função para remover produto
def remover_produto(estoque):
    nome = input("Digite o nome do produto que deseja remover: ").strip().title()
    if nome in estoque:
        del estoque[nome]
        print(f"Produto '{nome}' removido com sucesso!\n")
    else:
        print("Erro: Produto não encontrado no estoque.\n")


# Função para atualizar quantidade
def atualizar_quantidade(estoque):
    nome = input("Digite o nome do produto que deseja atualizar: ").strip().title()
    if nome in estoque:
        try:
            nova_quantidade = int(input("Digite a nova quantidade: "))
            estoque[nome]["Quantidade disponível"] = nova_quantidade
            print(f"Quantidade do produto '{nome}' atualizada para {nova_quantidade}.\n")
        except ValueError:
            print("Erro: Digite um número inteiro válido.\n")
    else:
        print("Erro: Produto não encontrado no estoque.\n")


# Função principal
def menu():
    estoque = {}

    while True:
        print("==== MENU DO ESTOQUE ====")
        print("1 - Adicionar produto")
        print("2 - Listar produtos")
        print("3 - Remover produto")
        print("4 - Atualizar quantidade de produto")
        print("5 - Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            adicionar_produto(estoque)
        elif opcao == "2":
            listar_produtos(estoque)
        elif opcao == "3":
            remover_produto(estoque)
        elif opcao == "4":
            atualizar_quantidade(estoque)
        elif opcao == "5":
            print("Encerrando o programa. Até logo!")
            break
        else:
            print("Opção inválida! Tente novamente.\n")


# Execução principal
if __name__ == "__main__":
    menu()
