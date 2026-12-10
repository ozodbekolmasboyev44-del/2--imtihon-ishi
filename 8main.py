text = input("Matin kiriting: ")
count1 = 0
count2 = 0
for i in text:
    count1 += 1
    if i in "a":
        count2 += 1

print("\nBelgilar soni:",count1)
print(f"a {count2} ta uchragan")
print(text.upper())
print(text[::-1])

