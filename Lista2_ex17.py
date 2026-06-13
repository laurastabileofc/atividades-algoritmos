l1= int(input('Digite o comprimento do lado 1: '))
l2= int(input('Digite o comprimento do lado 2: '))
l3= int(input('Digite o comprimento do lado 3: '))

if l1< l2 + l3 and l2<l1+l3 and l3<l1+l2:
   print('esses comprimentos correspondem a um triangulo')
   if l1==l2==l3:
      print('triangulo equilatero')
   elif l1==l2 or l2==l3 or l3==l1:
      print('triangulo isosceles')
   else:
      print('triangulo escaleno')
else:
   print('esses comprimentos nao correspondem a um triangulo')