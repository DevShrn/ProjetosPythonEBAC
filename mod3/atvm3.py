tarefas = {}

def adicionar_tarefas(tarefas, nome):
    nome = nome.strip()
    if not nome:
        return "tarefa não pode estar vazia"
    if nome in tarefas:
        return"Essa tarefa já existe."
    tarefas[nome] = False
    return f"Tarefa '{nome}' adicionada com sucesso!"
    
    
def listar_tarefas(tarefas):
    if not tarefas:
        return ("Nenhuma tarefa cadastrada.")
    resultado = ["\n Lista de tarefas"]
    for nome, status in sorted(tarefas.items(), key=lambda item: item[0]):
        status_str = "✅ Concluída" if status else "❌ Não concluída"
        resultado.append(f"{nome}: {status_str}")
        return "\n".join(resultado)
    
def remover_tarefas(tarefas, nome):
    if nome in tarefas:
        del tarefas[nome]
        return(f"Tarefa '{nome}' removida com sucesso! ")
    else:
        return ("ERRO! Tarefa não encontrada.")

def marcar_concluida(nome):
    if nome in tarefas:
        tarefas[nome]=True
        return (f"Tarefa marcada como concluída!")
    else:
        return(f"Tarefa nao encontrada.")
    
def exibir_menu():
    return(
        "\n1 - Adicionar tarefa"
        "\n2 - Listar tarefas"
        "\n3 - Remover tarefa"
        "\n4 - Marcar tarefa como concluída"
        "\n5 - Sair"
    )
    
def main():
    while True:
        print (exibir_menu())
        opcao = input ("Digite a opção desejada. ")
        
        if opcao == "1":
            nome = input("Digite o nome da tarefa. ")
            print(adicionar_tarefas(tarefas, nome))
            
        elif opcao == "2":
            print(listar_tarefas(tarefas))
            
        elif opcao == "3":
            nome = input("Digite o nome da tarefa que quer remover. ")
            print(remover_tarefas(tarefas,nome))
            
        elif opcao == "4":
            nome = input("Insira o nome da tarefa que deseja concluir. ")
            print(marcar_concluida(tarefas, nome))
            
        elif opcao == "5":
            print("Saindo!")
            break
        
        else:
            print("Opção Inválida! Tente novamente.")
                     
            
if __name__ == "__main__":
    main()