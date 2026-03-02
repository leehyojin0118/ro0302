# default2.py

def persona(width, height):
    print("함수 기본값 없음")
    print("width=", width, end=" ")
    print("height=", height)

def persona():
    print("매개변수 없는 함수")

def personb(width=4, height=3):
    print("함수 기본값 있음")
    print("width=", width, end=" ")
    print("height=", height)


# persona(10, 20)  # 인수가 있어야 동작
persona()          # 인수 없음
personb()          # 인수가 없어도 기본값 사용

print("--------------")