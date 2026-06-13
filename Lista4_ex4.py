# Faça um procedimento que recebe por parâmetro os valores necessários para o
# cálculo da fórmula de báskara e imprima as suas raízes, caso seja possível calcular

def calcular (a, b, c):
  x = b*2 - 4*a*c

a= float(input('Informe o valor de a: '))
b= float(input('Informe o valor de b: '))
c= float(input('Informe o valor de c: '))

calcular(a, b, c)

import math

def baskara(a,b,c):
  delta = b**2 - 4*a*c

  if delta<0:
    print('não existem raízes reais.')
  elif delta == 0:
    x = -b / (2*a)
    print(f'uma raíz: {x}')
  else: 
    x1 = (-b + math.sqrt(delta)) / (2*a)
    x2 = (-b - math.sqrt(delta)) / (2*a)
    print(f'2 raízes: {x1} e {x2}')
    