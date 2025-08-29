import openpyxl
import pandas as pd
from collections import Counter

# Cargar el archivo de Excel
doc = openpyxl.load_workbook("salarios.xlsx")
hoja = doc["Hoja1"]
p = []

# Leer los datos de la hoja y convertir a mayúsculas
for row in hoja.iter_rows(min_row=2, max_col=2, values_only=True):
    tienda = row[0].strip().upper()
    salario = row[1]
    if tienda and salario:
        p.append((tienda, salario))

# Contar las ocurrencias de elementos similares y sumar salarios mensuales
objetivos = ["WALMART", "AURRERA", "CHEDRAUI", "SORIANA"]
contadores = {objetivo: Counter() for objetivo in objetivos[:2]}
suma_salarios = {objetivo: 0 for objetivo in objetivos}

for tienda, salario in p:
    for objetivo in objetivos:
        if objetivo in tienda:
            contadores(objetivo)[tienda] += 1
            suma_salarios[objetivo] += salario

# Crear listas para el dataframe
elementos = []
ocurrencias = []
sumas = []

for objetivo, contador in contadores.items():
    for tienda, conteo in contador.items():
        elementos.append(tienda)
        ocurrencias.append(conteo)
        sumas.append(suma_salarios[objetivo])

# Crear el dataframe
df = pd.DataFrame({'Tienda': elementos, 'Ocurrencia': ocurrencias, 'SumaSalarios': sumas})

# Mostrar el dataframe
print(df)


