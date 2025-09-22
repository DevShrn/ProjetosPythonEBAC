#receba 3 notas de um aluno e diga se ele foi aprovado, reprovado ou está de rec
# condições:  Aprovado => 7 \ rec => 5 <7 \ rep < 5

nota1, nota2, nota3 = map(float, input("Insira as notas do aluno: ").split())

media = (nota1 + nota2 + nota3)// 3

if media >= 7:
        print("Aprovado!! Sua média é: ", media)
elif media >= 5 and media < 7:
    print ("Recuperação! Sua média é: ", media)
elif media < 5:
    print("Reprovado! Sua média é: ", media)