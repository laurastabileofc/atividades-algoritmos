def verifica_numero(n):
   if n % 2 ==0:
      return 2
   else: 
      return 1

num = int(input('Digite um valor: '))
resultado = verifica_numero(num)
print(resultado)