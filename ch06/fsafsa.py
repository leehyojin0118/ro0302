
#절대값 반환

# def myabs(arg):
#     if arg<0:
#         result = arg * -1
#     else:
#         result = arg
#     return result

# print(myabs(10))
# print(myabs(-9))
# print(myabs(0))

# 함수 정의는 호출할때만 실행
#호출한 함수 종료시에는 호출 위치로 되돌아 온다
#
def funca():
    print("funca 함수 호출")
    

def funcb():
    funca()
    print("funcb 함수 호출")
    


def funcc():
    funcb()
    print("funcc 함수 호출")
    

funcc()

