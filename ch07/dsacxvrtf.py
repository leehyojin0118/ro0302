b = 0
print("b값은",b)
b=1
print("b값은",b)


print("---------------------------------------")

def scope_test():
    global a              #전역변수
    a= a+3
    print("함수 안 값:", a)

a = 0 
print("밖값",a)
scope_test()
print("함수 호출후 밖값",a)



print("---------------------------------------")

def scope_test():
    a = 0                #지역변수
    a= a+3
    print("함수 안 값:", a)
    return a

a = 0 
print("밖값",a)
a = scope_test()
print("함수 호출후 밖값",a)