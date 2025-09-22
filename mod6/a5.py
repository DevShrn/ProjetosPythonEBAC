#try e except
try:
    numero = int(input("Insira um número: "))
    resultado = 230/numero
    print (resultado)
    
except ValueError:
    print("Digite um número!")
    
except ZeroDivisionError:
    print("Não existe divisão por zero!!")