import calculadora_indices as calc

peso = float(input("Introduce tu peso en kilogramos: "))
altura = float(input("Introduce tu altura en centímetros: "))
edad = int(input("Introduce tu edad: "))
genero = input("Introduce tu género (M/F): ")
valor_actividad = float(input("Introduce tu nivel de actividad física (1.2, 1.375, 1.55, 1.72, 1.9): "))

valor_genero = 5 if genero.upper() == 'M' else -161

calorias_actividad = calc.calcular_calorias_en_actividad(peso, altura, edad, valor_genero, valor_actividad)

print(f"Calorías quemadas según tu actividad física: {calorias_actividad} calorías")
