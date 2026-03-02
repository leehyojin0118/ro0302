# def calculate_area(length, width=10):
#     return length * width
# print(calculate_area(5))
# print(calculate_area(5, 20))



# def add_numbers(a, b):
#     return a + b
# print(add_numbers(10,20))





# def add_numbers(a, b):

#     result = a + b
#     return result

# result = add_numbers(1,5)
# print(result)


# def message() :
#     print("A")
#     print("B")
# message()
# print("C")
# message()






# print("A")
# def message() :
#     print("B")
# print("C")
# message()





# def check_odd_even(num):
#     if num % 2 == 0:
#         return "Even"
#     else:
#         return "Odd"


# print(check_odd_even(4))  
# print(check_odd_even(7))  














# def check_odd_even(n):
#     if n % 2 ==0:
#         print("Even")
#     else:
#         print("Odd")
#     return n

# print(check_odd_even(4))
# print(check_odd_even(7))



def calculate_average(num_list):
    total = sum(num_list)
    return total / len(num_list)


num_list = [10, 20, 30, 40, 50]
average = calculate_average(num_list)
print("평균:", average)