szam1:int = int(input('írj be az első számot: '))
muvelet:str = input('írd be a műveleti jelet: ')
szam2:int = int(input('írj be a második számot: '))

# annak a sornak a mozgatása a kódban,
# amiben a kurzor van: Alt + UP / Alt + DOWN

if (muvelet == '*'):
  print(f'{szam1} * {szam2} = {szam1 * szam2}')
elif (muvelet == '+'):
  print(f'{szam1} + {szam2} = {szam1 + szam2}')
elif (muvelet == '-'):
  print(f'{szam1} - {szam2} = {szam1 - szam2}')
elif (muvelet == '/' and szam2 != 0):
  print(f'{szam1} / {szam2} = {szam1 / szam2}')
elif (muvelet == '/' and szam2 == 0):
  print('nullával nem lehet osztani!')
else:
  print('nem kódolt vagy ismeretlen műveleti jel!')