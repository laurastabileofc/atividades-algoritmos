votos = [1, 3, 2, 1, 2, 3, 1, 1, 2, 3, 2, 1, 3, 2, 1, 2, 3, 1, 2, 1]

v1_ruim = 0
v2_bom = 0
v3_excelente = 0

for i in range (len(votos)):
  if votos[i] == 1:
    v1_ruim += 1
  if votos[i] == 2:
    v2_bom += 1
  if votos[i] == 3:
    v3_excelente += 1

print(f'Votos ruins: {v1_ruim} \n Percentual: {(v1_ruim / len(votos)) * 100}%')
print(f'Votos bons: {v2_bom} \n Percentual: {(v2_bom / len(votos)) * 100}%')
print(f'Votos excelentes: {v3_excelente} \n Percentual: {(v3_excelente / len(votos)) * 100}%')

if v1_ruim > v2_bom and v1_ruim > v3_excelente:
  print(f'Avaliação vencedora: Ruim')
elif v2_bom > v1_ruim and v2_bom > v3_excelente:
  print(f'Avaliação vencedora: Bom')
elif v3_excelente > v1_ruim and v3_excelente > v2_bom:
  print(f'Avaliação vencedora: Excelente')

