import calculadora_indices as calc

peso = float(input("Introduce tu peso en kilogramos: "))
altura = float(input("Introduce tu altura en metros: "))
edad = int(input("Introduce tu edad: "))
genero = input("Introduce tu género (M/F): ")

valor_genero = 10.8 if genero.upper() == 'M' else 0

porcentaje_grasa = calc.calcular_porcentaje_grasa(peso, altura, edad, valor_genero)

print(f"Tu porcentaje de grasa corporal es: {porcentaje_grasa}%")
