produtos = {}

def adicionar_produto(produtos):
    nome = input("Insira o nome do produto: ").capitalize()
    if nome in produtos:
        print("Produto já existente")
        return

    try:
        quantidade = int(input("Digite a quantidade do disponivel: "))
        preco = float(input("Digite o preço do produto: "))
    except ValueError:
        print("Valores Inválidos!! Tente novamente. ")
    
    produtos[nome] = {"quantidade": quantidade, "preço": preco}
    print (f"Produto '{nome}' adicionado com sucesso!!")
    
def listar_produtos(produtos):
    if not produtos:
        print("Estoque Vazio!")
        return
    print ("\n === Lista de Produtos ===")
    for nome, dados in sorted(produtos.items(), key = lambda item: item[0]):
        print(f"{nome}: {dados['quantidade']} unidades - R$ {dados['preço']:.2f}")
    print("=====================================")
    
def remover_produto(produtos):
    nome = input("Insira o produto a ser removido: ").capitalize()
    if nome in produtos:
        del produtos[nome]
        print("Produto removido com Sucesso!")
    else:
        print("Produto não encontrado!")
        
def atualizar_produto(produtos):
    nome = input("Digite o nome do produto que deseja atualizar: ").capitalize()
    if nome in produtos:
        try:
            nova_quant = input("Insira a nova quantidade ou aperte ENTER para não alterar: ")
            novo_preco = input("Insira o novo preço ou aperte ENTER para não alterar: ")
            
            if nova_quant.strip() != "":
                produtos[nome]["quantidade"] = int(nova_quant)
            
            if novo_preco.strip() != "":
                produtos[nome]["preço"] = float(novo_preco)
            
            print(f"Produto '{nome}' atualizado com sucesso!")
        except ValueError:
            print("Valor inválido!")
    else:
        print("Produto não encontrado!")
        
def menu():
    while True:
        print("\n======== Menu principal ========")
        print("1 - Adicionar produtos")
        print("2 - Listar produtos")
        print("3 - Remover produtos")
        print("4 - Atualizar produtos (quantidade e/ou valor)")
        print("5 - Sair")
        
        opcao = input("Escolha a opção desejada: ")
        
        if opcao == "1": 
            adicionar_produto(produtos)
        elif opcao =="2":
            listar_produtos(produtos)
        elif opcao == "3":
            remover_produto(produtos)
        elif opcao == "4":
            atualizar_produto(produtos)
        elif opcao == "5":
            print("Saindo do programa")
            break
        else:
            print("Digite uma opcao valida!!")
            
menu()