# class Pokemon:
#     def __init__(self, nombre, tipo):
#         self.nombre = nombre
#         self.tipo = tipo
        
#     def descripcion(self):
#         return f'{self.nombre} es un pokemon de tipo: {self.tipo}'
    
# class Pikachu (Pokemon):
#     def ataque(self, tipoataque):
#         return f'{self.nombre} tipo de ataque: {tipoataque}'
    
# class Charmander (Pokemon):
#     def ataque(self, tipoataque):
#         return f'{self.nombre} tipo de ataque: {tipoataque}'
    
# nuevoPokemon = Pikachu("pika","electrico")
# print(nuevoPokemon.descripcion())
# print(nuevoPokemon.ataque('impacto trueno'))

# Ejercicios practico de herencia

class Calculadora:
    def __init__(self, numero):
        self.n = numero
        self.datos = [0 for i in range(numero)]
        
    def ingresarDatos(self):
        self.datos = [int(input('ingresar datos ' + str(i+1) + " = ")) for i in range(self.n)]
        
class op_basicas(Calculadora):
        def __init__(self):
            Calculadora.__init__(self,2)
        
        def suma(self):
            a, b = self.datos
            s = a + b
            print('el resultado es: ',s)
            
        def resta(self):
            a, b = self.datos
            r = a - b
            print('el resultado es: ',r)
            
class raiz(Calculadora):
    def __init__(self):
        Calculadora.__init__(self,1)
        
    def cuadrada(self):
        import math
        a, = self.datos
        print('el resultado es: ',math.sqrt(a))
        
objeto = op_basicas()
print(issubclass(raiz,Calculadora))