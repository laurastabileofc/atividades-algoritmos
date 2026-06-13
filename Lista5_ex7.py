soma = 0
maior = None
menor = None
contador = 0

while True: 
   n = int(input('Digite um valor: '))
   if n == 0:
      break
      if maior is None or n > maior:
         maior = n
      
      soma += n
      contador += 1
print(f'a média é: {soma / contador}')
print(f'o maior número é: {maior}')
