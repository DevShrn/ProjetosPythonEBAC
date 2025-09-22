#Soma de 1 a N: Receba um numero N e exiba a soma de todos os números de 1 a N

#receber o numero:

n = int(input("Insira um número"))

#loop para efetuar a soma:
soma = 0

for i in range (1, n + 1):
    soma += i
    
    
    
    print (soma)