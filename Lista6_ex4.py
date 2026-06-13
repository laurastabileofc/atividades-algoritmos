# Dado uma lista A de tamanho 8 e do tipo inteiro faça um programa em Python que,
# utilizando um laço de repetição, receba os valores de entrada e, utilizando outro laço
# de repetição, verifique qual o maior valor da lista e apresente esse valor.

lista_a = []

for i in range(8):
  numero = int(input(f'Digite o {i+1}° valor: '))
  lista_a.append(numero) #coloca o 'numero' no final da lista

maior_valor = lista_a[0] #substitui o valor do 'maior' para o valor na 1° posição (0 corresponde ao 1° lugar)

for i in lista_a:
  if i > maior_valor: #vai testando e substituindo
    maior_valor = i

print(f'Maior valor: {maior_valor}')