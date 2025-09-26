# z = 5
# z += 2
# z *= 2
# z //= 2
# z -= 2
# z %= 2
# z= z ** 2
# z /= 2
# print(z)

# print("Where do you live?")
# location = input()
# print("So you live in " + location)

# diego=int('75')
# print(diego)

# help(pow)

# num1=input("Ponga un primer número: ")
# num2=input("Ponga un segundo número: ")
# suma=float(num1)+float(num2)
# print("El resultado de sumar " , str(num1) , " y " , str(num2) , " es " , str(suma))

# diego=10001
# descuento=1999
# if diego < 10000:
#     print("este man no ha gastado nada")
# elif diego > 10000 and descuento < 2000:
#     diego_total=diego-descuento
#     print("este man gastado mucho")
#     print("Total: " , str(diego_total))
# else:
#     print("Este man ha gastado exactamente eso")


# if, elif
# def es_divisible(n, d):
#     if d == 0:  # Si el divisor es 0, no podemos dividir
#         return "Error: No se puede dividir por 0."

#     if n % (2 * d) == 0:  # Si n es divisible entre 2d
#         return 2
#     elif n % d == 0:  # Si n es divisible entre d, pero no entre 2d
#         return 1
#     else:  # Si no es divisible ni por d ni por 2d
#         return 0

# # Ejemplo de uso
# resultado = es_divisible(40, 5)
# print(resultado)


# current = False

# if current:
#     current = True
#     print('Turning light off')

# if not current:
#     current = False
#     print('Turning light on')


# yo=130

# match yo:
#     case 100|200:
#         print('paila')
#     case 140|120:
#         print('Perfectirijillo')
#     case _:
#         print('Cualquiera paila')

# for i in range(10):
#     print('Estos son los números ', i)


# Listas y While

# favoritos = ['peliculas', 'música', 'videojuegos', 'arte']

# for elegir in favoritos:
#     print('Estas son las cosas que me gusta hacer ', elegir)


# favoritos = ['peliculas', 'música', 'videojuegos', 'arte']

# contar=0
# while contar < len(favoritos):
#     print('Me gustan estas cosas ' , favoritos[contar])
#     contar +=1


# favoritos = ['peliculas', 'música', 'videojuegos', 'arte']

# for idx, elegir in enumerate(favoritos):
#     print(idx, elegir)


# # Inicializamos el contador de números pares
# cuantos = 0

# # Inicializamos una variable para controlar el ciclo
# contador = 0

# Solicitar tres números al usuario y almacenarlos en una lista
# numeros = []
# while contador < 3:
#     numero = int(input(f"Digite el número {contador + 1}: "))
#     numeros.append(numero)
#     contador += 1


# # Reiniciamos el contador para usarlo en la validación de pares
# contador = 0

# # Bucle while para verificar cuántos números son pares
# while contador < 3:
#     if numeros[contador] % 2 == 0:  # Verifica si el número es par
#         cuantos += 1  # Incrementa el contador de números pares
#     contador += 1  # Avanza al siguiente número

# # Imprime el resultado final
# print("De los tres números digitados hay", cuantos, "pares.")


# Ejemplo de while
# mi_turno = False
# personas_adelante = 5

# while not mi_turno:  # Mientras mi_turno sea False
#     print(f"Hay {personas_adelante} personas delante de ti.")
#     personas_adelante -= 1  # Restar 1 en cada iteración

#     # Verificar si ya no quedan personas delante
#     if personas_adelante == 0:
#         mi_turno = True  # Cambia mi_turno a True para salir del bucle
#         print("Es tu turno.")


# Ejemplo de while con break
# favorites = ['Creme Brulee', 'Apple Pie', 'Churros', 'Tiramisú', 'Chocolate Cake']

# for dessert in favorites:
#     if dessert == 'Churros':
#         print('Yes one of my favorite desserts is', dessert)
#         break
# else:
#     print('No sorry, not a dessert on my list')


# Ejemplo de while con continue
# favorites = ['Creme Brulee', 'Apple Pie', 'Churros', 'Tiramisú', 'Chocolate Cake']

# for dessert in favorites:
#     if dessert == 'Churros':
#         continue
#     print('Other desserts I like are', dessert)

# se puede usar instrucciones de control: pass, continue y break
# continue: Salta a la siguiente iteración del bucle.
# break: Sale completamente del bucle.
# pass: No hace nada, pero per3ite que el bucle siga funcionando normalmente.


# outer loop
# for i in range(2):
# ##########inner loop
#     for j in range(2):
#         print(0, end ="-")
# print('')


# num_list = [33,42,5,66,77,22,16,79,36,62,78,43,88,39,53,67,89,11]

# ordenada=sorted(num_list)

# for i in ordenada:
#     print(i)

# for idx, i in enumerate(ordenada):
#     print(idx,i)

# for seleccionar in ordenada:
#     if seleccionar > 45:
#         print('toma tus 45 ', seleccionar)
#         break
# else:
#     print('No hay tal dato')

# for idx, num in enumerate(num_list):
#     if num == 36:
#      print("Número 36 encontrado en la posición:", idx)


# Funciones:
# def calc_t_i (factura,impuestos):
#     return (factura*impuestos) / 100

# def obtener_datos():
#     num1=float(input('Primer numero '))
#     num2=float(input('Segundo número '))
#     return num1,num2

# impuestos,factura = obtener_datos()

# print('EL total es ', calc_t_i(factura,impuestos))


# Scope:

# miglobal=10

# def fn1():
#     local=5
#     print('Alcance global', miglobal)

# fn1()


# def get_total(a, b):
#     total = a + b

#     def double_it():
#         double = total * 2
#         print(double)

#     return double_it  # Retorna la función double_it

# # Ahora puedes llamar a double_it() desde fuera
# doble_func = get_total(5, 3)
# doble_func()  # Llama a la función double_it y se imprimirá el doble


# Listas[], Duplas(), Sets {}
# list=[1,[2,3],4]
# print(*list, sep="-")

# list.insert(1, 16)
# print(*list, sep="-")

# list.append(7)
# print(*list, sep="-")

# list.pop(3)
# print(*list, sep="-")

# del list[1]
# print(list)

# list[0]=34
# print(list)

# myset={12,2,3,4}
# myset2={4,8,3,9,10}

# print(myset.union(myset2))
# print(myset|myset2)

# print(myset.intersection(myset2))
# print(myset & myset2)

# print(myset.difference(myset2))
# print(myset2-myset)


# Diccionario
# conjunto={42:'algo2',3:'algotres','nombre':'diego'}
# # del(conjunto[42])
# # print(conjunto['nombre'])

# for key,llave in conjunto.items():
#     print(key,llave)


# Args

# def suma (*args):
#     sum=0
#     for iter in args:
#         sum += iter
#     return sum
# print(suma(3,4,5))

# def imprimir_info(*args):
#     for valor in args:
#         print(valor)

# # Llamada a la función con varios argumentos de palabra clave
# imprimir_info('juan', 'diego', 'madrid')


# numeros = [1, 2, 3, 4, 5]
# i = 0
# while i < len(numeros):
#     print(numeros[i])
#     i += 1

# contrasena = 0
# while contrasena != "1234":
#     contrasena = input("Introduce la contraseña: ")
# print("Acceso concedido")


# kwargs - keyword arguments

# def imprimir_info(**kwargs):
#     for clave, valor in kwargs.items():
#         print(f"{clave}: {valor}")

# # Llamada a la función con varios argumentos de palabra clave
# imprimir_info(1,2,3)


# employee_dict = {
#     12345: {
#         "id": "12345",
#         "name": "John",
#         "department": "Kitchen"
#     },
#     12458: {
#         "id": "12458",
#         "name": "Paul",
#         "department": "House Floor"
#     }
# }

# def get_employee_from_dict(id):
#     return employee_dict[id];


# print(get_employee_from_dict(12458));


# Excepciones
# def dividir(a,b):
#     return (a/b)

# try:
#     intento=dividir(40,0)
# except:
#     print('Algo salió mal')

# try:
#     intento=dividir(40,0)
# except Exception as error:
#     print('Algo salió mal, ', error)
#     print(error.__class__) # Para acceder al nombre de la excepción

# try:
#     intento=dividir(40,0)
# except ZeroDivisionError as error:
#     print(error, 'No se puede divivir por cero') # ütil para dar info del error exacto en caso de que ocurra


