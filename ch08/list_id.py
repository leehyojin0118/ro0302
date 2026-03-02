a=[10,11,12,13]
print("리스트 a 값",a)

a[1]=21
print("리스트 a 값", a)


b=a
print("리스트 b 값",b)

# b[2] = 42
# print("리스트 aa 값",a)

b=[30,31,32,33]
print("리스트 b 값",b)



print("-----------------***************-----------------")


a = [10, 11, 12, 13]

print(id(a))
print(id(a[0]))
print(id(a[1]))
print(id(a[2]))

a[1] = 21

print(id(a))
print(id(a[0]))
print(id(a[1]))
print(id(a[2]))

b = a

print(id(b))
print(id(b[0]))
print(id(b[1]))
print(id(b[2]))

b = [30, 31, 32, 33]

print(id(b))
print(id(b[0]))
print(id(b[1]))
print(id(b[2]))
print(id(b[3]))