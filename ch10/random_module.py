import random

#시드 = 같은 결과 보장
# random.seed(42)

animals = ["똥 고양이","오리","도도새","고래","호랑이"]

print(random.choice(animals))

print("+++++++++++++++++++")
print(random.sample(animals, 2))
print(random.sample(animals, 3))



print("+++++++++++++++++++")
print(random.randint(1,45))
print(random.randint(1,45))
print(random.randint(1,45))
print(random.randint(1,45))
print(random.randint(1,45))
print(random.randint(1,45))