# Trabajar con archivos
# file = open('test.txt', mode='r')

# # Lee el contenido del archivo
# contenido = file.read()

# # Imprime el contenido en la terminal
# print(contenido)

# Cierra el archivo después de leerlo
# file.close()


# Try Except
# try:
#     with open('algo/test.txt', 'a') as archivo:
#         archivo.writelines(['\n- Hola como tas','\n- Yo bien y tu', '\n- Ahi maso'])
# except FileNotFoundError as e:
#     print('Paila ese directorio no existe parce', e)

# with open('test.txt', 'r') as archivo:
#     file=archivo.readlines()
#     print(len(file))

#     for lineas in file:
#         print(lineas)

# import random
# archivo = open('petnames.txt', 'r')
# mascotas = archivo.read()
# convertir_en_lista_mascotas = mascotas.split('\n')
# print(random.choice(convertir_en_lista_mascotas))


# with open('names.txt', 'r') as file:
#     lines = file.readlines()
# print(lines)


# import math

# def area_triangulo(s1, s2, s3):
#     # Calculamos el semi-perímetro
#     s = (s1 + s2 + s3) / 2

#     # Usamos la fórmula de Herón para el área
#     area = math.sqrt(s * (s - s1) * (s - s2) * (s - s3))

#     # Retornamos el área redondeada a una cifra decimal
#     return round(area, 1)

# # Ejemplo de uso
# resultado = area_triangulo(3, 4, 5)
# print("El área del triángulo es:", resultado)

# def calcular_cambio(cambio):
#     monedas_500 = cambio // 500
#     cambio %= 500

#     monedas_200 = cambio // 200
#     cambio %= 200

#     monedas_100 = cambio // 100
#     cambio %= 100

#     monedas_50 = cambio // 50
#     cambio %= 50

#     return f"{monedas_500},{monedas_200},{monedas_100},{monedas_50}"

# resultado = calcular_cambio(1450)
# print(resultado)


# Reto horas de vuelo Salida y llegada

# def calcular_horario_llegada(hora_salida, minuto_salida, segundo_salida, duracion_horas, duracion_minutos, duracion_segundos):
#     # Sumar los segundos
#     segundos_totales = segundo_salida + duracion_segundos
#     minutos_extra = segundos_totales // 60  # Cuántos minutos extra por segundos
#     segundos_llegada = segundos_totales % 60  # Segundos que quedan después del desbordamiento

#     # Sumar los minutos
#     minutos_totales = minuto_salida + duracion_minutos + minutos_extra
#     horas_extra = minutos_totales // 60  # Cuántas horas extra por minutos
#     minutos_llegada = minutos_totales % 60  # Minutos que quedan después del desbordamiento

#     # Sumar las horas
#     horas_totales = hora_salida + duracion_horas + horas_extra
#     horas_llegada = horas_totales % 24  # Asegurarse de que las horas estén en formato 24h

#     # Formatear la salida como "HH:mm:ss"
#     return f"{horas_llegada}:{minutos_llegada}:{segundos_llegada}"

# # Ejemplo de uso:
# hora_salida = 22
# minuto_salida = 45
# segundo_salida = 30
# duracion_horas = 2
# duracion_minutos = 30
# duracion_segundos = 45

# print(calcular_horario_llegada(hora_salida, minuto_salida, segundo_salida, duracion_horas, duracion_minutos, duracion_segundos))
# # Salida esperada: 1:16:15


# Reto masa corporal
# def calcular_BMI(peso_lb,altura_inch):
#     # Convertir el peso de libras a kilogramos
#     peso_kg = peso_lb * 0.45

#     # Convertir la altura de pulgadas a metros
#     altura_metros = altura_inch * 0.025

#     # Calcular el BMI usando la fórmula BMI = peso / (altura^2)
#     bmi = peso_kg / (altura_metros ** 2)

#     # Retornar el BMI redondeado a dos decimales
#     return round (bmi,2)

# # Ejemplo de uso
# resultado = calcular_BMI(150, 65)  # Peso en libras y altura en pulgadas
# print("El índice de masa corporal (BMI) es:", resultado)


# Recursión
# def string_reverse(str):
#     if len(str) == 0:
#         return str
#     else:
#         return string_reverse(str[1:]) + str[0]

# str = "reversal"
# reverse = string_reverse(str)
# print(reverse)


# otro ejemplo de recursión
# def sum(n):
#    if n == 1:
#        return 0
#    return n + sum(n-1)

# a = sum(2)
# print(a)

# Map
# menu=['Expreso','Capuchino','Latte','Cortado','Americano','Mocha']

# def encontrar_coincidencia_cafe(cafe):
#     if cafe[0] == 'C':
#         return cafe
#     print(cafe)

# usar_mapa_cafe= map(encontrar_coincidencia_cafe, menu)
# print(usar_mapa_cafe)
# for x in usar_mapa_cafe:
#     print(x)

# Filtro
# menu=['Expreso','Capuchino','Latte','Cortado','Americano','Mocha']

# def encontrar_coincidencia_cafe(cafe):
#     if cafe[0] == 'C':
#         return cafe

# usar_mapa_cafe= filter(encontrar_coincidencia_cafe, menu)
# print(usar_mapa_cafe)
# for x in usar_mapa_cafe:
#     print(x)


# Comprensión de listas
# data = [2,3,5,7,11,13,17,19,23,29,31]

# # Ex1: List comprehension: updating the same list
# data = [x+3 for x in data]
# print("Updating the list: ", data)

# # Ex2: List comprehension: creating a different list with updated values
# new_data = [x*2 for x in data]
# print("Creating new list: ", new_data)

# # Ex3: With an if-condition: Multiples of four:
# fourx = [x for x in new_data if x%4 == 0 ]
# print("Divisible by four", fourx)

# # Ex4: Alternatively, we can update the list with the if condition as well
# fourxsub = [x-1 for x in new_data if x%4 == 0 ]
# print("Divisible by four minus one: ", fourxsub)

# # Ex5: Using range function:
# nines = [x for x in range(100) if x%9 == 0]
# print("Nines: ", nines)


# a = [[96], [69]]

# print("".join (list (map (str, a))))

# z = ["alpha"," bravo"," charlie"]
# new_z = [i[0] *2 for i in z]
# print (new_z)

# a = [[96], [69]]

# # Extraemos los elementos de las sublistas y los convertimos en cadenas.
# flatten_list = [str(num) for sublist in a for num in sublist]

# # Unimos los elementos en una sola cadena, separados por un espacio (o cualquier otro separador)
# print(' '.join(flatten_list))


# Programación Orientada a Objetos
# Ejemplo Crear una instancia de la clase (poner "self" obligatorio)
# class Divv:
#     def func(self, a, b):
#         dividir = a / b
#         return dividir

# # Crear una instancia de la clase (Crear un objeto) (Obligatorio)
# divisor = Divv()

# # Llamar al método pasando los parámetros (Obligatorio)
# resultado = divisor.func(10, 2)
# print(resultado)  # Salida: 5.0


# Ejemplo Atributos e Instancias
# class Coche:
#     def __init__(self, marca, modelo, color):
#         self.marca = marca  # Inicializa el atributo 'marca'
#         self.modelo = modelo  # Inicializa el atributo 'modelo'
#         self.color = color  # Inicializa el atributo 'color'

#     def detalles(self):
#         return f"El coche es un {self.marca} {self.modelo} de color {self.color}"

# # Crear una instancia de la clase Coche
# mi_coche = Coche("Toyota", "Corolla", "Rojo")

# # Llamar al método 'detalles' que utiliza los atributos inicializados por el constructor
# print(mi_coche.detalles())  # Salida: "El coche es un Toyota Corolla de color Rojo"


# Ejemplo Perro
# class Perro:
#     def __init__(self, nombre, raza):
#         # Atributos que se inicializan con el constructor
#         self.nombre = nombre
#         self.raza = raza

# # Crear una instancia de la clase Perro
# mi_perro = Perro("Pipo", "Labrador")

# # Acceder a los atributos inicializados por el constructor
# print(mi_perro.nombre)  # Salida: "Pipo"
# print(mi_perro.raza)    # Salida: "Labrador"


# Ejercicio clase
# class MyFirstClass:
#     print('Quién escribió esto?')
#     index = 'Author-Book'

