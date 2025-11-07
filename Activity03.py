# Product List Manager

products = []
prices = []

num = int(input("Enter number of products: "))

for i in range(num):
    name = input(f"Enter product {i+1} name: ")
    price = float(input(f"Enter price of {name}: "))
    products.append(name)
    prices.append(price)

print("\n----------------------------------------:>")
print("Product List:")
print(products)
print("Price List:")
print(prices)
print("----------------------------------------:>")

while True:
    print("\nChoose an action:")
    print("1 - Add a new product")
    print("2 - Remove a product")
    print("3 - Sort products by price")
    print("4 - Search for a product")
    choice = input("Enter your choice: ")

    if choice == "1":
        new_name = input("\nEnter new product name: ")
        new_price = float(input(f"Enter price of {new_name}: "))
        products.append(new_name)
        prices.append(new_price)
        print(f"\n{new_name} added successfully!")

    elif choice == "2":
        rem_name = input("\nEnter the product name to remove: ")
        if rem_name in products:
            i = products.index(rem_name)
            products.pop(i)
            prices.pop(i)
            print(f"\n{rem_name} removed successfully!")
        else:
            print("\nProduct not found.")

    elif choice == "3":
        print("\nSort by price:")
        print("1 - Ascending")
        print("2 - Descending")
        order = input("Enter your choice: ")
        data = list(zip(prices, products))
        if order == "1":
            data.sort()
            print("\nProducts sorted in ascending order by price!")
        elif order == "2":
            data.sort(reverse=True)
            print("\nProducts sorted in descending order by price!")
        prices, products = zip(*data)
        prices = list(prices)
        products = list(products)

    elif choice == "4":
        search = input("\nEnter product name to search: ")
        if search in products:
            i = products.index(search)
            print("\nProduct Found!")
            print(f"{search} - Price: {prices[i]}")
        else:
            print("\nProduct not found.")

    else:
        print("\nInvalid choice.")

    print("\n----------------------------------------:>")
    print("Updated Product List:")
    print(products)
    print("Price List:")
    print(prices)
    print("------------------------------------------:>")

    again = input("\nDo you want to continue? (yes/no): ").lower()
    if again != "yes":
        print("\nProgram terminated.")
        print("Thank you for using the Product List Manager!")
        break
