# 글래스 정의






# class 클래스명:
#     코드블록
#     #맴버 변수(=필드)
#     변수명 = 데이터 값
#     #맴버 함수(=매서드)

#     def 함수명(self,매개변수):
#         # 맴버 변수
#         self.변수명  = 데이터 값
#         return 반환값
    

# #객체 생성(생성자 함수 사용)
# 객체변수명 = 클래스명()
    

# #객체 접급
# 객체변수명.변수명
# 객체변수명.함수명


class Pizzaclass:

    def order(self):
        # 맴버 변수
        print("주문하다.")
        self.kind  = 10
    

combo = Pizzaclass()


combo.order()         #맴버 함수 호출


print(combo.kind)   #맴버변수 접근







