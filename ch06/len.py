# sta = "python example"

# def string_length(stb):
#     count = 0
#     for sa in stb:
#         count = count +1
#         print(count)
#     return count


# lena = string_length(sta)
# print("문자열 길이는 =",lena)



def fdiv(na,nb):

    if nb == 0:
    
        print("0으로 나눌수 없음")
        
    elif nb != 0:
    
        nc = na / nb

    return nc

na =float(input("첫 수 입력"))

nb =float(input("두 수 입력"))


nc = fdiv(na,nb)



print(na,"/",nb,"=",nc)
