count = 0 
while count < 3 :
    count = count +1
    if count == 2:
        continue
    print(count)


print('-------------------------')
count = 0 
while count < 3 :
    count += 1
    if count == 2:
        continue
    print(count)

print('-------------------------')
count = 0 
while count < 3 :
    count += 1
    if count == 2:
        break
    print(count)
print("반복문 종료")