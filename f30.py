from calendar import *
# for _ in range(4):
#   ev:int = int(input('írd be az évszámot: '))
#   if isleap(ev): print(f'{ev} szökőév')
#   else: print(f'{ev} nem szökőév')

# 400, # 100, # 4
# for _ in range(4):
#   ev:int = int(input('írd be az évszámot: '))
#   if ev % 400 == 0: print(f'{ev} szökőév')
#   elif ev % 100 == 0: print(f'{ev} nem szökőév')
#   elif ev % 4 == 0: print(f'{ev} szökőév')
#   else: print(f'{ev} nem szökőév')

ev:int = int(input('írd be az évszámot: '))
if ev % 400 == 0 or (ev % 4 == 0 and ev % 100 != 0): 
  print(f'{ev} szökőév')
else: print(f'{ev} nem szökőév')