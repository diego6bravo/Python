import calculadora_indices as calc

peso = float(input("Introduce tu peso en kilogramos: "))
altura = float(input("Introduce tu altura en centímetros: "))
edad = int(input("Introduce tu edad: "))
genero = input("Introduce tu género (M/F): ")

valor_genero = 5 if genero.upper() == 'M' else -161

calorias_adelgazar = calc.consumo_calorias_recomendado_para_adelgazar(peso, altura, edad, valor_genero)

print(calorias_adelgazar)
