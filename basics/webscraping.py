import requests
from bs4 import BeautifulSoup
import pandas as pd

# Cargar tu archivo Excel
df = pd.read_excel('Paises.xlsx')

# Definir una función para obtener la nacionalidad desde Metal Archives
def obtener_nacionalidad(artista):
    if isinstance(artista, str):  # Verifica si el valor es una cadena de texto
        url = f"https://www.metal-archives.com/search?searchString={artista.replace(' ', '+')}&type=band_name"
        response = requests.get(url)
        soup = BeautifulSoup(response.text, 'html.parser')
        try:
            pais = soup.find('td', class_='country').text.strip()
        except AttributeError:
            pais = "Desconocido"
    else:
        pais = "Desconocido"  # Para manejar valores no textuales
    return pais

# Aplicar la función a cada artista en tu DataFrame
df['NACIONALIDAD'] = df['ARTISTAS'].apply(obtener_nacionalidad)

# Guardar el archivo actualizado
df.to_excel('Paises_Actualizado.xlsx', index=False)

print("Archivo actualizado con éxito.")
