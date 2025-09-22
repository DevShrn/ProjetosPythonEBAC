
def ex1():

    array = [elemento for elemento in range(1, 6)]

    print (array)


def ex2():
    
    quadrados_impares = [elemento**2 for elemento in range(1, 11) if elemento % 2 != 0]
    print (quadrados_impares)
    
ex2()