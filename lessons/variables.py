a = 10
b = a

a = 12
print(b)

arr = [1,3,4]
copyArr = arr
trueCopy = arr.copy()
arr[0] = 2

print(arr)
print(copyArr)
print(trueCopy)

result = print("result")
print(result)


a = 10000
b = 10000
print(id(a))
print(id(b))
print(a is b) #True

c = [1,2]
d = [1,2]
e = c.copy()
f = c
print(c is d) #False
print(c is e) #False
print(c is f) #True


print(-9//2)
print(9//2)

age = 18
print(18 <= age <= 25) #True
