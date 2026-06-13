# Uma escola deseja saber se existem alunos cursando, simultaneamente, as disciplinas
# Lógica e Linguagem de Programação. Coloque os números das matrículas dos alunos
# que cursam Lógica em uma lista, no máximo 10 alunos. Coloque os números das
# matrículas dos alunos que cursam Linguagem de Programação em outra lista, no
# máximo 8 alunos. Mostre o número de matrícula que aparece nas duas listas.


m_log = [1, 3, 5, 7, 9]
m_prog = [2, 3, 6, 9]

for i in m_log:
  if i in m_prog:
    print(f'Alunos matriculados em ambos: {i}')