#     def hand_list(self, philosopher, book):
#         print(MyFirstClass.index)
#         print(philosopher,'wrote tthe book',book)

# b_f =  MyFirstClass()

# b_f.hand_list('Sun Tzu','The Art Of War')


# Ejercicio __init__
# class Cajero:
#     def __init__(self, cliente, estado, cantidad):
#         self.cliente = cliente
#         self.estado = estado
#         self.cantidad = cantidad

#     def estado_pago(self):
#         self.estado = 'si'

#     def caja(self):
#         if self.estado == 'si':
#             return self.cliente, 'ha pagado', self.cantidad
#         else:
#             return self.cliente, 'no ha pagado'

# diego = Cajero('Diego','no',300)
# camilo = Cajero('Camilo','si',200)

# print(*diego.caja(), '\n',*camilo.caja())


# Herencia
# class Employees:
#     def __init__(self, name, last) -> None:
#         self.name = name
#         self.last = last

# class Supervisors(Employees):
#     def __init__(self, name, last, password) -> None:
#         super().__init__(name, last)
#         self.password = password

# class Chefs(Employees):
#     def leave_request(self, days):
#         return "May I take a leave for " + str(days) + " days"

# adrian = Supervisors("Adrian" , "A", "apple")

# emily = Chefs("Emily" , "E")
# juno = Chefs("Juno" , "J")

# print(emily.leave_request(3))
# print(adrian.password)
# print(emily.name)


# super()
# class Parent:
#     def __init__(self, name):
#         self.name = name

# class Child(Parent):
#     def __init__(self, name, age):
#         super().__init__(name)  # Llama al constructor de Parent
#         self.age = age

# child = Child("Alice", 10)
# print(child.name)  # Alice (heredado de Parent)
# print(child.age)   # 10 (de Child)


# Ej. Llama al constructor __init__
# class Fruit():
#     def __init__(self, fruit):
#         print('Fruit type: ', fruit)


# class FruitFlavour(Fruit):
#     def __init__(self):
#         super().__init__('Apple')
#         print('Apple is sweet')

# apple = FruitFlavour()


# ########## isinstance, issubclass
# class A:
#     pass
# class B(A):
# 	pass

# b = B()
# print(isinstance(b,B))
# print(issubclass(B,A))


# Ejemplo herencias
# class A:
#    def __init__(self, c):
#        print("---------Inside class A----------")
#        self.ac = c
#    print("Print inside A.")

#    def alpha(self):
#        varc = self.ac + 1
#        return varc

# print(dir(A))
# print("Instantiating A..")
# a = A(1)
# print(a.alpha())

# class B:
#    def __init__(self, a):

#        print("---------Inside class B----------")
#        self.sa = a

# print(a.alpha())
# d = 5
# print(d)
# print(a)

# print("Instantiating B..")
# b = B(a)
# print(a)


# Métodos abstractos
# from abc import ABC, abstractmethod

# class Vehiculo(ABC):
#     @abstractmethod
#     def arrancar(self):
#         pass

#     @abstractmethod
#     def acelerar(self):
#         pass

#     @abstractmethod
#     def detener(self):
#         pass

# class Auto():
#     def arrancar(self):
#         print("El auto arranca con una llave")

#     def acelerar(self):
#         print("El auto acelera con pedal")

#     def detener(self):
#         print("El auto frena con el freno")

# class Moto():
#     def arrancar(self):
#         print("La moto arranca con botón")

#     def acelerar(self):
#         print("La moto acelera con el puño del manillar")

#     def detener(self):
#         print("La moto se detiene con el freno de mano")

# # Crear objetos de Auto y Moto
# auto = Auto()
# moto = Moto()

# auto.arrancar()
# moto.detener()


# ######## Método de Clase y Método de Instancia
# ## De Instancia:
# class Coche:
#     cantidad_coches = 10  # Atributo de clase

#     def __init__(self, modelo):
#         self.modelo = modelo
#         Coche.cantidad_coches += 1

# ## De clase:
#     @classmethod
#     def contar_coches(cls):
#         return f"Hay {cls.cantidad_coches} coches creados"  # Accede al atributo de la clase

# print(Coche.contar_coches())


# Ejemplo método abstracto bancos

# from abc import ABC, abstractmethod
# class Banco(ABC):
#     def basicinfo(self):
#         print ('This is a generic bank')
#         return f"Banco Genérico:0"

#     @abstractmethod
#     def withdraw(self,cantidad):
#         pass

# class Swiss(Banco):
#     def __init__(self):
#         self.bal = 1000

#     def Basicinfo(self):
#         print ('This is the swiss bank')
#         return f"Banco Suizo:{self.bal}"

#     def withdraw(self,cantidad):
#         if cantidad > self.bal:
#             print('Fondos insuficientes')
#             return self.bal
#         else:
#             self.bal -= cantidad
#             print(f"Monto retirado: {cantidad}")
#             print(f"Nuevo balance: {self.bal}")
#             return self.bal

# banco_suizo = Swiss()

# print(banco_suizo.Basicinfo())

# banco_suizo.withdraw(200)
# banco_suizo.withdraw(900)
# banco_suizo.withdraw(1000)


# Ámbito de Alcances

# def d():
#     animal = "elephant"
#     def e():
#         nonlocal animal
#         animal = "giraffe"
#         print("Inside nested function: " + animal)

#     e()
#     print("Before calling function: " + animal)
#     print("After nested function: " + animal)

# animal = "camel"

# d()
# print("Global animal: " + animal)


# Función reload, recargas dinámicas

# filechanges.py:
# import os

# def print_changes():
#     contents = os.listdir(r'C:\Users\Madecraft Author\Programs')
#     print("Current directory contents:")
#     print(contents)

# ###### reloads.py:
# import importlib
# import filechanges

# def changes():
#     try:
#         importlib.reload(filechanges)
#         filechanges.print_changes()
#     except :
#         pass

# for i in range(5):
#     changes ()
#     input("Hit enter to reload ... ")


# Ejercicio condicionales
# En el taller de regalos de Santa Claus, el CTE (Chief Technology Elf) ha decidido implementar un nuevo sistema de clasificación de regalos, para facilitar su organización. Cada paquete tiene ahora un identificador numérico único. El identificador es un número entero entre 100 y 999 y sirve para clasificar los regalos de la siguiente manera.
# Si el número es palíndromo e impar, el regalo corresponde a una niña.
# Si el número es palíndromo y par, el regalo corresponde a un niño.
# Si el número es par pero no es palíndromo, el regalo corresponde a un hombre.
# Si el número es impar pero no es palíndromo, el regalo corresponde a una mujer.
# Escriba una función que ayude al CTE a calcular, dado un identificador único de regalo, a qué tipo de persona corresponde dicho regalo.

# Mi resultado
# def identificador(numero):
#     return 100 < numero < 999

# def clasificar_regalo(numero):

#     if not identificador(numero):
#         return "Número fuera de rango. Debe ser entre 100 y 999."

#     numero_str = str(numero)
#     if (numero_str == numero_str[::-1]) and (numero % 2 == 0):
#         return 'Niño'
#     if (numero_str == numero_str[::-1]) and (numero % 2 != 0):
#         return 'Niña'
#     if (numero_str != numero_str[::-1]) and (numero % 2 == 0):
#         return 'Hombre'
#     if (numero_str != numero_str[::-1]) and (numero % 2 != 0):
#         return 'Mujer'

# id_numero = int(input('Introduzca el identificador de regalo: '))
# regalo = clasificar_regalo(id_numero)
# print('El regalo es para ', regalo)

# ######### Resultado optimizado
# def clasificar_regalo(numero):

#     if not identificador(numero):
#         return "Número fuera de rango. Debe ser entre 100 y 999."

#     numero_str = str(numero)  # Convertir el número a cadena
#     es_palindromo = (numero_str == numero_str[::-1])  # Verificar si es palíndromo
#     es_par = (numero % 2 == 0)  # Verificar si es par

#     if es_palindromo:
#         return 'Niña' if not es_par else 'Niño'
#     else:
#         return 'Mujer' if not es_par else 'Hombre'

# id_numero = int(input('Introduzca el identificador de regalo: '))
# regalo = clasificar_regalo(id_numero)
# print('El regalo es para', regalo)


