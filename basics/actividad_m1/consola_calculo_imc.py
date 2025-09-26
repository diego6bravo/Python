import calculadora_indices as calc

peso = float(input("Introduce tu peso en kilogramos: "))
altura = float(input("Introduce tu altura en metros: "))

imc = calc.calcular_IMC(peso, altura)

print(f"Tu índice de masa corporal (IMC) es: {imc}")
