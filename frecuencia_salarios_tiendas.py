import openpyxl
from collections import Counter

# Cargar el archivo de Excel
doc = openpyxl.load_workbook("salarios.xlsx")
hoja = doc["Hoja1"]
p = []
# Leer los datos de la hoja
for row in hoja.iter_rows():
    HOJA = row[0].value
    p.append(HOJA)

# Definir los patrones de búsqueda y sus correspondientes nombres
patrones_nombres = {'so': 'soriana', 'ch': 'chedraui', 'aur': 'aurrera', 'lm': 'walmart'}

# Encontrar palabras que coincidan con los patrones y asignarles nombres
resultados = []
for valor in p:
    if str(valor).lower():
        for patron, nombre in patrones_nombres.items():
            if patron in str(valor).lower():
                resultados.append(nombre)

# Contar la frecuencia de los nombres encontrados
contador = Counter(resultados)

# Imprimir los resultados
for nombre, count in contador.items():
    print(f'Nombre: {nombre}, Frecuencia: {count}')
