# Dado as listas A e B de tamanho 6 e do tipo float faça um programa em C que,
# utilizando um laço de repetição, e, utilizando outro laço, inicialize os valores de ambas
# as listas, some os valores posição por posição e guarde o novo valor na lista A.

a = []
b = []

for i in range(6):
  num = int(input(f'Digite um valor para a[{i}]: '))
  a.append(num)

for i in range(6):
  num= int(input(f'Digite um valor para b[{i}]: '))
  b.append(num)

for i in range(6):
  a[i] = a[i] + b[i]

print(f'lista atualizada: {(a)}')