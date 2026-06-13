bilhete = str(input('Digite o tipo do seu bilhete (unitário, duplo ou de 10 viagens): '))
pagamento = int(input('Digite o valor do pagamento: '))

b_unit = 1.30
b_dup = 2.60
b_10 = 12

quantidade = 0

if bilhete == 'unitário':
  quantidade = int(pagamento//b_unit)
  troco = pagamento - (quantidade * b_unit)
elif bilhete == 'duplo':
  quantidade = int(pagamento//b_dup)
  troco = pagamento - (quantidade * b_dup)
elif bilhete == '10 viagens':
  quantidade = int(pagamento//b_unit)
  troco = pagamento - (quantidade * b_unit)

print(f'Quantidade de bilhetes: {quantidade}')
print(f'Troco: {troco:.2f}')