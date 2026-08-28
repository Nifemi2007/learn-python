def get_item(items, index):
    # Bug to fix: invalid indexes should not crash the program.
    if index < 0 or index >= len(items):
        return "Index out of range"
    else:
        return items[index]
    pass

print(get_item([10,20,30],3))
