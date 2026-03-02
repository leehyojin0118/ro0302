# mex4.py
print("실행파일 = mex4.py")

# 클래스 정의
class Cvalue:
    def __init__(self):
        self.lista = []

    def add(self, num):
        self.lista.append(num)

    def fprint(self):
        print(self.lista)

# 함수 정의
def plus(a, b):
    c = a + b
    return c

# 내장변수(하위모듈)
print(__name__)   # mex4

if __name__ == "__main__":
    # 객체(변수) 생성
    p1 = Cvalue()
    p1.add(1)
    p1.add(2)
    p1.add(3)
    p1.fprint()