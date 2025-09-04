# class Telefono:
#     def __init__(self):
#         pass
    
#     def llamar(self):
#         print('llamando...')
        
#     def ocupado(self):
#         print('ocupado...')
        
# class Camara:
#     def __init__(self):
#         pass
    
#     def fotografia(self):
#         print("Tomando fotos...")

# class Reproduccion:
#     def __init__(self):
#         pass
    
#     def reproduciondemusica(self):
#         print("reproduciendo musica")
        
#     def reproducirvideo(self):
#         print("reproducir un video...")
        
# class Smartphone(Telefono, Camara, Reproduccion):
#     def __del__(self):
#         print('telefono apagado')
        
# movil = Smartphone()
# print(movil.fotografia())


# f-strings

# fomart %
# curso = 'python'
# print('tutoriales de % s'%curso)

# str.format()
# nombre = 'victor'
# edad = 25
# print('que tal soy {} y mi edad es {} años.'.format(nombre, edad))
# print(f'que tal soy {nombre} y mi edad es {edad} años.')


#f-strings
# class Estudiantes:
#     def __init__(self, nombre, apellido, edad):
#         self.nombre = nombre
#         self.apellido = apellido
#         self.edad = edad
        
#     def __repr__(self):
#         return f"hola que tal soy {self.nombre} {self.apellido} y tengo {self.edad} años"
    
# nuevo_estudiante = Estudiantes('victor',"cruz",17)
# print(f"{nuevo_estudiante}")


# Clase y estatico
# class Pastel:
#     def __init__(self, ingredientes):
#         self.ingredientes = ingredientes
    
#     def __repr__(self):
#         return f'pastel({self.ingredientes !r})'
    
#     @classmethod
#     def Pastel_chocolate(cls):
#         return cls(['harina','leche','chocolate'])
    
#     @classmethod
#     def Pastel_vainilla(cls):
#         return cls(['harina','leche','vainilla'])
    
# print(Pastel.Pastel_chocolate())

import math
class Pastel:
    def __init__(self, ingredientes, tamaño):
        self.ingredientes = ingredientes
        self.tamaño = tamaño
        
    def __repr__(self):
        return (f"Pastel({self.ingredientes}, "f"{self.tamaño})")
    
    def area(self):
        return self.tamaño_area()
    
    @staticmethod
    def tamaño_area(A):
        return A * 2 * math.pi
    
nuevo_pastel = Pastel(['harina','azucar','leche','crema'],4)
print(nuevo_pastel.tamaño_area(4))