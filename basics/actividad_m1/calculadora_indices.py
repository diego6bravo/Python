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