# def movimiento_robot(orientacion_actual, giro_1, giro_2, giro_3):
#     # Lista de puntos cardinales en orden circular
#     puntos_cardinales = ["N", "E", "S", "W"]

#     # Encontrar el índice inicial de la orientación
#     indice_actual = puntos_cardinales.index(orientacion_actual)

#     # Función para procesar un giro
#     def procesar_giro(indice, giro):
#         if giro == "L":  # Girar a la izquierda
#             return (indice - 1) % 4  # Retroceder en la lista circular
#         elif giro == "R":  # Girar a la derecha
#             return (indice + 1) % 4  # Avanzar en la lista circular
#         elif giro == "H":  # Media vuelta
#             return (indice + 2) % 4  # Saltar 2 pasos adelante
#         elif giro == ".":  # Mantener la orientación
#             return indice  # No cambiar el índice
#         else:
#             raise ValueError("Comando no válido")  # Validar comandos inesperados

#     # Aplicar los giros en secuencia
#     indice_actual = procesar_giro(indice_actual, giro_1)
#     indice_actual = procesar_giro(indice_actual, giro_2)
#     indice_actual = procesar_giro(indice_actual, giro_3)

#     # Devolver la orientación final
#     return puntos_cardinales[indice_actual]

# orientacion_inicial = "S"
# giro_1 = "L"
# giro_2 = "H"
# giro_3 = "."

# resultado = movimiento_robot(orientacion_inicial, giro_1, giro_2, giro_3)
# print("El robot termina mirando hacia:", resultado)


# Formateo de cadenas
# n1 = 4
# n2 = 5
# s3 = "2 ** 10 = {0} y {1} * {2} = {3:.3f}".format(2 ** 10, n1, n2, n1*n2)

# print(s3)


# Tests (Pruebas) en Python

# Se probarán las siguientes funciones de suma:

# ##### El archivo de tests debe contener:

# --------inicio archivo base-----------
# def sumar (h, j):
#     return h + j

# def restar (h, j):
#     return h - j
# --------fin archivo base-----------

# ---------inicio archivo de pruebas--------
# import helloworld
# import pytest #No olvidar instalar este paquete

# def test_sumar():
#     assert helloworld.sumar(1, 2) == 3

# def test_restar():
#     assert helloworld.restar(1, 2) == -1
# ---------fin archivo de pruebas--------

# En terminal: py -m pytest helloworld.py

# Nomenclatura
# Agregue el sufijo 'test_' al archivo que se debe probar.
# Agregue el sufijo 'test_' a las funciones que se van a probar.

# Ejecutar pytest
# Este es el comando que se debe ejecutar en el indicador de la Terminal:
# Python3 -m pytest test_file.py

# Método alternativo
# py.test buscará la palabra clave "test" y ejecutará las pruebas sobre esos archivos y funciones automáticamente.
# py.test test_file.py

# Cuando ejecute pytest para una función específica, agregue :: para ejecutar una función específica en un archivo determinado.


# Ejemplo expresión generadora
# nombres = ["juan", "pedro", "ana"]
# print(any(nombre.startswith("w") for nombre in nombres))  # True, porque "pedro" empieza con "p"

# Función para contar materias favoritas
# def conteo_de_materias(nombre_materia_1, nombre_materia_2, nombre_materia_3):
#     # Lista de palabras clave que le gustan a Pedro
#     palabras_clave = ["programacion", "matematica", "filosofia", "literatura"]

#     # Función para verificar si una materia contiene alguna palabra clave
#     def es_materia_favorita(materia):
#         return any(palabra in materia for palabra in palabras_clave)

#     # Contar cuántas materias son de su agrado
#     return sum(es_materia_favorita(materia) for materia in [nombre_materia_1, nombre_materia_2, nombre_materia_3])

# # Ejemplo de uso
# print(conteo_de_materias("programacion avanzada", "historia del arte", "filosofia moderna"))  # Salida: 2
# print(conteo_de_materias("quimica organica", "biologia", "fisica"))  # Salida: 0


# Buscar cuantas veces se repite un número
# def contar_digitos(numero):
#     # Crear un diccionario para contar la frecuencia de cada dígito
#     conteo = {str(digito): 0 for digito in range(10)}

#     # Convertir el número en cadena y contar los dígitos
#     for digito in str(numero):
#         conteo[digito] += 1

#     return conteo

# # Ejemplo de uso
# numero = 2243
# resultado = contar_digitos(numero)
# print(resultado)


# Otra forma de encontrar un número repetido en una cadena
# def contar_un_digito(numero, digito_buscado):
#     return str(numero).count(str(digito_buscado))

# # Ejemplo de uso
# print(contar_un_digito(2243, 3))  # Salida esperada: 2


# Buscar cuantas veces se repite un número (simplificado con Counter)
# from collections import Counter

# def contar_digitos(numero):
#     return dict(Counter(str(numero)))

# print(contar_digitos(2243))


# def picas_y_fijas(numero_secreto, intento):
#     # Convertir ambos números a listas para facilitar la comparación
#     secreto_str = list(str(numero_secreto))
#     intento_str = list(str(intento))

#     # Inicializar contadores de picas y fijas
#     fijas = 0
#     picas = 0

#     # Marcar los dígitos que ya se han contado como fijas
#     usados_secreto = [False] * 4
#     usados_intento = [False] * 4

#     # Verificar fijas (dígitos en la posición correcta)
#     for i in range(4):
#         if secreto_str[i] == intento_str[i]:
#             fijas += 1
#             usados_secreto[i] = True
#             usados_intento[i] = True

#     # Verificar picas (dígitos correctos en la posición incorrecta)
#     for i in range(4):
#         if not usados_intento[i]:  # Solo considerar si no es una fija
#             for j in range(4):
#                 if not usados_secreto[j] and intento_str[i] == secreto_str[j]:
#                     picas += 1
#                     usados_secreto[j] = True  # Marcar como usado
#                     break

#     # Retornar el resultado en un diccionario
#     return {"PICAS": picas, "FIJAS": fijas}


# # Ejemplo de uso
# resultado = picas_y_fijas(5674, 6574)
# print(resultado)  # Salida esperada: {'PICAS': 2, 'FIJAS': 1}


# Diccionario par clave y valor

# def quienes_en_riesgo(est1:dict, est2:dict, est3:dict,est4:dict)->dict:
#     en_riesgo = {}

#     if est1['promedio'] < 3.4:
#         en_riesgo[est1['codigo']] = est1['promedio']
#     if est2['promedio'] < 3.4:
#         en_riesgo[est2['codigo']] = est2['promedio']
#     if est3['promedio'] < 3.4:
#         en_riesgo[est3['codigo']] = est3['promedio']
#     if est4['promedio'] < 3.4:
#         en_riesgo[est4['codigo']] = est4['promedio']

#     return en_riesgo

# #PROGRAMA PRINCIPAL
# e_1 = {'nombre' : 'Lina', 'codigo' : '2020101234' , 'genero' : 'femenino',
# 'carrera': 'Sistemas' , 'promedio' : 4.78, 'ssc' : 2}
# e_2 = {'nombre' : 'Laura', 'codigo' : '2020105678', 'genero' : 'femenino' ,
# 'carrera': 'Civil', 'promedio' : 3.29, 'ssc' : 2}
# e_3 = {'nombre' : 'Felipe' , 'codigo' :'2020109012', 'genero': 'masculino' ,
# 'carrera': 'Sistemas', 'promedio' : 4.9, 'ssc' : 2}
# e_4 = {'nombre' : 'Carlos', 'codigo' : '2020103456' , 'genero' :'masculino' ,
# 'carrera': 'Economia', 'promedio' : 3.2, 'ssc' : 2}

# riesgo = quienes_en_riesgo(e_1,e_2,e_3,e_4)

# print(riesgo)


# Ejercicio
# def mejor_del_salon(estudiante1, estudiante2, estudiante3, estudiante4, estudiante5):
#     estudiantes = [estudiante1, estudiante2, estudiante3, estudiante4, estudiante5]
#     mejor_promedio = -1  # Inicializamos con un valor muy bajo para comparar
#     mejor_estudiante = ''

#     for est in estudiantes:
#         # Extraemos las calificaciones ignorando el nombre
#         calificaciones = [v for k, v in est.items() if k.lower() != 'nombre']
#         promedio = sum(calificaciones) / len(calificaciones)

