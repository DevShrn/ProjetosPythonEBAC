def receber_numero(mensagem: str, permitir_zero: bool = True) -> float:
    while True:
        entrada = input(mensagem).strip()
        
        if entrada =="":
            print ("Campo não pode ficar vazio, digite um número!")
        continue
        try:
            return (float(input(mensagem)))
        except ValueError:
            return("Digite apenas números!!")

def calculadora():
    
    operacoes = {
            "Soma": lambda x, y: x + y, 
            "Subtração": lambda x, y: x - y, 
            "Multiplicação": lambda x, y: x * y,
            "Divisão": lambda x, y: x/y
        }

    while True: 
        print("Calculadora v2")
        num1 = receber_numero("Insira o primeiro número: ")
        num2 = receber_numero("Insira o segundo numero: ")
        
        
        menu = "\n".join([f"{i+1} - {opcao}" for i, opcao in enumerate(operacoes.keys())])
        print (menu)
    
        escolha =input("Escolha uma opção: ")

        if not escolha.isdigit() or not (1 <=int (escolha) <= len(operacoes)):
            print("Opção inválida, Tente novamente")
            continue
    
        op_nome = list(operacoes.keys())[int(escolha) - 1]
        operacao = operacoes[op_nome]

        if op_nome =="Divisão" and num2 == 0:
            print("Divisão por 0 não é permitida!!")
            num2 = receber_numero("Digite outro número: ", permitir_zero=False)
            
        resultado = operacao(num1, num2)
        
        print(f"O resultado: {resultado}")
        
        continuar = input("Deseja realizar outra operação? (S/N)").strip().lower()
        if continuar != "s":
            print("Até Logo!")
            break
if __name__ == "__main__":
    calculadora()
       
    
    

    