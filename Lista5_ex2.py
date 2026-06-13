saldo_atual = 0

def deposito(saldo_atual):
   return saldo_atual + valor_deposito

def saque(saldo_atual):
   return saldo_atual - valor_saque


while True:
   print('Opção 1 - Ver saldo')
   print('Opção 2 - Depositar')
   print('Opção 3 - Sacar')
   print('Opção 4 - Sair')
   opc = int(input('Digite uma opção: '))

   if opc == 1:
      print(saldo_atual)
   elif opc == 2:
      valor_deposito = int(input('Digite um valor para depositar: '))
      saldo_atual = deposito(saldo_atual)
   elif opc == 3:
      valor_saque = int(input('Digite um valor para sacar: '))
      saldo_atual = saque(saldo_atual)
   else:
      break
