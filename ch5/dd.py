


for num in range(3,1,2):

    print(num)




clovers = ['클로버1','클로버2','클로버3']

for clover in clovers:
    print(clover)






for idx in range(3):
    print(clovers[idx])




count = 1
while count < 4:
    count += 1
    print(count)




price = 0 

while -1 < price < 20000:
    price = int(input("가격을 입력하세용 (종료:-1): "))
    if price >10000:
        print('너무 비싸')
    elif price >5000:
        print('괜찮은 가격')
    elif price > 0:
        print('싸요')



price = 0 

while price != -1:
    price = int(input("가격을 입력하세용 (종료:-1): "))
    if price >10000:
        print('너무 비싸')
    elif price >5000:
        print('괜찮은 가격')
    elif price > 0:
        print('싸요')




