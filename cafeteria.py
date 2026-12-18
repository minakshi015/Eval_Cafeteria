"""Cafeteria Menu and Daily Specials""" 
Menu = [
    ("Tomato Soup", 3.50),
    ("Grilled Cheese Sandwich", 4.25),
    ("Veggie Wrap", 5.00),
    ("Chicken Curry", 6.75),
    ("Fish and Chips", 8.00),
    ("Garden Salad", 4.00),
    ("Apple Pie", 2.25),
]
def menu_lines():
    """Display the cafeteria menu."""
    lines=[]
    for name, price in Menu:
        lines.append(f"{name:<25}${price:.2f}")
    return lines

def print_menu():
    """Print the cafeteria menu."""
    print("---Cafeteria Menu---")
    for line in menu_lines():
        print(line)
        
def price_of(item_name):
    """Return the price of a menu item."""
    for name, price in Menu:
        if name == item_name:
            return price
    return 0.0

def find_special(day):
    chosen =day.strip().lower()
    if chosen == "monday":
        return ("Tomato Soup", 0.20)
    elif chosen == "tuesday":
        return ("Grilled Cheese Sandwich", 0.10)
    elif chosen == "wednesday":
        return ("Veggie Wrap" , 0.15)   
    elif chosen == "thursday":
        return ("Chicken Curry", 0.25)
    elif chosen == "friday":
        return ("Fish and Chips", 0.30)
    else :
        return (None, 0.0)
    
def discounted_price(price, discount):
    """Calculate the discounted price."""
    return round(price * (1.0 - discount ), 2)

def main():
    """Main function to display the menu and handle user input."""
    
    print_menu()
    day = input("Enter the day of the week : ")
    item, discount = find_special(day)
    if item is None:
        print(f"Sorry, there is no special day")
    else:
        full_price = price_of(item)
        sale_price = discounted_price(full_price, discount)  # Assuming a 10% discount for specials
        print(f"Todays special: {item}")
        print(f" Was ${full_price:.2f}, now ${sale_price:.2f}")
        print(f"Sale price: ${sale_price:.2f}")
        print("Discount value:", discount )
        print("Discount type:" ,type(discount))

    
        
if __name__ == "__main__":
    main()