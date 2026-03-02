# x= 10
# def fadd(num):
#     b=x+num
#     print("변수 x 값은",x)
#     print("변수 b 값은",b)
# fadd(10)


# print("=============================")
# x= 10

# def fadd(num):
#     global x

#     x =x+num
#     print("변수 x 값은",x)

# fadd(10)

# print("=============================")

# x= 10

# def fadd(num):
#     global x

#     x=x+num

#     print("변수 x 값은",x)


# fadd(10)



x = float(input("가격을 입력하시오"))


def gh(x):
    ww = x * 0.9

    return ww

print("할인된가격",gh(x))
    