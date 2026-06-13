nota1= float(input('Nota 1: '))
nota2= float(input('Nota 2: '))
nota3= float(input('Nota 3: '))

media= (nota1 + nota2 + nota3) / 3

if media >= 8:
   conceito = 'A'
elif media >= 7:
   conceito = 'B'
elif media >= 6:
   conceito = 'C'
elif media >= 5:
   conceito = 'D'
else:
   conceito = 'E'

print(f'Média: {media:.1f}')
print(f'Conceito: {conceito}')