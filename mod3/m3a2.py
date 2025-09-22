## faça um sistema que receba 3 numeros e mostre o segundo maior entre eles

def main():
    num1 = input("Insira o primeiro número: ")
    num2 = input("Insira o segundo número: ")
    num3 = input("Insira o terceiro número: ")
    
    if num1 > num2 < num3:
        print(num1)
    elif num2 > num1 < num3:
        print(num2)
    elif num3 > num2 < num1:
        print(num3)



def main2():
    nume1, nume2, nume3 = map(int, input().split())
    
    num_box = []
    
    num_box.append(nume1)
    num_box.append(nume2)
    num_box.append(nume3)
    
    print(num_box)
    
    num_box.sort()
    
    print(num_box[1])
    
main2()