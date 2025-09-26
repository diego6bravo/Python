# ## Exercise Instructions

# 1. Extend the script to have a new function called `calculate_subtotal`.  
#  It should accept one argument which is the order list and return the sum   
#  of the prices of the items in the order list.

# 2. Implement `calculate_tax()` which calculates the tax of the subtotal.   
# The tax percentage is 15% of overall bill.

# 3. Implement `summarize_order()` which returns a list of the names of the items   
# that the customer ordered and the total amount (including tax) that they have to pay.  
#  The orders should show the name and price.


menu = {
    1: {"name": 'espresso',
        "price": 1.99},
    2: {"name": 'coffee', 
        "price": 2.50},
    3: {"name": 'cake', 
        "price": 2.79},
    4: {"name": 'soup', 
        "price": 4.50},
    5: {"name": 'sandwich',
        "price": 4.99}
}

# Answer 1
def calculate_subtotal(order):
    subtotal = 0
    for item in order:
        subtotal += item["price"]
    return subtotal
 
 # Answer 2
def calculate_tax(subtotal):
    tax = round(subtotal * 0.15, 2)
    return tax

# Answer 3
def summarize_order(order):
    subtotal = calculate_subtotal(order)
    tax = calculate_tax(subtotal)
    total = round(subtotal + tax, 2)

    names = [item["name"] for item in order]

    return names, total


# This function is provided for you, and will print out the items in an order
def print_order(order):
    print('You have ordered ' + str(len(order)) + ' items')
    items = []
    items = [item["name"] for item in order]
    print(items)
    return order

# This function is provided for you, and will display the menu
def display_menu():
    print("------- Menu -------")
    for selection in menu:
        print(f"{selection}. {menu[selection]['name'] : <9} | {menu[selection]['price'] : >5}")
    print()

# This function is provided for you, and will create an order by prompting the user to select menu items
def take_order():
    display_menu()
    order = []
    count = 1
    for i in range(3):
        item = input('Select menu item number ' + str(count) + ' (from 1 to 5): ')
        count += 1
        order.append(menu[int(item)])
    return order

def main():
    order = take_order()
    print_order(order)

    subtotal = calculate_subtotal(order)
    print("Subtotal for the order is: " + str(subtotal))

    tax = calculate_tax(subtotal)
    print("Tax for the order is: " + str(tax))

    subtotal = summarize_order(order)

    names, total = summarize_order(order)
    print(f"The items you ordered are: {', '.join(names)}")
    print(f"The total (including tax) is: {total}")

if __name__ == "__main__":
    main()