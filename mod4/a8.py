# dado um array de inteiros, o inteiro sortudo é o que tem um frequência igual ao seu valor, defina o inteiro sortudo

array = [1, 1, 2, 3, 3, 4, 4, 5, 4, 6, 4, 7, 8]

meu_dic = {}

for i in array:
    if i not in meu_dic:
        meu_dic [i] = 1
    else:
        meu_dic [i] += 1
        
        
for chave, valor in meu_dic.items():
    if chave == valor:
        print (chave)