from math import log,sqrt
import random as rd
from statistics import mean, variance, covariance, correlation
import numpy as np
#Paramétros
ns=1000000
lm=3
m_y=1/lm #Media conocida100*correlation(X,Y)**2
K=100#Número de estratos
n_i=int(ns/K)#Particiones en los estratos
rd.seed(42)#Semilla
def exp(lm):
    u=rd.random()
    return -log(u)/lm

l=[]
for i in range(ns):
    l.append(sqrt(exp(lm)))

m=mean(l)
v=variance(l)
print("Valor esperado de la raíz la variable aleatoria exponencial")
print(f"{m:.6f}")
print("Varianza de la raíz la variable aleatoria exponencial")
print(f"{v:.6f}")
# Variables antitéticas
l1=[]
for i in range(ns):
    u = rd.random()
    x = sqrt(-log(u)/lm)
    x1 = sqrt(-log(1-u)/lm)
    l1.append((x+x1)/2)

m1=mean(l1)
v1=variance(l1)
print("Valor esperado de la raíz la variable aleatoria exponencial")
print(f"{m1:.6f}")
print("Varianza de la raíz la variable aleatoria exponencial")
print(f"{v1:.6f}")
print("Porcentaje de Reducción de Varianza")
print(f"{(1-v1/v)*100:.6f}")
#Variables de Control
X=[]
Y=[]
for i in range(ns):
    u = rd.random()
    Y.append(-log(u)/lm)
    X.append(sqrt(-log(u)/lm))

c=covariance(X,Y)/variance(Y)
Z=[]
for i in range(ns):
    Z.append(X[i]-c*(Y[i]-m_y))
m2=mean(Z)
v2=variance(Z)
print("Valor esperado de la raíz la variable aleatoria exponencial")
print(f"{m2:.6f}")
print("Varianza de la raíz la variable aleatoria exponencial")
print(f"{v2:.6f}")
print("Porcentaje de Reducción de Varianza")
print(f"{100*correlation(X,Y)**2:.6f}")
#Muestro Estratificado
# Asumiendo que tienes definidos: K, n_i, lm (lambda=3), v (var_base)
l2 = []
varianzas_por_estrato = [] # Aquí guardaremos la varianza de cada pedacito

for i in range(K):
    l_estrato = [] # Lista temporal para el estrato actual
    
    for j in range(n_i):
        # CORRECCIÓN 1: Límites correctos (i/K y (i+1)/K)
        a = i / K
        b = (i + 1) / K
        
        u = rd.uniform(a, b)
        # La transformada inversa de la exponencial
        x = -log(u) / lm 
        y = sqrt(x)
        
        l2.append(y)
        l_estrato.append(y)
        
    # CORRECCIÓN 2: Guardamos la varianza INTERNA de este estrato
    var_interna = variance(l_estrato)
    varianzas_por_estrato.append(var_interna)

# El estimador final es el promedio de todo
m3 = mean(l2)

# La varianza efectiva es el promedio de las varianzas internas
v3 = sum(varianzas_por_estrato) / K

print("Valor esperado:", f"{m3:.6f}")
print("Varianza efectiva:", f"{v3:.6f}")
print("Porcentaje de Reducción:", f"{(1 - v3/v) * 100:.6f}%")
