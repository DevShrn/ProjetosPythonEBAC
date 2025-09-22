#dado um endereço de ip, ipv4, retorne uma versão ajustada desse endereço
#uma versão ajustada substitui cada ponto "." por "[.]"

#receber o IP

#Endereço original = 1.1.1.1
#endereço ajustado = 1[.]1[.]1[.]1

#1 receber a string 

endereco_ip = input()

# 2 fazer a operação para realizar a alteração

novo_endereco_ip = ""

for i in endereco_ip:
    if i == ".":
        novo_endereco_ip += "[.]"
    else:
        novo_endereco_ip += i
        
print(novo_endereco_ip)