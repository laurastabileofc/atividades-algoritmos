funcionarios  = ['Ana', 'Bruno', 'Carlos', 'Diana']
salarios = [1500.0, 3200.0, 1800.0, 4500.0]

for i in range(len(salarios)): #len pega o tamanho da lista
  if salarios[i] <= 2000:
    salarios[i] *= 1.15
  if salarios[i] > 2000:
    salarios[i] *= 1.10

  print(f'Holerite:\n Nome: {funcionarios[i]}, Novo salário: {salarios[i]}')