#         # Verificamos si este promedio es mejor o si hay un empate
#         if promedio > mejor_promedio:
#             mejor_promedio = promedio
#             mejor_estudiante = est['nombre']
#         elif promedio == mejor_promedio:
#             # En caso de empate, elegimos el nombre que sea alfabéticamente menor
#             if est['nombre'].lower() < mejor_estudiante.lower():
#                 mejor_estudiante = est['nombre']

#     return mejor_estudiante


# # Datos de prueba
# est1 = {'nombre': 'Diego', 'Matemáticas': 4, 'Español': 3, 'Ciencias': 5, 'Literatura': 4.5, 'Arte': 3.8}
# est2 = {'nombre': 'Carlos', 'Matemáticas': 3, 'Español': 2, 'Ciencias': 3.6, 'Literatura': 4.2, 'Arte': 3.6}
# est3 = {'nombre': 'Andrea', 'Matemáticas': 4.2, 'Español': 3.2, 'Ciencias': 4.9, 'Literatura': 4, 'Arte': 3}
# est4 = {'nombre': 'Pepe', 'Matemáticas': 3, 'Español': 4, 'Ciencias': 3.7, 'Literatura': 3.9, 'Arte': 5}
# est5 = {'nombre': 'Pedro', 'Matemáticas': 5, 'Español': 4.1, 'Ciencias': 5, 'Literatura': 4.2, 'Arte': 4.3}

# print(mejor_del_salon(est1, est2, est3, est4, est5))


# def duracion_promedio_peliculas(p1: dict, p2: dict, p3: dict, p4: dict, p5: dict) -> str:

#     peliculas = [p1, p2, p3, p4, p5]
#     duracion_total = 0

#     for pelicula in peliculas:
#         duracion_total += pelicula['duracion']

#     duracion_promedio = duracion_total // len(peliculas)
#     horas = duracion_promedio // 60
#     minutos = duracion_promedio % 60
#     return f"{horas:02}:{minutos:02}"

# # Lista de películas
# peliculas = [
#     {'nombre': 'Casa Blanca', 'genero': 'Drama', 'duracion': 120, 'anio': 1948, 'clasificacion': '18+', 'hora': 1430, 'dia': 'Martes'},
#     {'nombre': 'El Padrino', 'genero': 'Crimen, Drama', 'duracion': 177, 'anio': 1972, 'clasificacion': '18+', 'hora': 2000, 'dia': 'Jueves'},
#     {'nombre': 'La Lista de Schindler', 'genero': 'Biografía, Drama, Historia', 'duracion': 195, 'anio': 1993, 'clasificacion': '16+', 'hora': 1830, 'dia': 'Lunes'},
#     {'nombre': 'El Señor de los Anillos: La Comunidad del Anillo', 'genero': 'Aventura, Fantasía', 'duracion': 178, 'anio': 2001, 'clasificacion': '13+', 'hora': 1500, 'dia': 'Sábado'},
#     {'nombre': 'Pulp Fiction', 'genero': 'Crimen, Drama', 'duracion': 168, 'anio': 1994, 'clasificacion': '18+', 'hora': 2100, 'dia': 'Viernes'}
# ]

# print(duracion_promedio_peliculas(peliculas[0], peliculas[1], peliculas[2], peliculas[3], peliculas[4]))


# Comprensión de listas

# def buscar_elemento(entrada:list,buscado:int)->int:
#     return entrada.index(buscado) if buscado in entrada else -1

# print(buscar_elemento([4, 2, 7, 3, 7, 8], 7))
# print(buscar_elemento([1, 2, 3, 4], 5))


# ## [expresión for variable in iterable if condición]
# def buscar_todas_las_posiciones(entrada: list, buscado: int) -> list:
#     return [i for i, num in enumerate(entrada) if num == buscado]

# # Ejemplo de uso
# print(buscar_todas_las_posiciones([4, 2, 7, 3, 7, 8], 7))
# print(buscar_todas_las_posiciones([1, 2, 3, 4], 5))

# Otro Ejemplo:
# frutas = ["manzana", "pera", "uva", "banana"]

# ## Mismo for de compresión de listas, pero el normal:
# for i, fruta in enumerate(frutas):
#     print(i, fruta)

# ### Equivalente al de arriba pero con compresión de listas
# [print(i, fruta) for i, fruta in enumerate(frutas)]

# Otro ejemplo con any:
# res=any(fruta == "manzana" for _, fruta in enumerate(frutas))
# print(res)


# Otro ejemplo con for in
# def calcular_estadisticas_tarea(estudiantes_tareas, nombre_tarea):
#     notas = {estudiante: datos[nombre_tarea] for estudiante, datos in estudiantes_tareas.items() if nombre_tarea in datos}

#     if not notas:
#         return {"mayor": None, "mejor": None, "menor": None, "peor": None, "promedio": 0, "cantidad": 0, "total": 0}

#     mayor = max(notas.values())
#     menor = min(notas.values())
#     mejor = min([estudiante for estudiante, nota in notas.items() if nota == mayor])
#     peor = min([estudiante for estudiante, nota in notas.items() if nota == menor])
#     total = sum(notas.values())
#     cantidad = len(notas)
#     promedio = total / cantidad

#     return {"mayor": mayor, "mejor": mejor, "menor": menor, "peor": peor, "promedio": promedio, "cantidad": cantidad, "total": total}

# # Ejemplo de uso
# estudiantes_tareas = {
#     "Roberto": {"Tarea 1": 80, "Tarea 2": 90},
#     "Ana": {"Tarea 1": 95},
#     "Luis": {"Tarea 1": 70, "Tarea 2": 85},
# }

# print(calcular_estadisticas_tarea(estudiantes_tareas, "Tarea 1"))


# Ejempolo lambda
# def producto_mas_barato(catalogo:dict)->str:
#     regalo = min(catalogo.keys(), key=lambda r: catalogo[r])
#     baratija = min(catalogo.values())

#     if baratija > 10000:
#         return f'Ver Peli'
#     else:
#         return f'Comprar: {regalo}'

# catalogo = {
#     "bolso": 50000,
#     "jabon": 3000,
#     "chichigua": 3000,
#     "cena": 20000,
#     "anillo": 5000
# }

# print(producto_mas_barato(catalogo))


# matriz = [[1,2,3,4], [5,6,7,8], [9,10,11,12], [13,14,15, 16] ]

# def funcion(matriz: list) -> int:
#     suma = 0
#     for i in range (0, len(matriz)):
#         for j in range (i, len(matriz[0])):
#             suma = suma + matriz[i] [j]
#     return suma

# print(funcion(matriz))


# from collections import Counter

# def letra_mas_comun(cadena: str) -> str:
#     # Filtrar solo letras, ignorando espacios, puntos y comas
#     letras = [c for c in cadena if c.isalpha()]

#     # Contar la frecuencia de cada letra
#     conteo = Counter(letras)

#     # Encontrar la máxima frecuencia
#     max_frecuencia = max(conteo.values())

#     # Filtrar las letras con la máxima frecuencia
#     letras_mas_comunes = [letra for letra, freq in conteo.items() if freq == max_frecuencia]

#     # Retornar la letra alfabéticamente posterior
#     return max(letras_mas_comunes)

# # Ejemplo de uso
# cadena = "AAABBBCCC, DDD EEE!"
# print(letra_mas_comun(cadena))  # Debería imprimir 'E' si hay empate entre varias letras.


# def listar_aeropuertos_sin_salida(vuelos):
#     aeropuertos_llegada = set()
#     aeropuertos_salida = set()

#     for info in vuelos.values():
#         aeropuertos_salida.add(info["origen"])
#         aeropuertos_llegada.add(info["destino"])

#     # Obtener aeropuertos que recibieron vuelos pero no tienen salidas
#     return list(aeropuertos_llegada - aeropuertos_salida)


# Sumar Tuplas con zip()
# def suma_vectorial(vector_1: tuple, vector_2: tuple) -> tuple:
#     # Verificar que los vectores tengan exactamente 3 elementos
#     if len(vector_1) != 3 or len(vector_2) != 3:
#         raise ValueError("Los vectores deben tener exactamente 3 componentes.")

#     # Sumar los elementos de cada vector usando zip
#     return tuple(a + b for a, b in zip(vector_1, vector_2))

