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