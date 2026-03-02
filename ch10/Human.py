class Human():
    eyes = 2
    nose = 1
    mouth = 1

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def intro(self):
        print("이름:", self.name)
        print("나이:", self.age)

    def sleep(self):
        print("자다")

    def eat(self):
        print("먹다")

    def talk(self):
        print("말하다")


class Student(Human):

    def __init__(self, name, age, studentNum):
        super().__init__(name, age)  # 🔥 부모 생성자 호출
        self.studentNum = studentNum

    def intro(self):
        super().intro()
        print("학번:", self.studentNum)

    def study(self):
        print("공부하다")


lee = Human("이수근", 49)
lee.intro()   # () 빠뜨리면 실행 안 됨
lee.eat()
lee.sleep()
print("눈개수:", lee.eyes)

print("===================")

kim = Student("김똘망", 56, "20200618")
kim.study()
kim.intro()
kim.talk()
print("코개수:", kim.nose)