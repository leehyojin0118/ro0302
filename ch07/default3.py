

# def persona(width=11, height=21):
#     print("함수 기본값 없음")
#     print("width=", width, end=" ")
#     print("height=", height)



# def personb(width=4, height=3):
#     print("함수 기본값 있음")
#     print("width=", width, end=" ")
#     print("height=", height)





# persona(10, 20)  # 인수가 있어야 동작
# persona()          # 인수 없음
# personb()          # 인수가 없어도 기본값 사용

# print("--------------")



def personc(height=170,weight=56,age=22):
    print("함수 기본값 설정")
    print("신장=", height, end=" ")
    print("체중=", weight, end=" ")
    print("나이=", age)

personc(170,55,22)



print("--------------")

# 키워드 인수 : 이름을 지정해서 전달 하는 함수
#위치 인수: 순서대로 전달하는 인수
# personc(168,55,age=33)
# personc(168, age=33, weight=80)
# personc(168, 33, weight=80)
#순서대로 안해도 상관 없어


print("============================================")
print("============================================")

print("============================================")

print("============================================")



# 가변 위치 인자(*args): 개수가 정해지지 않은 인자
def total(*numbers):
    print(numbers)

total(1)
total(1, 2)
total(1, 2, 3)


# 가변 키워드 인자(**kwargs): 이름 붙은 인수를 여러개 받음
def profile(**info):
    print(info)

profile(name="홍길동", age=553, address="한양외곽")


# 전체 정리 예제
def example(a, b=10, *args, **kwargs):
    print("a:", a)
    print("b:", b)
    print("args:", args)
    print("kwargs:", kwargs)

example(1, 2, 3, 4, x=100, y=200)