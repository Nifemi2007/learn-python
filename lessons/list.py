
# # odd_numbers = list(map(lambda x: (2*x) - 1 ,  range(1,8)))
# odd_numbers = list(range(1,10,2))
# even_numbers = list(range(2,10,2))
# reverse_numbers = list(range(10, -1, -1))
# print(odd_numbers[::-1])
# print(odd_numbers)
# print(even_numbers)
# print(reverse_numbers)

# mylist = odd_numbers[:]
# mylist = odd_numbers[::]
# print(mylist)

# Mutating list
drinks = ["vanilla", "beverages","coke", "fanta", "juice"]
poped_drink = drinks.pop(3)
print(poped_drink)
print(drinks)

if "juice" in drinks:
   drinks.remove("juice")
print(drinks)

alph = ['a', 'c', 'x','z','d',"f", 'h']
alph.sort()
print(alph)

alphTuple = ('a', 'c', 'x','z','d',"f", 'h')
alphList = list(alphTuple)
# to use sort on tuple you have to convert it to list
alphList.sort(reverse=True)
print(alphList)

alphsort = sorted(alphTuple, reverse=True)
print(alphsort)
# def prime(n):
#     result = []
#     for i in range(n+1):
#         if i <=3 and i >1:
#             result +=[i]
#         for j in range(2,(i//2) + 1):
#             if i % 2 == 0:
#                 break
#             elif i%3 == 0:
#                 break
#             elif i % j == 0:
#                 break
#             else:
#                 result += [i]
#                 break
#     return result

# print(prime(90))