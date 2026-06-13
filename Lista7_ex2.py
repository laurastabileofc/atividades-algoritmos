movimentacoes = []

receitas = []
despesas = []

while True: 
  valor = int(input('Digite um valor: '))

  movimentacoes.append(valor)

  if valor == 0:
    break
  if valor > 0:
    receitas.append(valor)

  if valor < 0:
    despesas.append(valor)

total_arrecadado = sum(receitas)
total_gasto = sum(despesas)
saldo = total_arrecadado + total_gasto

print(f'O total arrecadado foi: {total_arrecadado}')
print(f'O total gasto foi: {total_gasto}')
print(f'O saldo final foi: {saldo}')

if saldo > 0:
  print(f'Relatório final: Lucro')
else:
  print(f'Relatório final: Prejuízo')