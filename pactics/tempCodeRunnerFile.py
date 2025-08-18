# if d == "Fri":      # Break can stop the loop
    #     break

    # if d == "Fri":      # continue can skip the current index
    #     continue



# x = 6
# y = 5
# z = 5

# print(x & z)  # This will not work as expected due to operator precedence



# # for i in range(1, 3):
#     j = 1
#     while j < 1:
#         print(i, j)
#         j += 1
    



# def aoa(name = "World"):
#     print("\nHello", name)

# name = input("Enter your name: ")
# aoa(name)

# def square(number):                  # Recursive function example
#     return number * number
# print(square(number=int(input("Enter a number: "))))


x = lambda a, b: a + b  # Lambda function example
print(x(a = int(input("Enter first number: ")), b= int(input("Enter second number: "))))  # Output: 8