# Dado o array contendo n numeros num intervalo de 0 a n Retorne o unico numero que está faltando.

array =[0, 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]

tamanho_array = len(array)

soma_array = sum(array)

total = tamanho_array * (tamanho_array + 1) // 2

print (total - soma_array)

