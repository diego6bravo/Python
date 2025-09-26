# Paso 1: Implemente la función to_mod_list() usando la función map() para aplicar mod()
# a todos los elementos dentro de employee_list.
# Asigne el resultado de la misma a una nueva variable denominada map_emp.
# Convierta map_emp en una lista y devuélvala.
# La función mod() devuelve, por ejemplo, un valor de cadena como "Lisa_Cold Storage"
# a partir del diccionario que se le ha pasado.

# Paso 2: En este punto, usted debe tener una lista de los valores tales como: "Lisa_Cold Storage"
# mencionada anteriormente. Pero eso no sirve para un nombre de usuario con los espacios en blanco presentes en él.
# Implemente el método generate_username() utilizando la comprensión de la lista y el replace() sobre mod_list
# para reemplazar todos los espacios (" ") por guiones bajos ("_"). Devuelva la lista resultante.

# Paso 3: Queremos crear un diccionario que almacene las iniciales y los DNI de los empleados.
# Implemente map_id_to_inicial() utilizando la comprensión del diccionario sobre la lista de empleados
# para crear un diccionario en el que cada clave sea la primera letra del nombre de un empleado y el valor sea el ID del empleado.


# Input data: List of dictionaries
employee_list = [
   {"id": 12345, "name": "John", "department": "Kitchen"},
   {"id": 12456, "name": "Paul", "department": "House Floor"},
   {"id": 12478, "name": "Sarah", "department": "Management"},
   {"id": 12434, "name": "Lisa", "department": "Cold Storage"},
   {"id": 12483, "name": "Ryan", "department": "Inventory Mgmt"},
   {"id": 12419, "name": "Gill", "department": "Cashier"}
]

# Function to be passed to the map() function. Do not change this.
def mod(employee):
    temp = employee['name'] + "_" + employee["department"]
    return temp

def to_mod_list(employee_list):
    # Aplica la función mod a cada empleado y convierte el resultado a una lista
    map_emp = list(map(mod, employee_list))
    return map_emp

def generate_usernames(mod_list):
    # Usa la comprensión de listas y replace para crear los nombres de usuario
    usernames = [name.replace(" ", "_") for name in mod_list]
    return usernames

def map_id_to_initial(employee_list):
    # Usa comprensión de diccionarios para crear el mapeo de iniciales e IDs
    initials_to_id = {employee["name"][0]: employee["id"] for employee in employee_list}
    return initials_to_id

def main():
    mod_emp_list = to_mod_list(employee_list)
    print("Modified employee list: " + str(mod_emp_list) + "\n")

    print(f"List of usernames: {generate_usernames(mod_emp_list)}\n")

    print(f"Initials and ids: {map_id_to_initial(employee_list)}")

if __name__ == "__main__":
    main()
