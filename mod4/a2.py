# Dado um array de numeros inteiros, Retorne quantos deles tem um numero par de digitos. 
# nums =[12, 345, 2, 6, 7896]

#criar um novo array, porém como strings.

nums = ["12", "345", "2", "6", "7896"]

# fazer um loop para verificação de qtd de nums pares 
contador = 0 

for i in nums:
    if len(i) %2 ==0:
        contador +=1
        
print (contador)
    
    
# fazer e printar a contagem