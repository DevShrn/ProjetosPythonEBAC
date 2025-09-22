def receber_numero(mensagem: str, permitir_zero: bool = True) -> float:
    while True:
        entrada = input(mensagem)

        if entrada.strip() == "":
            print("Nenhum valor digitado! Digite um número.")
            continue

        try:
            valor = float(entrada)
            if not permitir_zero and valor == 0:
                print(" O valor não pode ser zero. Digite outro número.")
                continue
            return valor
        except ValueError:
            print(f"Entrada inválida ({entrada}). Digite apenas números.")


def calculadora():
    operacoes = {
        "Soma": lambda x, y: x + y,
        "Subtração": lambda x, y: x - y,
        "Multiplicação": lambda x, y: x * y,
        "Divisão": lambda x, y: x / y
    }

    while True:
        print("\n=== CALCULADORA ===")
        num1 = receber_numero("Insira o primeiro número: ")
        num2 = receber_numero("Insira o segundo número: ")


        menu = "\n".join([f"{i+1} - {opcao}" for i, opcao in enumerate(operacoes.keys())])
        print("\nEscolha a operação:")
        print(menu)

        escolha = input("\nDigite o número da operação: ").strip()

        if not escolha.isdigit() or not (1 <= int(escolha) <= len(operacoes)):
            print(" Opção inválida! Tente novamente.")
            continue

        op_nome = list(operacoes.keys())[int(escolha) - 1]
        operacao = operacoes[op_nome]

        if op_nome == "Divisão" and num2 == 0:
            num2 = receber_numero("Digite outro número para o divisor: ", permitir_zero=False)

        resultado = operacao(num1, num2)
        print(f"\nResultado da {op_nome.lower()}: {resultado}\n")

        continuar = input("Deseja realizar outra operação? (S/N): ").strip().lower()
        if continuar != "s":
            print("Até logo!")
            break


if __name__ == "__main__":
    calculadora()