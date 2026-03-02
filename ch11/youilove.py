numbers = [42, 17, 23, 56, 9, 34]

min_value = numbers[0]

for num in numbers:
    if num < min_value:
        min_value = num

print("최솟값:", min_value)