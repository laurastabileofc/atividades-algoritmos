def verificar_numero(n):
   if n > 0:
      return +1
   else:
      return -1

num = int(input('Digite um valor: '))
resultado = verificar_numero(num)
print(resultado)