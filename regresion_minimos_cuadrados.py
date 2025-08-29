import openpyxl
import pandas as pd
import matplotlib.pyplot as plt
doc=openpyxl.load_workbook ("actividad1.xlsx")
hoja=doc.get_sheet_by_name("Hoja1")


print("Programa para Mínimos Cuadrados")

numeros_en_x = []
numeros_en_y = []

for row in hoja.iter_rows():
    HOJA=row[0].value
    numeros_en_x.append(HOJA)

for row in hoja.iter_rows():
    HOJA=row[1].value
    numeros_en_y.append(HOJA)
m = len(numeros_en_x)
n = len(numeros_en_y)
p1 = []
p2 = []
for k in range (1,m,1):
    p1.append(numeros_en_x[k])

for s in range (1,n,1):
    p2.append(numeros_en_y[s])


print("Los números en X son:", p1)
print("Los números en Y son:", p2)

resultado_x_y = 0
resultado_x_cuadrada = 0
sumatoria_x_y = 0
sumatoria_x_cuadrada = 0
sumatoria_x = 0
sumatoria_y = 0

for i in range(k):
    x = p1[i]
    y = p2[i]
    x_y = (x * y)
    cuadrado_x = (x ** 2)
    resultado_x_y = x_y
    resultado_x_cuadrada = cuadrado_x
    sumatoria_x += x
    sumatoria_y += y
    sumatoria_x_y += x_y
    sumatoria_x_cuadrada += cuadrado_x
    print("-----------------------")
    print("Los números de x*y son:", resultado_x_y)
    print("Los números de x**2 son:", resultado_x_cuadrada)
    print("-----------------------")

division1 = (datos * sumatoria_x_y) - (sumatoria_x * sumatoria_y)
division2 = (datos * sumatoria_x_cuadrada) - (sumatoria_x ** 2)
division3 = (sumatoria_y * sumatoria_x_cuadrada) - (sumatoria_x * sumatoria_x_y)
division4 = division2 
a = division1 / division2
a = round(a,2)
b = division3 / division4
b = round(b,2)
c = -(b/a)

    
    

print("El coeficiente 'a' (pendiente) es:", a)
print("El coeficiente 'b' (intersección) es:", b)
print("y=(",a,") * x + ",b)
print(c)

df=pd.DataFrame({'X': p1, 'Y':p2})

df['Prediccion'] = a * df['X'] + b

        
plt.scatter(df['X'], df['Y'], color='green', label='Datos')
plt.plot(df['X'], df['Prediccion'], color='red', label='Regresión Lineal')
plt.xlabel('X')
plt.ylabel('Y')
plt.title("Minimos Cuadrados")
plt.legend()
plt.show()
    
