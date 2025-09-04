# Polimorfismo

# class Animales:
#     def __init__(self, nombre):
#         self.nombre = nombre
        
#     def tipo_animal(self):
#         pass
    
# class Leon(Animales):
#     def tipo_animal(self):
#         print('animal salvaje')
        
# class Perro(Animales):
#     def tipo_animal(self):
#         print("animal domestico")
        
# nuevo_animal = Leon('Simba')
# nuevo_animal.tipo_animal()

# nuevo_animal2 = Perro('Rex')
# nuevo_animal.tipo_animal()



# Polimorfismo por funcion
# class Tomate:
#     def tipo(self):
#         print('vegetal')
    
#     def color(self):
#         print("rojo")
        
# class Manzana:
#     def tipo(self):
#         print("fruta")
    
#     def color(self):
#         print('verde')
        
# def funcion(objeto):
#     objeto.tipo()
#     objeto.color()
    
# nuevo_tomate = Tomate()
# funcion(nuevo_tomate)
# nuevo_tomate = Manzana()
# funcion(nuevo_tomate)



# Polimorfismo con metodo
# class Colombia:
#     def capital(self):
#         print('Bogota')
    
#     def idioma(self):
#         print('español')
        
# class Francia:
#     def capital(self):
#         print('Paris')
    
#     def idioma(self):
#         print('frances')
        
# colombiano = Colombia()
# frances = Francia()
# for pais in (colombiano, frances):
#     pais.capital()
#     pais.idioma()



# Polimorfismo con herencia
class Aves:
    def volar(self):
        print('La mayoria de las aves pueden volar pero algunas no')
        
class Aguila(Aves):
    def volar(self):
        print('las aguilas pueden volar')
        
class Gallina(Aves):
    def volar(self):
        print("la gallina no puede volar")
        
obj_ave = Aves()
obj_aguila = Aguila()
obj_gallina = Gallina()
obj_aguila.volar()
obj_ave.volar()
obj_gallina.volar()