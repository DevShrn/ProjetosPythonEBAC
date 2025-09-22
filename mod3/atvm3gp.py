tarefas = {}

def adicionar_tarefa(tarefas, nome):
    nome = nome.strip()
    if not nome:
        return "Tarefa não pode estar vazia."
    if nome in tarefas:
        return "Essa tarefa já existe."
    tarefas[nome] = False
    return f"Tarefa '{nome}' adicionada com sucesso!"

def listar_tarefas(tarefas):
    if not tarefas:
        return "Nenhuma tarefa cadastrada."
    resultado = ["\nLista de tarefas:"]
    for nome, status in sorted(tarefas.items()):
        status_str = "✅ Concluída" if status else "❌ Não concluída"
        resultado.append(f"{nome}: {status_str}")
    return "\n".join(resultado)

def remover_tarefa(tarefas, nome):
    if nome in tarefas:
        del tarefas[nome]
        return f"Tarefa '{nome}' removida com sucesso!"
    return "ERRO: Tarefa não encontrada."

def marcar_concluida(tarefas, nome):
    if nome in tarefas:
        tarefas[nome] = True
        return f"Tarefa '{nome}' marcada como concluída!"
    return "Tarefa não encontrada."

# Menu
def exibir_menu():
    return (
        "\n1 - Adicionar tarefa"
        "\n2 - Listar tarefas"
        "\n3 - Remover tarefa"
        "\n4 - Marcar tarefa como concluída"
        "\n5 - Sair"
    )

def main():
    while True:
        print(exibir_menu())
        opcao = input("Digite a opção desejada: ")

        if opcao == "1":
            nome = input("Digite o nome da tarefa: ")
            print(adicionar_tarefa(tarefas, nome))

        elif opcao == "2":
            print(listar_tarefas(tarefas))

        elif opcao == "3":
            nome = input("Digite o nome da tarefa que quer remover: ")
            print(remover_tarefa(tarefas, nome))

        elif opcao == "4":
            nome = input("Insira o nome da tarefa que deseja concluir: ")
            print(marcar_concluida(tarefas, nome))

        elif opcao == "5":
            print("Saindo... Até logo!")
            break

        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()
