# Numbers = [1, 2, 3, 4, 5]

# for num in Numbers:
#     print(num)


# fruits = ['바나나', '파인애플', '복숭아', '사과', '포도']

# for fruit in fruits:
#     print(fruit)
#     if '사과' in fruit:
#         print("사과를 찾았습니다!")


# def solution(a, b):
#     sum = a + b
#     sub = a - b
#     multi = a * b
#     return sum, sub, multi


# result = solution(10, 5)
# print("합:", result[0])
# print("차:", result[1])
# print("곱:", result[2])


def total_sum(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total



num = int(input("숫자를 입력하세요: "))
print("1부터", num, "까지의 합:", total_sum(num))