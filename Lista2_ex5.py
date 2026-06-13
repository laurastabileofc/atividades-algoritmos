m_100 = 0

for i in range(5):
  num = int(input('Digite um valor: '))
  if num > 100:
    m_100 += 1
print(f'Quantidade de números maiores que 100: {m_100}')