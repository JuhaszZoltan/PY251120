termek:str = input('írd be a termék nevét: ')
egysegar:int = int(input('írd be a termék egységárát HUF-ban: '))
mennyiseg:int = int(input(f'hány darab {termek} megvásárlását tervezed?: '))
penz:int = int(input('mennyi pénz van nálad (HUF)?: '))

if mennyiseg * egysegar <= penz:
  # meg tudom venni
  if mennyiseg * egysegar == penz: print('nem marad pénzed')
  else: print(f'marad még {penz - mennyiseg * egysegar} HUF-od')
else:
  # nem tudom megvenni
  # -> mennyi termékre van elég pénzünk jelenleg?
  print(f'ennyi pénzből maximum {penz // egysegar} {termek}t tudsz venni jelenleg')
  # -> mennyi pénz kellene még, hogy meg tudjuk venni, amit akarunk?
  print(f'ha szeretnél {mennyiseg} db-ot, akkor még legalább {(penz - egysegar * mennyiseg) * -1} HUF-ra lenne szükséged!')