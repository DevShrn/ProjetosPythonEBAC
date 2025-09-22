# Recebe um array de nums inteiros
# Os elementos unicos de um array são os que aparecem somente uma vez no array
#retorne a soma de todos os elementos unicos do array

#recebe o array:

meu_array =[1, 2, 3, 3, 2, 4 ,5, 5, 7, 6, 7]

#Criar um dicionario para encontrar a qtd de cada valor (add chave - valor)

meu_dicionario = {}

for i in meu_array:
    if i not in meu_dicionario:
        meu_dicionario[i] = 1
    else:
        meu_dicionario[i] += 1

#Encontrar quem são os valores que aparecem uma unica vez

soma_das_chaves = 0

for chave, valor in meu_dicionario.items():
    if valor ==1:
        soma_das_chaves += chave

#fazer a soma das chaves que aparecem uma unica vez
print(soma_das_chaves)