# # Ejemplo de uso
# v1 = (1.2, 3.4, 5.6)
# v2 = (6.7, 8.9, 1.0)
# resultado = suma_vectorial(v1, v2)
# print(resultado)  # Salida: (7.9, 12.3, 6.6)


# Programa para imágenes

# import matplotlib.image as mpimg
# import matplotlib.pyplot as plt
# import numpy as np

# def cargar_imagen(ruta_imagen: str)-> list:

#     imagen = mpimg.imread(ruta_imagen).tolist()
#     return imagen

# def visualizar_imagen(imagen: list)->None:

#     plt.imshow(imagen)
#     plt.show()

# def convertir_negativo(imagen: list)->list:

#     alto = len(imagen)
#     ancho = len(imagen [0])

#     for i in range(alto):
#         for j in range(ancho):
#             pixel = imagen [i] [j]
#             for k in range(3):
#                 imagen [i] [j] [k] = abs(pixel[k] - 1.0)

#     return imagen
# def menu():
#     print("1. Cargar imagen")
#     print("2. Visualizar imagen")
#     print("3. Convertir imagen a negativo")
#     print("4. Ver matriz")
#     print("5. Salir")

# def iniciar():
#     menu()
#     continuar = True
#     while continuar:
#         opcion = input("Seleccione una opcion: ")
#         if opcion == "1":
#             imagen = cargar_imagen("1.png")
#             visualizar_imagen(imagen)
#         elif opcion == "2":
#             visualizar_imagen(imagen)
#         elif opcion == "3":
#             imagen_negativa = convertir_negativo(imagen)
#             visualizar_imagen(imagen_negativa)
#         elif opcion == "4":
#             imagen = cargar_imagen("1.png")
#             print(imagen)
#             # visualizar_imagen(imagen)
#             # print(f"Dimensiones de la imagen: {imagen.shape}")
#             # print(f"Tipo de datos de la imagen: {imagen.dtype}")
#             # print(f"Matriz de la imagen: {imagen}")
#         elif opcion == "5":
#             continuar = False
#         else:
#             print("Opcion no valida")

#     print("Gracias por usar la aplicacion")

# iniciar()


########### MATPLOTLIB ###################

# import random
# import matplotlib.pyplot as plt

# notas = []
# ids_estudiantes = []
# for i in range(30):
#     nota_generada = random.normalvariate(3.25,0.98)
#     nota_generada = round(nota_generada, 2)
#     agregado = False
#     while not agregado:
#         id_generado = random.randint(20202001, 20202999)
#         id_generado = str(id_generado)
#         if id_generado not in ids_estudiantes:
#             notas.append(nota_generada)
#             ids_estudiantes.append(id_generado)
#             agregado = True

# plt.plot(ids_estudiantes, notas)
# plt.title("Notas del curso")
# plt.ylabel("Nota")
# plt.xlabel("ID estudiante")
# plt.xticks(rotation=90)
# plt.show()

# plt.hist(notas, bins=4, color=['green'], edgecolor='black', linewidth=1)
# plt.title("Cantidad de estudiantes por rango de nota")
# plt.ylabel("Cantidad estudintes")
# plt.xlabel("Rango nota")
# plt.show()

# plt.scatter(ids_estudiantes, notas)
# plt.title("Notas del curso")
# plt.ylabel("Nota")
# plt.xlabel("ID estudiante")
# plt.xticks(rotation=90)
# plt.show()


############ PANDAS ###################

# import pandas as pd
# import random

# def subir_notas(notas:pd.Series)->pd.Series:

#     if notas.mean() > 2.5:
#         notas = notas + round(notas.std(), 2)

#     for i in range(notas.size):
#         nota_actual = notas.iloc[i]
#         if nota_actual > 5:
#             notas.iloc[i] = 5.0

#     return notas

# notas = []
# for i in range(15):
#     nota_generada = random.normalvariate(3.25,0.98)
#     nota_generada = round(nota_generada, 2)
#     valida = False
#     while not valida:
#         if nota_generada >= 1.5 and nota_generada <= 5.0:
#             valida = True
#         else:
#             nota_generada = random. normalvariate(3.25,0.98)
#             nota_generada = round(nota_generada, 2)
#     notas.append(nota_generada)

# serie_notas = pd.Series(notas)
# print(serie_notas)
# print("-"*15)
# print(subir_notas(serie_notas))


# ####### Ver datos en Pandas
# import pandas as pd

# peajes = pd.read_csv('Peajes_clean.csv', sep=";")

# #Descriptivas
# categoricas = peajes [ ['NOMBRE', 'CONCESION', 'GEN',
# 'SENTIDO', 'COD_VIA', 'DEP',
# 'CONCESIONA', 'INIC_OPER',
# 'ETIQUETA' ] ]

# numericas = peajes [ ['CAT1' , 'CAT2' ,'CAT3', 'CAT4',
# 'CAT5', 'CAT6', 'CAT7' ]]

# categoricas.info()
# numericas.info()

# categoricas.describe()
# numericas.describe()

# categoricas['DEP' ].unique()
# categoricas ['SENTIDO' ].unique()
# categoricas['GEN' ].unique()
# categoricas['DEP' ].value_counts()

# numericas.max()
# numericas.idxmax()
# categoricas [['NOMBRE', 'CONCESION' ,'DEP' ]].loc[82]


# Ejercicio: Mejores estudiantes
# import pandas as pd

# def mejores_estudiantes(estudiantes: pd.DataFrame) -> pd.DataFrame:
#     """
#     Retorna un DataFrame con los estudiantes cuyo promedio está en el mejor 25%.
#     """
#     # Calcular el promedio de cada estudiante
#     estudiantes['promedio'] = estudiantes.iloc[:, 1:].mean(axis=1)

#     # Ordenar por promedio de mayor a menor (sin redondear para selección)
#     estudiantes_ordenados = estudiantes.sort_values(by='promedio', ascending=False)

#     # Determinar el 25% superior
#     cantidad_top = max(1, len(estudiantes) // 4)  # Al menos 1 estudiante
#     top_estudiantes = estudiantes_ordenados.iloc[:cantidad_top]

#     # Redondear los promedios antes de devolver el resultado
#     top_estudiantes['promedio'] = top_estudiantes['promedio'].round(2)

#     # Seleccionar solo las columnas requeridas
#     return top_estudiantes[['nombre', 'promedio']]

# # Ejemplo de uso
# datos = {
#     "nombre": ["Ana", "Juan", "Luis", "Sofía", "Carlos"],
#     "matematicas": [4.5, 3.8, 4.9, 2.5, 3.0],
#     "ingles": [4.2, 3.5, 4.7, 2.8, 3.6],
#     "ciencias": [4.8, 3.9, 4.6, 2.4, 2.9],
#     "literatura": [4.0, 3.6, 4.3, 3.0, 3.3],
#     "arte": [4.3, 3.7, 4.8, 2.7, 3.1]
# }

# df_estudiantes = pd.DataFrame(datos)
# print(mejores_estudiantes(df_estudiantes))


# Otro ejemplo

# import pandas as pd

# peajes = pd.read_csv(' .. /Ma06/Peajes_clean.csv', sep=";")

# peajes.info()

# peajes ['COD_VIA' ] = peajes ['COD_VIA' ]. fillna('Sin código')
# peajes ['CAT4' ] = peajes ['CAT4' ].fillna(0)
# peajes ['CAT5' ] = peajes ['CAT5'].fillna(0)

# fechas_nulas = peajes [peajes ['INIC_OPER' ]. isna() ]
# fechas_nulas [ ['NOMBRE' ,'INIC_OPER' , 'GEN' ] ]
# peajes ['INIC_OPER' ] = peajes ['INIC_OPER' ]. fillna('01/01/2019')

# peajes.info()

# peajes ['FECHA_INICIO_OP' ] = pd.to_datetime(peajes['INIC_OPER'],
# infer_datetime_format=True,
# errors=' coerce' )

# peajes.info()
# peajes ['FECHA_INICIO_OP' ].head ()


# Reto:

# import pandas as pd
# import numpy as np

