class Human:
    def __init__(self, age, name):
        self.age = age             #인스턴스 변수
        self.name =name
        #기능 : 자기소개 하다
    def intro(self):
        print(str(self.age)+"살")
        print(str(self.name))

# 객체생성
kim = Human(29, "김상혁")
lee = Human(27, "이승우")

# 객체 접근 (함수 호출)
kim.intro()
lee.intro()







