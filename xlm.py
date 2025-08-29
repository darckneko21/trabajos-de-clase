import openpyxl
from collections import Counter

# Cargar el archivo de Excel
doc = openpyxl.load_workbook("salarios.xlsx")
hoja = doc["Hoja1"]
p = []
for row in hoja.iter_rows():
    HOJA = row[0].value
    if HOJA is not None:
        p.append(HOJA.upper())
