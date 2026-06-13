soma_pares = 0
qtd_pares = 0
soma_impares = 0
qtd_impares = 0

n = int(input('Digite a quantidade de números: '))
for i in range(n):
    num = int(input(f'Digite o {i+1}° número: '))
    
    if num % 2 == 0:  
        soma_pares += num
        qtd_pares += 1
    else:
        soma_impares += num
        qtd_impares += 1

print(f"Soma pares: {soma_pares}")
print(f"Quantidade pares: {qtd_pares}")
print(f"Soma ímpares: {soma_impares}")
print(f"Quantidade ímpares: {qtd_impares}")
