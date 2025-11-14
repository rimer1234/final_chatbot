from datetime import datetime, timedelta

menu = {
    "burger": 10,
    "margherita pizza": 12,
    "house salad": 8,
    "alfredo": 11,
    "garlic bread": 2,
    "chocolate lava cake": 6
}

kids_menu = {
    "chicken nuggets": 5,
    "mini pizza": 6,
    "mac and cheese": 4,
    "fruit cup": 3,
    "ice cream sundae": 4
}

order_list = []  # stores ordered items

#og functions
def view_menu():
    print("\nMenu:")
    for item in menu:
        print("-", item, ": $", menu[item])

def check_specials():
    print("\nToday's Specials:")
    print("- grilled cheese: $15")
    print("- birthday cake: $6")

def place_order():
    print("\nLet's place your order.")
    while True:
        order = input("Enter the item you want (or 'done' when finished): ").lower()
        if order == "done":
            break
        if order in menu:
            order_list.append(order)
            print(f"{order} added to your order.")
            if order == "pasta alfredo" and "garlic bread" not in order_list:
                print("Suggestion: Add garlic bread for $2?")
        else:
            print("Sorry, that item is not on the menu.")
    
    allergy = input("Do you have any food allergies we should know about? (If none, type 'no'): ")
    if allergy.lower() != "no":
        print(f"Noted your allergy: {allergy}.")
    else:
        print("No allergies listed.")
    
    confirm = input("Do you want to confirm your order? (yes/no): ").lower()
    if confirm == "yes":
        print("Your order has been placed! Please pick it up at approximately", datetime.now() + timedelta(minutes=30))
    else:
        print("Order not confirmed.")

def make_reservation(name):
    print("\nLet's make a reservation.")
    date = input("Enter the date for your reservation (example: November 15): ")
    time = input("Enter the time (example: 7:00 PM): ")
    print(f"Reservation confirmed for {name} on {date} at {time}.")

def show_order_summary():
    if order_list:
        print("\nYour current order:")
        total = 0
        for item in order_list:
            print(f"- {item.title()}: ${menu[item]}")
            total += menu[item]
        print(f"Total: ${total}")
        change = input("Do you want to remove an item from your order? (yes/no): ").lower()
        if change == "yes":
            remove_item = input("Enter the item to remove: ").lower()
            if remove_item in order_list:
                order_list.remove(remove_item)
                print(f"{remove_item} removed from your order.")
            else:
                print("Item not in your order.")
    else:
        print("You haven't ordered anything yet.")

# children version of everything
def view_kids_menu():
    print("\nKids Menu:")
    for item in kids_menu:
        print("-", item, ": $", kids_menu[item])

def place_kids_order():
    print("\nLet's place your order from the Kids Menu.")
    while True:
        order = input("Enter the item you want (or 'done' when finished): ").lower()
        if order == "done":
            break
        if order in kids_menu:
            order_list.append(order)
            print(f"{order} added to your order.")
        else:
            print("Sorry, that item is not on the kids menu.")
    
    confirm = input("Do you want to confirm your order? (yes/no): ").lower()
    if confirm == "yes":
        print("Your order has been placed! Please pick it up at approximately", datetime.now() + timedelta(minutes=30))
    else:
        print("Order not confirmed.")

# run the chatbot and get stuff like age and name and age restrictions, etc....
def restaurant_chatbot():
    print("Welcome to Sharada's Super Restaurant.")
    name = input("What is your name? ")

    # Ask for age
    age = int(input("How old are you? "))


    is_kid = age < 13
    if is_kid:
        print(f"\nHi {name}! You're under 13, so you'll have access to the Kids Menu.")
    else:
        print(f"\nHi {name}! You have access to the full menu.")

    print(f"\nOkay, {name}. I can help you with a few things today.")

    while True:
        print("\nPlease choose an option:")
        print("1. View our menu")
        print("2. Check today's specials")
        print("3. Place an order")
        print("4. Make a reservation")
        print("5. Show order summary")
        print("6. Exit")

        choice = input("Enter the number of your choice: ")

        if choice == "1":
            if is_kid:
                view_kids_menu()
            else:
                view_menu()
        elif choice == "2":
            if is_kid:
                print("\nToday's Kids Specials:")
                print("- mini cupcake: $2")
                print("- small juice box: $1.5")
            else:
                check_specials()
        elif choice == "3":
            if is_kid:
                place_kids_order()
            else:
                place_order()
        elif choice == "4":
            make_reservation(name)
        elif choice == "5":
            show_order_summary()
        elif choice == "6":
            print(f"\nThank you for visiting Sharada's Restaurant, {name}. Have a nice day.")
            break
        else:
            print("That is not a valid option. Please enter a number from 1 to 6.")

if __name__ == "__main__":
    restaurant_chatbot()
