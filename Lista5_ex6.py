s = int(input('Digite um valor: '))

def converter_tempo(s):
  hrs = s // 3600
  mnts = (s % 3600) // 60
  s = (s % 3600) % 60

  print(f'{hrs}h {mnts}min {s}s')

converter_tempo(s)