# def depurar_partidos(partidos: pd.DataFrame) -> pd.DataFrame:
#     """
#     Corrige los errores en los datos de partidos de fútbol.
#     """
#     # Reemplazar valores nulos en goles con 0
#     partidos['goles_local'] = partidos['goles_local'].fillna(0)
#     partidos['goles_visitante'] = partidos['goles_visitante'].fillna(0)

#     # Corregir la columna 'resultado'
#     def calcular_resultado(row):
#         if row['goles_local'] > row['goles_visitante']:
#             return row['local']
#         elif row['goles_local'] < row['goles_visitante']:
#             return row['visitante']
#         else:
#             return 'empate'

#     partidos['resultado'] = partidos.apply(calcular_resultado, axis=1)

#     # Eliminar partidos donde el equipo local y visitante sean el mismo
#     partidos = partidos[partidos['local'] != partidos['visitante']]

#     return partidos

# # Ejemplo de uso
# datos = {
#     "local": ["Brasil", "Argentina", "Colombia", "Chile", "Perú"],
#     "visitante": ["Argentina", "Brasil", "Chile", "Chile", "Venezuela"],
#     "goles_local": [2, np.nan, 1, 3, np.nan],
#     "goles_visitante": [1, 2, np.nan, 3, 0],
#     "resultado": ["Argentina", "Brasil", "Chile", "Chile", "Perú"]  # Datos corruptos
# }

# df_partidos = pd.DataFrame(datos)
# print(depurar_partidos(df_partidos))


# Refuerzo ejercicio
# import pandas as pd

# peajes = pd.read_csv(' .. /Ma06/Peajes_clean.csv', sep=";")
# concesiones = pd.read_csv('ConcesionesPeajes.csv')

# mezcla = pd.merge(peajes, concesiones, left_on='NOMBRE', right_on='NOMBRE')

# presentes = list(mezcla['NOMBRE'].unique())

# faltantes_concesiones = concesiones [~concesiones ['NOMBRE' ].isin(presentes) ]
# faltantes_peajes = peajes [~peajes ['NOMBRE' ].isin(presentes)]
# resultado = pd. concat( [mezcla, faltantes_concesiones, faltantes_peajes])

# def integrar_tarifas(datos:pd.DataFrame)->None:
#     columnas = list(datos. columns)
#     columnas_tarifas = []

#     for col in columnas:
#         if 'CAT' in col:
#             columnas_tarifas.append(col)

#     tarifas = datos [columnas_tarifas]
#     nuevas_tarifas = {}

#     for num_tarifa in range(1,8):
#         nombre_col = 'CAT'+str(num_tarifa)
#         tarifas_actual = tarifas [[nombre_col, nombre_col+"_x", nombre_col+"_y"] ]
#         nuevas_tarifas [num_tarifa] = []
#         for i in range(tarifas_actual.shape [0]):
#             registro = tarifas_actual. iloc[i]
#             cat = registro[nombre_col]
#             x = registro [nombre_col+"_x"]
#             y = registro [nombre_col+"_y"]

#         nueva_tarifa = 0
#         if pd.isnull(cat):
#             nueva_tarifa = y
#             if x > y:
#                 nueva_tarifa = x
#         else:
#            nueva_tarifa = max(cat,x,y)

#         nuevas_tarifas [num_tarifa].append(int(nueva_tarifa))

#     for num in nuevas_tarifas:
#         valores_tarifa = nuevas_tarifas[num]
#         nombre_col = 'CAT'+str(num)
#         datos[nombre_col] = valores_tarifa
#         columnas_borrar=[nombre_col+"_x", nombre_col+"y"]
#         del datos[columnas_borrar[0]]
#         del datos[columnas_borrar [1]]


# def funcion(a: float, b: float, c: float) -> tuple:
#     m1 = min(a, b, c)
#     m2 = max(a, b, c)
#     m3 = (a + b + c) / 3
#     return (m1, m2, m3)

# print(funcion((3,7,9)))

# def funcion(t: tuple, f: int, e: int) -> int:
#     r = 0
#     i = 0
#     while i < len(t):
#         j=0
#     while j < len(t[i]):
#         r += t[i] [j] * f + e
#         j += 1
#     i += 1
#     return r

# var = ((1,2), (3,5), (-3), (42,28))
# print(funcion(var, 3, 5))

# def funcion(t, inc) -> int:
#     v1, v2, v3= t
#     rt = v1 + inc, v2 + inc, v3 + inc
#     return rt

# print(funcion((4,7,9),3))

# def funcion(t: tuple, f: int) -> list:
#     res = []
#     for v1, v2 in t:
#         res.append(v1*f + v2)
#     return res

# var = ((1,2), (3,5), (-3,-2), (42,28))
# print(funcion(var, 3))


# import pandas as pd

# def calcular_estadisticas(descargas: pd.DataFrame) -> pd.DataFrame:
#     descargas = descargas[descargas['PAGO'] > 0]

#     estadisticas = descargas.groupby('MODELO').agg(
#         CANTIDAD=('MODELO', 'count'),
#         PROMEDIO=('PAGO', 'mean'),
#         MAXIMO=('PAGO', 'max'),
#         MINIMO=('PAGO', 'min'),
#         ESTRELLAS=('ESTRELLAS', 'mean'),
#         DESV_ESTRELLAS=('ESTRELLAS', 'std'),
#         COMENTARIOS=('COMENTARIO', 'sum')
#     )

#     estadisticas = estadisticas.round(2)

#     estadisticas['DESV_ESTRELLAS'] = estadisticas['DESV_ESTRELLAS'].fillna(0.0)

#     estadisticas = estadisticas.sort_index()

#     return estadisticas

# data = {
#     "MODELO": ["Bus urbano #27", "Silla tipo bar", "Piano", "Fuente con flores", "Bus urbano #27", "Puesto de Yogurt", "Playground", "Bus urbano #27"],
#     "USUARIO": ["Ted Mosby", "Art Vandelay", "Art Vandelay", "Michael", "Mark Brendanawicz", "Michael", "Mark Brendanawicz", "LeCorbusier_2020"],
#     "PAGO": [24.99, 4.99, 4.99, 0, 12, 0, 14, 0],
#     "ESTRELLAS": [5, 3.5, 3.5, 5, 4, 5, 4.5, 1],
#     "COMENTARIO": [True, False, False, True, True, True, True, True]
# }

# descargas = pd.DataFrame(data)

# estadisticas = calcular_estadisticas(descargas)

# print(estadisticas)


# Ejercicio Pandas
# import pandas as pd

# def calcular_estadisticas(descargas: pd.DataFrame) -> pd.DataFrame:
#     # Filtrar solo los registros donde PAGO > 0
#     descargas = descargas[descargas['PAGO'] > 0]

#     # Si después del filtro el DataFrame está vacío, retornar error controlado
#     if descargas.empty:
#         raise ValueError("El algoritmo ha fallado antes de tiempo: No hay datos con PAGO > 0 para calcular estadísticas.")

#     # Convertir 'COMENTARIO' a enteros para que se pueda sumar correctamente
#     descargas['COMENTARIO'] = descargas['COMENTARIO'].astype(int)

#     # Agrupar por 'MODELO' y calcular estadísticas
#     estadisticas = descargas.groupby('MODELO').agg({
#         'MODELO': 'count',
#         'PAGO': ['mean', 'max', 'min'],
#         'ESTRELLAS': ['mean', 'std'],
#         'COMENTARIO': 'sum'
#     })

#     # Renombrar columnas
#     estadisticas.columns = ['CANTIDAD', 'PROMEDIO', 'MAXIMO', 'MINIMO', 'ESTRELLAS', 'DESV. ESTRELLAS', 'COMENTARIOS']

#     # Aplicar `round(2)` con pandas
#     estadisticas = estadisticas.round(2)

#     # Reemplazar NaN en 'DESV. ESTRELLAS' con 0.0
#     estadisticas['DESV. ESTRELLAS'] = estadisticas['DESV. ESTRELLAS'].fillna(0.0)

#     # Ordenar por índice (MODELO)
#     estadisticas = estadisticas.sort_index()

#     return estadisticas

