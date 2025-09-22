#receba uma lista e a ordene em ordem alfánbética.

#criar o array

meu_array = []

#lógica para receber os dados no array

num_item = int(input("Insira a quantidade de itens da lista: "))

for i in range (1, num_item + 1):
    item = input()
    meu_array.append(item)
    
#ordenar a lista 
meu_array.sort()
#printar a lista
print(meu_array)

