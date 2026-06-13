numeros = [1,2,3,4,5,6]
qnt_pares = 0
n_pares = []
qnt_impares = 0
n_impares = []

for i in numeros:
   if i % 2 ==0:
      qnt_pares += 1
      n_pares.append(i)
   else:
      qnt_impares += 1
      n_impares.append(i)
print(f'A quantidade de números pares: {qnt_pares}')
print(f'A quantidade de números ímpares: {qnt_impares}')
print(f'Os números pares: {n_pares}')
print(f'Os números ímpares: {n_impares}')