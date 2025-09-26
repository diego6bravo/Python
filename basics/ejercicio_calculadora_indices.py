def calcular_IMC(peso, altura):
    IMC = peso / (altura ** 2)
    return round(IMC, 2)

def calcular_porcentaje_grasa(peso, altura, edad, valor_genero):
    IMC = calcular_IMC(peso, altura)
    grasa_corporal = 1.2 * IMC + 0.23 * edad - 5.4 - valor_genero
    return round(grasa_corporal, 2)

def calcular_TMB(peso, altura, edad, valor_genero):
    TMB = (10 * peso) + (6.25 * altura) - (5 * edad) + valor_genero
    return round(TMB, 2)

def calcular_calorias_en_reposo(peso, altura, edad, valor_genero):
    TMB = calcular_TMB(peso, altura, edad, valor_genero)
    return TMB

def calcular_calorias_en_actividad(peso, altura, edad, valor_genero, valor_actividad):
    TMB = calcular_TMB(peso, altura, edad, valor_genero)
    calorias_actividad = TMB * valor_actividad
    return round(calorias_actividad, 2) 

def consumo_calorias_recomendado_para_adelgazar(peso, altura, edad, valor_genero):
    TMB = calcular_TMB(peso, altura, edad, valor_genero)
    rango_inferior = TMB * 0.80
    rango_superior = TMB * 0.85
    return f"Para adelgazar es recomendado que consumas entre: {round(rango_inferior, 2)} y {round(rango_superior, 2)} calorías al día."

peso = float(input("Introduce tu peso en kilogramos: "))
altura = float(input("Introduce tu altura en metros: "))
edad = int(input('Cuál es su edad: '))
genero = input("Introduce tu género (M/F): ")
valor_actividad = float(input("Introduce tu nivel de actividad física (1.2, 1.375, 1.55, 1.72, 1.9): "))
valor_genero = 5 if genero.upper() == 'M' else -161 # 5 para hombres, -161 para mujeres

print("IMC:", calcular_IMC(peso, altura))
print("Porcentaje de grasa corporal:", calcular_porcentaje_grasa(peso, altura, edad, valor_genero))
print("Calorías en reposo:", calcular_calorias_en_reposo(peso, altura, edad, valor_genero))
print("Calorías en actividad:", calcular_calorias_en_actividad(peso, altura, edad, valor_genero, valor_actividad))
print(consumo_calorias_recomendado_para_adelgazar(peso, altura, edad, valor_genero))





# def calcular_imc(peso, altura):
#     """
#     Calcula el índice de masa corporal (IMC) dado el peso en kilogramos y la altura en metros.
#     """
#     return peso / (altura ** 2)

# def interpretar_imc(imc):
#     """
#     Interpreta el IMC según las categorías estándar.
#     """
#     if imc < 18.5:
#         return "Bajo peso"
#     elif imc < 24.9:
#         return "Normal"
#     elif imc < 29.9:
#         return "Sobrepeso"
#     else:
#         return "Obesidad"

# def calcular_porc_grasa_corporal(imc, edad, sexo):
#     """
#     Calcula el porcentaje de grasa corporal utilizando la fórmula de Jackson-Pollock para hombres y mujeres.
#     """
#     if sexo == "M":
#         return 1.20 * imc + 0.23 * edad - 10.8 * 1 - 5.4
#     elif sexo == "F":
#         return 1.20 * imc + 0.23 * edad - 10.8 * 0 - 5.4
#     else:
#         return None

# def interpretar_porc_grasa_corporal(porc_grasa):
#     """
#     Interpreta el porcentaje de grasa corporal según las categorías estándar.
#     """
#     if porc_grasa < 10:
#         return "Esencial"
#     elif porc_grasa < 20:
#         return "Atleta"
#     elif porc_grasa < 25:
#         return "Fitness"
#     elif porc_grasa < 31:
#         return "Aceptable"
#     else:
#         return "Obesidad"

# def main():
#     try:
#         peso = float(input("Ingrese su peso en kilogramos: "))
#         altura = float(input("Ingrese su altura en metros: "))
#         edad = int(input("Ingrese su edad en años: "))
#         sexo = input("Ingrese su sexo (M/F): ").upper()

#         imc = calcular_imc(peso, altura)
#         print("Su IMC es: {:.2f}".format(imc))
#         print("Interpretación IMC:", interpretar_imc(imc))

#         porc_grasa = calcular_porc_grasa_corporal(imc, edad, sexo)
#         if porc_grasa is not None:
#             print("Su porcentaje de grasa corporal es: {:.2f}%".format(porc_grasa))
#             print("Interpretación % Grasa Corporal:", interpretar_porc_grasa_corporal(porc_grasa))
#         else:
#             print("Sexo no válido. Por favor, ingrese M o F.")

#     except ValueError:
#         print("Por favor, ingrese valores numéricos válidos.")

# if __name__ == "__main__":
#     main()
