class OrderProcessor:
    def __init__(self):
        self.__users = {}
        self.__cur_user = None
        self.__cart = {}
        self.__products = {
            "apple": {"price": 20, "stock": 10},
            "orange": {"price": 25, "stock": 8},
            "banana": {"price": 15, "stock": 10},
            "milk": {"price": 20, "stock": 10},
            "cucumber": {"price": 20, "stock": 10}
        }

    def handle_order(self):
        self.__auth_flow()
        self.__shopping_flow()
        self.__manage_cart()
        self.__checkout()

    def __auth_flow(self):
        while not self.__cur_user:
            print("\n1 - Sign up\n2 - Log in")
            choice = input("Choose: ").strip()
            if choice == "1":
                self.__register()
            elif choice == "2":
                self.__login()
            else:
                print("Wrong option")

    def __register(self):
        print("\nSign up")
        login = input("Login: ").strip()
        password = input("Password: ").strip()
        if not login or not password:
            print("Empty fields")
            return
        if login in self.__users:
            print("User already exists")
            return
        self.__users[login] = password
        print("Registration successful")

    def __login(self):
        print("\nLog in")
        login = input("Login: ").strip()
        password = input("Password: ").strip()
        if self.__users.get(login) != password:
            print("Wrong login or password")
            return
        self.__cur_user = login
        print(f"Hello, {login}")

    def __shopping_flow(self):
        while True:
            self.__show_products()
            product = input("\nProduct to add (or 'exit'): ").strip()
            if product.lower() == "exit":
                break
            if product not in self.__products:
                print("Product not found")
                continue
            qty = self.__get_quantity(product, self.__products[product]["stock"])
            self.__add_to_cart(product, qty)
            self.__show_cart_total()

    def __show_products(self):
        print("\nProducts:")
        for name, data in self.__products.items():
            print(f"{name:<10} {data['price']} грн ({data['stock']} шт)")

    def __get_quantity(self, product, max_qty):
        while True:
            try:
                qty = int(input("Quantity: "))
                if 0 < qty <= max_qty:
                    return qty
                print("Invalid quantity")
            except ValueError:
                print("Enter a number")

    def __add_to_cart(self, product, quantity):
        self.__cart[product] = self.__cart.get(product, 0) + quantity
        self.__products[product]["stock"] -= quantity
        print(f"Added {quantity} x {product} to cart")

    def __show_cart_total(self):
        total = sum(self.__products[p]["price"] * q for p, q in self.__cart.items())
        print(f"Current cart total: {total} грн")

    def __manage_cart(self):
        while True:
            if not self.__cart:
                print("\nYour cart is empty")
                return
            print("\nYour cart:")
            for p, q in self.__cart.items():
                print(f"{p} x{q} = {self.__products[p]['price'] * q} грн")
            print(f"Total: {sum(self.__products[p]['price'] * q for p, q in self.__cart.items())} грн")
            print("\nOptions: 1 - Change quantity, 2 - Remove item, 3 - Checkout")
            choice = input("Choose: ").strip()
            if choice == "1":
                self.__change_quantity()
            elif choice == "2":
                self.__remove_item()
            elif choice == "3":
                break
            else:
                print("Wrong option")

    def __change_quantity(self):
        product = input("Which product to change: ").strip()
        if product not in self.__cart:
            print("Product not in cart")
            return
        max_qty = self.__products[product]["stock"] + self.__cart[product]
        qty = self.__get_quantity(product, max_qty)
        self.__products[product]["stock"] += self.__cart[product] - qty
        self.__cart[product] = qty
        print(f"Updated {product} quantity to {qty}")
        self.__show_cart_total()

    def __remove_item(self):
        product = input("Which product to remove: ").strip()
        if product not in self.__cart:
            print("Product not in cart")
            return
        self.__products[product]["stock"] += self.__cart[product]
        del self.__cart[product]
        print(f"Removed {product} from cart")
        self.__show_cart_total()

    def __checkout(self):
        if not self.__cart:
            print("\nNo items to checkout")
            return
        print("\nOrder summary:")
        total = 0
        for product, qty in self.__cart.items():
            price = self.__products[product]["price"]
            total += price * qty
            print(f"{product} x{qty} = {price * qty} грн")
        print(f"\nTotal: {total} грн")
        print("Order placed")


order = OrderProcessor()
order.handle_order()
