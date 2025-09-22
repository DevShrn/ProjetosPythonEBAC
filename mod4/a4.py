#dado um array de num int, cada elemento aparece repetidas vezes, exceto 1, descubra esse numero

nums = [1, 1, 4, 2, 3, 4, 2, 3, 6, 7, 7]

dic = {}

for i in nums:
    if i not in dic:
        dic[i] = 1
    else:
        dic[i] +=1
        
for chave, valor in dic.items():
    if valor ==1:
        print(chave)
        