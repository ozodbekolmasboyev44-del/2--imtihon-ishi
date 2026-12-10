numbers = [12, 5, 18, 7, 20, 3, 14, 9]
count = 0
for number in numbers:
    if number % 2 == 0:
        print("Juft",number)
        count += 1
    else:
        print("Toq",number)

print("Juft sonlar soni",count)