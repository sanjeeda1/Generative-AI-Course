prices = [120, 350, 'abc', 500, -200, 800]
total = 0
for price in prices:
    try:
        if price < 0:
            raise ValueError("Negative price not allowed")
        if price > 0:
            total += price
            print("Running total:", total)
    except TypeError:
        print("Error: Invalid price:", price)
    except ValueError as e:
        print("Error:", e)
print("Total Bill:", total)
