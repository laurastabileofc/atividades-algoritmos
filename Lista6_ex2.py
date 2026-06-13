num = [1, 2, 3, 4 ,5, 6, 7, 8]
mult_dois = []
mult_tres = []

for i in num:
  if i % 2 == 0:
    mult_dois.append(i)
  if i % 3 == 0:
    mult_tres.append(i)
print(f'Os números múltiplos de dois: {mult_dois}')
print(f'Os números múltiplos de três: {mult_tres}')