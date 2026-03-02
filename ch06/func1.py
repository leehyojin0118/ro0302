


# def my_func():
#     print("토끼야 안녕")


# my_func() 


# 가변 인자
# : 여러개의 인수를 튜플로 묶어서 입력
# def print(*object):
#     코드블록
#     print(10)
#     ㅔ갸ㅜㅅ(10, "hi")




# print("--------------------------")

# def add(num1,num2):
#     sum = num1 + num2
#     return sum

# sum1 = add(2,3)
# print(sum1)

# print("--------------------------")

# def add(num1,num2):

#     return num1 + num2
    

# print(add(2,3))



def fadd(num1,num2):
    
    return num1 + num2

def fsub(num1,num2):
    
    return num1 - num2

def fmul(num1,num2):
    
    return num1 * num2

def fdiv(num1,num2):
    
    return num1 / num2

na =  100
nb = 3


nc = fadd(na,nb)
print(na,"+", nb,"=",nc)

nc = fsub(na,nb)
print(na,"-", nb,"=",nc)

nc = fmul(na,nb)
print(na,"*", nb,"=",nc)

nc = fdiv(na,nb)
print(na,"/", nb,"=",nc)




print("---------------")



def fadd(num1,num2):
    
    return num1 + num2

def fsub(num1,num2):
    
    return num1 - num2

def fmul(num1,num2):
    
    return num1 * num2

def fdiv(num1,num2):
    
    return num1 / num2

na = int(input("첫 값"))
nb = int(input("둘 값"))


nc = fadd(na,nb)
print(na,"+", nb,"=",nc)

nc = fsub(na,nb)
print(na,"-", nb,"=",nc)

nc = fmul(na,nb)
print(na,"*", nb,"=",nc)

nc = fdiv(na,nb)
print(na,"/", nb,"=",nc)

