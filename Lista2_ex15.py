n1= float(input('Digite a nota 1: '))
n2= float(input('Digite a nota 2: '))
n3= float(input('Digite a nota 3: '))
media= (n1+n2+n3) / 3

if media<3:
   conceito='reprovado'
elif media>=3 and media<7:
   conceito='exame'
   resultado= 6 - media
   print(f'O aluno terá que tirar {resultado} para passar no exame.')
elif media>=7 and media<=10:
   conceito='aprovado'
print(f'O conceito do aluno é: {conceito}')