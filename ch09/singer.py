


class Singer: 
    #맴버변수

    name = "아이유" 

    #매서드
    def sing(self):
        self.name ="아이유2"   #(이스턴스)맴버변수
        print("이 밤 그날의 반딧불을")


#객체 생성 (생성자 함수 활용)
iu = Singer()
print(iu.name)   # 클래스 맴버 변수 접근
print(Singer.name) #객체 기능 / 동작 호출
iu.sing()       #인스턴스 맴버 변수 접근

print("++++++++++++++++")
bts = Singer()
bts.sing()
print(bts.name)
    