num = int(input('Digite um valor: '))


def calcular_perfeito(num):
  sm_divisores = 0

  for i in range(1, num):
    if num % i == 0:
      sm_divisores += i
  
  if sm_divisores == num:
    return 1
  else:
    return 0

result = calcular_perfeito(num)

if result == 1:
  print(f'{num} é perfeito')
else:
  print(f'{num} não é perfeito')