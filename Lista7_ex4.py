precos = []
itens = 0

while True:
  produtos = int(input('Digite o preço do produto: '))

  itens += 1

  precos.append(produtos)

  if produtos < 0:
    break
  
valor_total = sum(precos)

if itens > 10:
  valor_desconto = valor_total * 0.95
else:
  valor_desconto = valor_total

print(f'Quantidade de produtos comprados: {len(precos)}')
print(f'Valor bruto: {valor_total}')
print(f'Valor do desconto: {valor_total - valor_desconto}')
print(f'Valor a ser pago: {valor_desconto}')