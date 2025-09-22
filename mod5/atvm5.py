class Animal:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
        
        def emitir_som(self):
            return "O animal emitiu um som genérico."
        
class Cachorro(Animal):
    
    def emitir_som(self):
        return "O cachorro latiu!!"
    
    
class Gato(Animal):
    def emitir_som(self):
        return "O gato miou!!"
    

cachorro = Cachorro("Buddy", 2)
gato = Gato("Bastet", 3)

print(f"{cachorro.nome} ({cachorro.idade} anos): {cachorro.emitir_som()}")
print(f"{gato.nome} ({gato.idade} anos): {gato.emitir_som()}")