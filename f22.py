szam:int = int(input('írj be egy számot: '))

if -30 < szam and szam < +40: 
  # 'and' kulcsszó helyett lehet & karakter
  print(f'a {szam} (-30; +40) intervallumon belül található')
else:
  print(f'a {szam} kívül esik a (-30; +40) intervallumon')