def add_price(prices_list, price):
    prices_list.append(price)

def get_average_price(prices_list):
    if not prices_list:
        return 0
    return sum(prices_list) / len(prices_list)

def get_max_price(prices_list):
    if not prices_list:
        return 0
    return max(prices_list)

prices_list = []
while True:
    print("1. Add price | 2. Average | 3. Highest | q. Quit")
    choice = input("Choice: ")
    if choice == "1":
        price = input("Price: ")
        if price.replace(".", "", 1).isdecimal():
            add_price(prices_list, float(price))
        else:
            print("Invalid price")
    elif choice == "2":
        print(get_average_price(prices_list) if prices_list else "No prices available")
    elif choice == "3":
        print(get_max_price(prices_list) if prices_list else "No prices available")
    elif choice == "q":
        break
    else:
        print("Invalid choice")
