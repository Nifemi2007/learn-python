# def count_down(cups):
#     if cups <= 0:
#         print("Done!")
#         return
#     print("Cup: " + str(cups))
#     count_down(cups - 1)

# count_down(3)

# def count(num):
#     if num == 0:
#         print("Done")
#         return

#     print(f"count: {num}")
#     count(num - 1)

# count(5)

# def sum_stack(mugs):
#     if mugs <= 0:
#         return 1
#     return mugs + sum_stack(mugs - 1)

# print(sum_stack(4))

# def factorial(no):
#     if no <= 0:
#         return 1
#     return no * factorial(no-1)
# print(factorial(5))


# def skip_evens(start, end):
#     result = []
#     if start > end:
#         return []
#     else:
#         for n in range(start, end):
#             print(n)
#             if n % 2 == 0:
#                 continue
#             else:
#                 result.append(n)
#     return result


# print(skip_evens(1,10))


def recursion(num):
    if num == 0:
        print("completed")
        return
    print(f"done {num}")
    recursion(num - 1)
recursion(5)

def factorial(n):
    if n <= 1:
        return 1

    return n * factorial(n-1)
print(factorial(5))

number = [1,4,2,5,2,5,3,5,3]

sort = list(sorted(number))
addTwo = list(map(lambda x: x+2, number))
aboveTwo = list(filter(lambda x: x>2, number))
sortAboveTwo = list(sorted(aboveTwo))
print(sort)
print(addTwo)
print(aboveTwo)
print(sortAboveTwo)

def function(n):
    if n==4:
        return n
    else:
        return 2*function(n+1)
        
print(function(2))

# def count(n):
#     return count(n + 1)

# count(1)
# import sys

# print(sys.getrecursionlimit())

# import sys

# print("Recursion limit:", sys.getrecursionlimit())

# # def test(n):
# #     print(n)
# #     test(n + 1)

# # test(1)