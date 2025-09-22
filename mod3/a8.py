#receba um número e verifique se ele é um palíndromo (le igual de tras pra frente)

#receber o numero

numero = int(input("Insira o numero para analise: "))

#crie a lógica para verificar se é um palindromo

minha_string = str(numero)

if minha_string == minha_string[::-1]:
    print("é um palidromo")
else:
    print("não é um palíndromo")

#mostre se é ou nao