# # Datos de entrada
# data = {
#     "MODELO": ["Bus urbano #27", "Silla tipo bar", "Piano", "Fuente con flores", "Bus urbano #27", "Puesto de Yogurt", "Playground", "Bus urbano #27"],
#     "USUARIO": ["Ted Mosby", "Art Vandelay", "Art Vandelay", "Michael", "Mark Brendanawicz", "Michael", "Mark Brendanawicz", "LeCorbusier_2020"],
#     "PAGO": [24.99, 4.99, 4.99, 0, 12, 0, 14, 0],
#     "ESTRELLAS": [5, 3.5, 3.5, 5, 4, 5, 4.5, 1],
#     "COMENTARIO": [True, False, False, True, True, True, True, True]
# }

# # Crear DataFrame
# descargas = pd.DataFrame(data)

# # Calcular estadísticas
# try:
#     estadisticas = calcular_estadisticas(descargas)
#     print(estadisticas)
# except ValueError as e:
#     print(e)


# Más Pandas

# import pandas as pd

# datos = pd.read_excel('file.xlsx')

# print(datos.head(11))
# print(datos.tail(11))
# print(datos.shape)
# print(datos.info())
# print(datos["Localidad y Código postal"])
# print(datos[['Dirección','Correo electrónico','Grupo de clientes']])
# print(datos['ID'].unique())
# print(datos['Nombre completo'].describe())
# print(datos['Localidad y Código postal'].value_counts())

# Agrupar datos

# print(datos.groupby('Grupo de clientes').agg({'ID':'count'}))
# print(datos.groupby(['Grupo de clientes','Localidad y Código postal']).agg({'ID':'count'}))
# print(datos.groupby('Nombre completo')['Precio'].sum().to_frame())
# print(datos.groupby(['Grupo de clientes','Nombre completo'])['Precio'].sum().to_frame())

# excel = datos.groupby(['Grupo de clientes','Nombre completo'])['Precio'].sum().to_frame()
# # excel.to_excel('prueba.xlsx')

# ### Visuación de datos

# import plotly.express as px

# fig = px.histogram(datos, x="Precio",
#                    color="Grupo de clientes",
#                    text_auto=True,
#                    title="Distribución de precios por grupo de clientes")

# fig.write_html("grafico.html")
# import webbrowser
# webbrowser.open("grafico.html")


# Scraping

# import requests
# import re

# url = "https://www.alkosto.com/celulares/smartphones/celulares-iphone/c/BI_M009_ALKOS?sort=relevance&q=%3Arelevance%3Afamilias-celulares%3AiPhone%2016%3Afamilias-celulares_string_mv%3AiPhone%2016%20Plus%3Afamilias-celulares_string_mv%3AiPhone%2016%20Pro%3Afamilias-celulares_string_mv%3AiPhone%2016%20Pro%20Max%3Afamilias-celulares_string_mv%3AiPhone%2016e"

# headers = {
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
# }

# response = requests.get(url, headers=headers)

# if response.status_code == 200:
#     print("La solicitud se realizó correctamente.")
# else:
#     print("La solicitud falló con el código de estado:", response.status_code)

# with open("pagina.html", "w", encoding="utf-8") as f:
#     f.write(response.text)

# patron_precio = r'<span[^>]*class="price"[^>]*><span>(.*?)</span></span>'
# resultado = re.search(patron_precio, response.text)

# if resultado:
#     precio = resultado.group(1)
#     print("Se encontró el precio:", precio)
# else:
#     print("No se encontró el precio.")


# PDF

# valor_u=133
# nombre_produc='Armario'
# cantidad=5
# impuestos=valor_u*0.19
# total=valor_u*cantidad+impuestos

# print(f'El precio de {cantidad} {nombre_produc} es de ${total}')

# from fpdf import FPDF

# pdf = FPDF()
# pdf.add_page()
# pdf.set_font("Arial", size=12)
# pdf.image("img.jpg", 0, 0,140)
# pdf.text(110, 140, str(valor_u))
# pdf.text(110, 155, nombre_produc)
# pdf.text(110, 170, str(cantidad))
# pdf.text(110, 185, str(impuestos))
# pdf.text(110, 200, str(total))
# pdf.cell(200, 10, txt="¡Hola, cliente!", ln=1, align="C")

# pdf.output("salida.pdf")
# print("PDF generado exitosamente.")


# Extraer datos yfinance

# import yfinance
# import matplotlib.pyplot as plt

# mostrar = yfinance.Ticker('AAPL').history('6mo')

# Alto = mostrar.High
# Bajo = mostrar.Low
# Cierre = mostrar.Close

# grafCierre = Cierre.plot()

# plt.show()


# Envío correos electronicos

# import pyautogui
# import pyperclip
# import webbrowser
# import time

# destinatario = "diego.bravo@live.com"
# asunto = "Asunto del correo"
# mensaje =f"""
# Mensaje generico

# Esto sirve para enviar correos
# y ademas
# se crea en varias lineas

# envio min{Alto}
# y max {Bajo}

# Bye,

# Cordialmente

# Diego

# """
# webbrowser.open("https://mail.google.com/mail/u/0/#inbox")
# time.sleep(2)
# pyautogui.PAUSE = 2

# # mostrar = pyautogui.position()
# # print(mostrar)

# pyautogui.click(x=2168, y=360)

# pyperclip.copy(destinatario)
# pyautogui.hotkey("ctrl", "v")
# pyautogui.press("tab")

# pyperclip.copy(asunto)
# pyautogui.hotkey("ctrl", "v")
# pyautogui.press("tab")

# pyperclip.copy(mensaje)
# pyautogui.hotkey("ctrl", "v")
# pyautogui.click(x=2929, y=2111)
# pyautogui.hotkey("ctrl", "w")


# inteligencia artificial (captura de manos por webcam)

# import cv2
# from cvzone.HandTrackingModule import HandDetector

# webcam = cv2.VideoCapture(0)
# detector = HandDetector(detectionCon=0.8, maxHands=2)

# while True:
#     success, img = webcam.read()
#     hands, img = detector.findHands(img)
#     cv2.imshow("Video", img)
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break

# webcam.release()
# cv2.destroyAllWindows()






# from typing import List, Dict

# def promedio_temperaturas(temperaturas: List[float]) -> float:
#     return sum(temperaturas) / len(temperaturas) if temperaturas else 0

# def temperatura_maxima(temperaturas: List[float]) -> float:
#     def max_rec(temperaturas, current_max):
#         if not temperaturas:
#             return current_max
#         return max_rec(temperaturas[1:], max(current_max, temperaturas[0]))

#     if not temperaturas:
#         raise ValueError("La lista de temperaturas no puede estar vacía.")
#     return max_rec(temperaturas, temperaturas[0])

# def temperatura_minima(temperaturas: List[float]) -> float:
#     def min_rec(temperaturas, current_min):
#         if not temperaturas:
#             return current_min
#         return min_rec(temperaturas[1:], min(current_min, temperaturas[0]))

#     if not temperaturas:
#         raise ValueError("La lista de temperaturas no puede estar vacía.")
#     return min_rec(temperaturas, temperaturas[0])

# def filtrar_por_encima_del_umbral(temperaturas: List[float], umbral: float) -> List[float]:
#     return list(filter(lambda temp: temp > umbral, temperaturas))

# def filtrar_por_debajo_del_umbral(temperaturas: List[float], umbral: float) -> List[float]:
#     return list(filter(lambda temp: temp < umbral, temperaturas))

# def analisis_temperaturas(temperaturas: List[float], umbral: float) -> Dict[str, any]:
#     return {
#         'Promedio': promedio_temperaturas(temperaturas),
#         'Temperatura máxima': temperatura_maxima(temperaturas),
#         'Temperatura mínima': temperatura_minima(temperaturas),
#         'Temperaturas por encima del umbral': filtrar_por_encima_del_umbral(temperaturas, umbral),
#         'Temperaturas por debajo del umbral': filtrar_por_debajo_del_umbral(temperaturas, umbral)
#     }

# temperaturas = [15, 22, 17, 25, 18, 19, 21, 20, 16, 22, 21, 24]
# umbral = 20

# resultado = analisis_temperaturas(temperaturas, umbral)

# for clave, valor in resultado.items():
#     print(f"{clave}: {valor}")



listaDeTareasOG = ('subir historia', 'realizar publicación')
agregarTareas = lambda lista, *tareas: list(lista) + list(tareas)
listaDeTareas_1 = agregarTareas(listaDeTareasOG, "estudiar java") 

print(f"Lista Original: {listaDeTareasOG}") 
print(f"Lista Mutable:  {listaDeTareas_1}")  