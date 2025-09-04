# clases y objetos 2

# class nombre:
#     pass

# victor = nombre()
# maria = nombre()

# objeto.atributo = valor

# victor.edad = 30
# victor.sexo = 'masculino'
# victor.pais = 'bolivia'

# maria.edad = 25
# maria.sexo = 'femenino'
# maria.pais = 'colombia'

# print(victor.edad)
# print(victor.pais)
# print(maria.edad)

# Metodos

# class Ropa:
#     def __init__(self):
#         self.marca = 'willow'
#         self.talla = 'M'
#         self.color = "rojo"
        
# camisa = Ropa()
# print(camisa.marca)
# print(camisa.talla)
# print(camisa.color)

# class Calculadora:
#     def __init__(self, n1, n2):
#         self.suma = n1 + n2
#         self.resta = n1 - n2
#         self.producto = n1 * n2
#         self.division = n1 / n2
        
# operacion = Calculadora(2,3)
# print(operacion.suma)
# print(operacion.resta)
# print(operacion.producto)
# print(operacion.division)

# Funciones para atributos

class Persona:
    edad = 27
    nombre = 'victor'
    pais = 'peru'
    
doctor = Persona()

# print("La edad es:" + doctor.edad)
# print('La edad es:' + getattr(doctor, 'edad'))
# print('El doctor tiene una edad?', hasattr(doctor,'edad'))
# setattr(doctor,'nombre','nuevo')
delattr(Persona, "pais")
print(doctor.edad)
print(doctor.nombre)
print(hasattr(doctor, 'pais'))
