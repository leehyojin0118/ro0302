# def 함수명(매개변수1=기본값1,매개변수1=기본값2):
#     코드블록
#     return 반횐값

# 함수명(인수1,인수2)





def persona(width,height):
    print("함수디폴트값 없음 with=",width, "height=",height)


def personb(width=4,height=3):
    print("함수디폴트값 설정 with=",width, "height=",height)



persona(10,20)

persona(30,40)

personb()

personb(50,60)
