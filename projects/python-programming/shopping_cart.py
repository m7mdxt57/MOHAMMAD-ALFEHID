"""Online shopping cart: a menu-driven console app built with two classes.

ItemToPurchase holds one product; ShoppingCart adds, removes and updates
items and prints totals and descriptions.
"""


class ItemToPurchase:
    def __init__(self, item_name="none", item_price=0, item_quantity=0, item_description="none"):
        self.item_name = item_name
        self.item_price = item_price
        self.item_quantity = item_quantity
        self.item_description = item_description

    def print_item_cost(self):
        print(f"{self.item_name} {self.item_quantity} @ ${self.item_price} = ${self.item_quantity * self.item_price}")

    def print_item_description(self):
        print(f"{self.item_name}: {self.item_description}")


class ShoppingCart:
    def __init__(self, customer_name="John Doe", current_date="January 1, 2016"):
        self.customer_name = customer_name
        self.current_date = current_date
        self.cart_items = []

    def add_item(self, item):
        self.cart_items.append(item)

    def remove_item(self, item_name):
        for item in self.cart_items:
            if item.item_name == item_name:
                self.cart_items.remove(item)
                return
        print("Item not found in cart. Nothing removed.")

    def modify_item(self, modified_item):
        for item in self.cart_items:
            if item.item_name == modified_item.item_name:
                item.item_quantity = modified_item.item_quantity
                return
        print("Item not found in cart. Nothing modified.")

    def get_num_items_in_cart(self):
        return sum(item.item_quantity for item in self.cart_items)

    def get_cost_of_cart(self):
        return sum(item.item_quantity * item.item_price for item in self.cart_items)

    def print_total(self):
        print(f"\n{self.customer_name}'s Shopping Cart - {self.current_date} Number of Items: {self.get_num_items_in_cart()}")
        for item in self.cart_items:
            item.print_item_cost()
        print(f"\nTotal: ${self.get_cost_of_cart()}")

    def print_descriptions(self):
        print(f"\n{self.customer_name}'s Shopping Cart - {self.current_date} \nItem Descriptions")
        for item in self.cart_items:
            item.print_item_description()


def print_menu():
    print("\nMENU\na - Add item to cart\nr - Remove item from cart\nc - Change item quantity\n"
          "i - Output items' descriptions\no - Output shopping cart\nq - Quit")


def execute_menu(choice, cart):
    if choice == 'a':
        item = ItemToPurchase()
        item.item_name = input("Enter the item name: ")
        item.item_description = input("Enter the item description: ")
        item.item_price = int(input("Enter the item price: "))
        item.item_quantity = int(input("Enter the item quantity: "))
        cart.add_item(item)
    elif choice == 'r':
        cart.remove_item(input("Enter name of item to remove: "))
    elif choice == 'c':
        modified_item = ItemToPurchase()
        modified_item.item_name = input("Enter the item name: ")
        modified_item.item_quantity = int(input("Enter the new quantity: "))
        cart.modify_item(modified_item)
    elif choice == 'i':
        cart.print_descriptions()
    elif choice == 'o':
        cart.print_total()
    elif choice == 'q':
        print("Goodbye!")
    else:
        print("Invalid option. Please try again.")


if __name__ == "__main__":
    shopping_cart = ShoppingCart()
    while True:
        print_menu()
        user_choice = input("Choose an option: ")
        execute_menu(user_choice, shopping_cart)
        if user_choice == 'q':
            break
