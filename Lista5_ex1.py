
def celsius_fahrenheit(celsius):
   return celsius * (9/5) + 32 

def metros_cm(metro):
   return metro * 100



while True:
   print('Opção 1 - Converter Celsius para Fahrenheit')
   print('Opção 2 - Converter Metros para Centímetros')
   print('Opção 3 - Sair')
   opc = int(input('Digite uma opção: '))

   if opc == 1:
      celsius = int(input('Digite um valor em graus celsius: '))
      print(celsius_fahrenheit(celsius))
   elif opc == 2:
      metro = int(input('Digite um valor em metros: '))
      print(metros_cm(metro))
   else:
      break
