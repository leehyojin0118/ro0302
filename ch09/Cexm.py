

class Cexm:
    #맴버변수
    #맴버함수

    def fsam(self):
        print("멤버 함수(메소드)")

    def fsbm(self, pa):
        self.x = pa
        print("멤버 변수 x: " , self.x)


ca = Cexm()
ca.fsam()
ca.fsbm(10)

cb = Cexm()
cb.fsam()
cb.fsbm(10)


print("========================================")


