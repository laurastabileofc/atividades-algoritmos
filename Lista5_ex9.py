total_salarios = 0
total_pessoas = 0
salarios_2filhos = 0
qtd_2filhos = 0
salarios_sem_filhos = 0
qtd_sem_filhos = 0
salarios_1filho = 0
qtd_1filho = 0

n  = int(input('Digite a quantidade de pessoas a cadastrar: '))
for i in range(n):
    nome = input(f"Digite o nome da {i+1}° pessoa: ")
    salario = float(input("Digite o salário: "))
    filhos = int(input("Digite o número de filhos: "))

    total_salarios += salario
    total_pessoas += 1

    if filhos == 2:
        salarios_2filhos += salario
        qtd_2filhos += 1
    elif filhos == 0:
        salarios_sem_filhos += salario
        qtd_sem_filhos += 1
    elif filhos == 1:
        salarios_1filho += salario
        qtd_1filho += 1

m_2filhos = salarios_2filhos / qtd_2filhos
m_sem_filhos = salarios_sem_filhos / qtd_sem_filhos 
m_1filho = salarios_1filho / qtd_1filho 
m_geral = total_salarios / total_pessoas


print(f'O salário médio das pessoas que possuam 2 filhos: {m_2filhos}')
print(f'O salário médio das que não possuem filhos: {m_sem_filhos}')
print(f'Qual a média salarial maior, entre os que têm um e dois filhos:')
if m_1filho > m_2filhos:
    print('Média maior: 1 filho')
elif m_2filhos > m_1filho:
    print('Média maior: 2 filhos')

print(f'Salário médio geral: {m_geral}')
