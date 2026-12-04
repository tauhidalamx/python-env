items =["apple", "banana", "cherry", "date", "elderberry", "cherry", "fig", "grape", "honeydew", "kiwi"]
unique_items = set(items)
for item in items:
    if item in unique_items:
        print(f"{item} is a unique item.")  
        break
    unique_items.add(item)