# Lista de convidados VIP
convidados_vip = ["Paulo", "Marina", "Nathan"]

# Função para verificar se a idade permite entrada
def verificar_idade(idade):
    if idade >= 18:
        return "Entrada permitida. Bem-vindo ao evento!"
    else:
        return "Entrada negada. Este evento é apenas para maiores de idade."

# Função para verificar se o nome está na lista VIP
def verificar_vip(nome):
    if nome in convidados_vip:
        return "Você é um convidado VIP! Aproveite o evento com acesso especial."
    else:
        return None

# Programa principal
def main():
    while True:
        idade_input = input("Qual sua idade (ou digite 'sair' para encerrar): ")

        # opção de saída
        if idade_input.lower() == "sair":
            print("Programa encerrado.")
            break

        # tratamento de erro
        try:
            idade = float(idade_input)
        except ValueError:
            print("Idade inválida. Digite apenas números.")
            continue

        # mensagem de idade
        mensagem = verificar_idade(idade)
        print(mensagem)

        # só pede nome se idade >= 18
        if idade >= 18:
            nome = input("Digite seu nome: ")
            if not nome:  # nome vazio
                continue
            mensagem_vip = verificar_vip(nome)
            if mensagem_vip:
                print(mensagem_vip)

if __name__ == "__main__":
    main()
