def ordenar_numero(a,b,c):
   lista = [a,b,c]
   lista_ordenada = sorted(lista)

   print(f'Ordem crescente: {lista_ordenada}')

n1 = int(input('Digite um valor: '))
n2 = int(input('Digite um valor: '))
n3 = int(input('Digite um valor: '))
lista = ordenar_numero(n1,n2,n3)