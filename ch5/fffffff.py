홀수리스트 = []
짝수리스트 = []

for i in range(1, 31):
    if i % 2 == 0:
        짝수리스트.append(i)
    else:
        홀수리스트.append(i)

print("홀수:", 홀수리스트)
print("짝수:", 짝수리스트)