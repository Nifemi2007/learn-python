for i in range(1,5):
    print(i)

points = [(1,3), (5,6), (1,7)]

for x,y in points:
    print(f"{x = } and {y = }")



# A dictionary
record = {
    "James":30,
    "Kemi": 50,
    "Mike": 10,
    "Daniel":23,
}

# .keys(), .values(), .items()
for name, score in record.items():
    print(name, "scored",score)


# import asyncio

# class AsyncRange:
#     def __init__(self, start, end):
#         self.data = range(start, end)

#     async def __aiter__(self):
#         for index in self.data:
#             await asyncio.sleep(0.5)
#             yield index

# async def main():
#     async for index in AsyncRange(0, 5):
#         print(index)

# asyncio.run(main())

new_numbers = [4,2,4,2,5,6,4,2,7,5,6,4,1,13,4,3,5]

maximum = new_numbers[0]
minimum = new_numbers[0]
for value in new_numbers:
    if value > maximum: 
        maximum = value

    if value < minimum:
        minimum = value

print(maximum)
print(minimum)


