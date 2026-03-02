

# def fplus(arg):
#     if arg > 0:
#         return "plus"
#     elif arg < 0:
#         return "minus"

# stra =  fplus(0) 
# print(stra)

# result1 = fplus(1)
# print(result1)

# print(fplus(-2))






print("------------------")

def fplus(arg):
    if arg > 0:
        return "plus",arg
    elif arg < 0:
        return "minus",arg
    elif arg == 0:
        return "zero",arg

# stra =  fplus(0) 
# print(stra)

# result1 = fplus(1)
# print(result1)

# print(fplus(-2))

#답이 튜플로 나옴

stra , num = fplus(0)
print(stra, num, sep=",")

stra , num = fplus(1)
print(stra, num, sep=",")
stra , num = fplus(-2)
print(stra, num, sep=",")