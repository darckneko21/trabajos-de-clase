import openpyxl
import pandas as pd
from collections import Counter

# Cargar el archivo de Excel
doc = openpyxl.load_workbook("salarios.xlsx")
hoja = doc["Hoja1"]
p = []

# Leer los datos de la hoja y convertir a mayúsculas
for row in hoja.iter_rows():
    valor = row[0].value
    if valor:
        p.append(valor.upper())

# Contar las ocurrencias de elementos similares
objetivos = ["WALMART", "AURRERA", "CHEDRAUI", "SORIANA"]
contador_Walmart = Counter()
contador_Aurrera = Counter()
contador_Chedraui = Counter()
contador_Soriana = Counter()
valores19 = []
valores20 = []
valores21 = []
for row in hoja.iter_rows():
        valor19 = row[35].value
        valor20 = row[36].value
        valor21 = row[37].value
        valores19.append(valor19)
        valores20.append(valor20)
        valores21.append(valor21)

n = len(valores19)

for elemento in p:
    for objetivo in objetivos:
        if objetivo[:2] in elemento[:2]:
            if objetivo == "WALMART":
                contador_Walmart[objetivo] = contador_Walmart[objetivo] + 1
            elif objetivo == "AURRERA":
                contador_Aurrera[objetivo] = contador_Aurrera[objetivo] + 1
            elif objetivo == "CHEDRAUI":
                contador_Chedraui[objetivo] = contador_Chedraui[objetivo] + 1
            elif objetivo == "SORIANA":
                contador_Soriana[objetivo] = contador_Soriana[objetivo] + 1
# Recorrer las filas de la hoja y obtener los datos necesarios
    for row in hoja.iter_rows:
        sueldo_mens = row[1].value
        if sueldo_mens == 'WALMART':
            for y in range(0, n, 3):
                año_19_hombres.append(valores19[y])             
        elif sueldo_mens == 'AURRERA':
            for y in range(1, n, 3):
                contador_Aurrera.append(valores19[y])
        elif sueldo_mens == 'CHEDRAUI':
            for y in range(2, n, 3):
                contador_Chedraui.append(valores19[y])
        elif sueldo_mens == 'SORIANA':
            for y in range(3, n, 3):
                contador_Soriana.append(valores19[y])             
# Crear listas para el dataframe
elementos = []
ocurrencias = []

for elemento, conteo in contador_Walmart.items():
    elementos.append(elemento)
    ocurrencias.append(conteo)

for elemento, conteo in contador_Aurrera.items():
    elementos.append(elemento)
    ocurrencias.append(conteo)

for elemento, conteo in contador_Chedraui.items():
    elementos.append(elemento)
    ocurrencias.append(conteo)

for elemento, conteo in contador_Soriana.items():
    elementos.append(elemento)
    ocurrencias.append(conteo)

# Crear el dataframe
df = pd.DataFrame({'Elemento': elementos, 'Ocurrencia': ocurrencias})

# Mostrar el dataframe
print(df)
