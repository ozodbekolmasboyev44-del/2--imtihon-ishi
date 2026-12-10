prices = [15000, 25000, 10000, 45000, 30000, 5000]
jami = 0
max = prices[0]
for price in prices:
    if price > max:
        max = price
for price in prices:
    if price > 20000:
        print("Narxi 20000 dan katta:", price)
        jami += price
for price in prices:
    if price < 20000:

        print("Narxi 20000 dan kichik:", price)
        jami += price





print("Maxsulotlar narxi yig'indisi:",jami)
print(f"Eng qimmat maxsulot {max} narxi")



