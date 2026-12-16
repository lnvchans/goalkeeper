import random
from collections import Counter

sides = {'1': 'влево', '2': 'центр', '3': 'вправо'}
shots = []
goals = 0

print('adaptive goalkeeper')
print('у тебя 10 пенальти. вратарь запоминает твои удары')

for i in range(10):
    if not shots or random.random() < 0.3:
        keeper = random.choice(list(sides))
    else:
        keeper = Counter(shots).most_common(1)[0][0]

    print('\nудар', i + 1)
    shot = input('1 - влево, 2 - центр, 3 - вправо: ')

    while shot not in sides:
        shot = input('введи 1, 2 или 3: ')

    shots.append(shot)
    print('вратарь прыгнул', sides[keeper])

    if shot == keeper:
        print('сейв!')
    else:
        print('гол!')
        goals += 1

    print('счет:', goals, ':', i + 1 - goals)

print('\nитог:')
print('голов:', goals)
print('сейвов:', 10 - goals)

count = Counter(shots)
for side in sides:
    print(sides[side], '-', count[side], 'ударов')

print('любимое направление:', sides[count.most_common(1)[0][0]])
