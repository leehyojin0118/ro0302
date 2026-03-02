# pinput.py
'''
ra = input("첫 번째 정수를 입력하세요: ")
rb = input("두 번째 정수를 입력하세요: ")

print(type(ra))
print(type(rb))

ra = int(ra)
rb = int(rb)

rc = ra + rb  # 산술 연산

print(ra, "+", rb, "값은", rc, "이다")


print("---------------")

ra = int(ra)
rb = int(rb)
print(type(ra))
print(type(rb))


rc = ra % rb
print(ra, "%", rb, "값은", rc, "이다")


'''

fa = input("1 실수 입력")
fb = input("2 실수 입력")

fa = float(fa)
fb = float(fb)

result = fa - fb  
print(fa, "-", fb, "=", result, "이다")

result = fa * fb  
print(fa, "*", fb, "=", result, "이다")

result = fa / fb  
print(fa, "/", fb, "=", result, "이다")