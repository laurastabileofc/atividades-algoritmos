# Crie duas listas vazias: nomes e medias. Escreva um programa que peça ao usuário
# para digitar o nome de 5 alunos e a média final de cada um. Guarde os nomes na
# primeira lista e as médias na segunda lista.
# Cálculos exigidos: Após o cadastro, o programa deve percorrer as listas e calcular a
# média geral da turma.
# Saída: Imprima o nome de cada aluno ao lado de sua nota e, ao final, informe quantos
# alunos ficaram acima da média geral da turma

nomes = []
medias = []

for i in range(5):
  nome = input(f'Digite o nome do {i+1}° aluno: ')
  media = int(input(f'Digite a média final desse aluno: '))

  nomes.append(nome)
  medias.append(media)

media_geral = sum(medias) / len(medias) #sum soma tudo da (lista) e len retorna o número de itens
print(f'medias: {medias}')
print(f'media geral: {media_geral}')

a_media = 0

for i in range (5):
  print(f'{nomes[i]}: {medias[i]}') #imprime o nome e a media na posição
  if medias[i] > media_geral: #se a média na posição i for maior que media_geral:
    a_media += 1
    print(f'Alunos acima da média geral da turma: {a_media}')