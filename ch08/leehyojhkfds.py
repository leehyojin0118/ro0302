# arr = [3, 6, 9, 12]


# arr[0], arr[2] = arr[2],arr[0]
# print(arr)


# a = [3, 6, 7, 4, 9, 10, 13]


# for i in range(len(a)):
#     if a[i] % 2 == 0:
#         first_even = i
#         break


# for i in range(len(a)-1, -1, -1):
#     if a[i] % 2 == 1:
#         last_odd = i
#         break


# a[first_even], a[last_odd] = a[last_odd], a[first_even]

# print(a)

# arr = [5, 8, 2, 10, 3]

# max = arr[0]

# for i in arr:
#     if i > max:
#         max = i

# print("최대값:", max)





def sum_dict(d):

    total = 0

    for value in d.values():

        total += value

    return total

data = {'a': 10, 'b': 20, 'c': 30}

print(sum_dict(data))