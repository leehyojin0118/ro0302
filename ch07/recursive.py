#다시 돌아간다


# def 함수명(매개1,매개2,...):
#     코드블록
#     함수명(인수1,인수2,...)
#     return 반환값

# 함수명(인수,인수2...)





def count_down(n):
    if  n == 0:
        print("완료")
        return
    print(n)
    count_down(n-1)


count_down(12)

