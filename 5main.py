fruits = ("Olma", "Banan", "Uzum", "Anor", "Olma")

count = 0
for fruit in fruits:
    if fruit == "Olma":
        count += 1

index = fruits.index("Uzum")
print(f"Olma {count} ta uchragan")
print("Uzum index:",index)
print(fruits[:3])
for fruit in fruits:
    print(fruit)
