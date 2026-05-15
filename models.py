class Product:
    def __init__(self, code, name, category, price, quantity):
        self.code = code
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity

    def info(self):
        return f"{self.code} | {self.name} | {self.category} | {self.price:.2f} лв. | наличност: {self.quantity}"

    def is_available(self):
        return self.quantity > 0

    def total_value(self):
        return self.price * self.quantity


class Store:
    def __init__(self, name):
        self.name = name
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def show_all_products(self):
        if len(self.products) == 0:
            print("Няма добавени продукти.")
            return

        print(f"\n--- Всички продукти в {self.name} ---")
        for product in self.products:
            print(product.info())

    def search_by_name(self, searched_text):
        found_products = []

        for product in self.products:
            if searched_text.lower() in product.name.lower():
                found_products.append(product)

        return found_products

    def find_by_code(self, code):
        for product in self.products:
            if product.code == code:
                return product

        return None

    def sort_by_price(self):
        return sorted(self.products, key=lambda product: product.price)

    def show_available_products(self):
        print("\n--- Продукти в наличност ---")
        has_available = False

        for product in self.products:
            if product.is_available():
                print(product.info())
                has_available = True

        if not has_available:
            print("Няма продукти в наличност.")

    def calculate_total_store_value(self):
        total = 0

        for product in self.products:
            total += product.total_value()

        return total

    def sell_product(self, code, quantity):
        product = self.find_by_code(code)

        if product is None:
            return "Няма продукт с такъв код."

        if quantity <= 0:
            return "Количеството трябва да бъде положително число."

        if product.quantity < quantity:
            return "Няма достатъчна наличност."

        product.quantity -= quantity
        total_price = product.price * quantity

        return f"Продадени са {quantity} бр. от {product.name}. Обща цена: {total_price:.2f} лв."

    def get_most_expensive_product(self):
        if len(self.products) == 0:
            return None

        return max(self.products, key=lambda product: product.price)

    def remove_product(self, code):
        product = self.find_by_code(code)

        if product is None:
            return False

        self.products.remove(product)
        return True