from models import Product, Store


def print_menu():
    print("\n========== МЕНЮ ==========")
    print("1. Покажи всички продукти")
    print("2. Покажи продукти в наличност")
    print("3. Търси продукт по име")
    print("4. Сортирай продуктите по цена")
    print("5. Покажи общата стойност на склада")
    print("6. Добави нов продукт")
    print("7. Продай продукт")
    print("8. Покажи най-скъп продукт")
    print("9. Премахни продукт")
    print("0. Изход")


store = Store("Магазин за техника")

product1 = Product("P001", "Лаптоп Lenovo", "Лаптопи", 1250.00, 5)
product2 = Product("P002", "Мишка Logitech", "Аксесоари", 35.50, 20)
product3 = Product("P003", "Монитор Samsung", "Монитори", 399.99, 7)
product4 = Product("P004", "Клавиатура HyperX", "Аксесоари", 89.90, 0)
product5 = Product("P005", "Слушалки Sony", "Аудио", 149.90, 12)

store.add_product(product1)
store.add_product(product2)
store.add_product(product3)
store.add_product(product4)
store.add_product(product5)

while True:
    print_menu()
    choice = input("Изберете опция: ")

    if choice == "1":
        store.show_all_products()

    elif choice == "2":
        store.show_available_products()

    elif choice == "3":
        searched_text = input("Въведете име или част от име: ")
        results = store.search_by_name(searched_text)

        if len(results) == 0:
            print("Няма намерени продукти.")
        else:
            print("\n--- Намерени продукти ---")
            for product in results:
                print(product.info())

    elif choice == "4":
        sorted_products = store.sort_by_price()

        print("\n--- Продукти, сортирани по цена ---")
        for product in sorted_products:
            print(product.info())

    elif choice == "5":
        total_value = store.calculate_total_store_value()
        print(f"Обща стойност на всички продукти в склада: {total_value:.2f} лв.")

    elif choice == "6":
        code = input("Въведете код на продукта: ")
        name = input("Въведете име на продукта: ")
        category = input("Въведете категория: ")
        price = float(input("Въведете цена: "))
        quantity = int(input("Въведете количество: "))

        new_product = Product(code, name, category, price, quantity)
        store.add_product(new_product)

        print("Продуктът е добавен успешно.")

    elif choice == "7":
        code = input("Въведете код на продукта за продажба: ")
        quantity = int(input("Въведете количество за продажба: "))

        message = store.sell_product(code, quantity)
        print(message)

    elif choice == "8":
        product = store.get_most_expensive_product()

        if product is None:
            print("Няма продукти.")
        else:
            print("\n--- Най-скъп продукт ---")
            print(product.info())

    elif choice == "9":
        code = input("Въведете код на продукта за премахване: ")

        is_removed = store.remove_product(code)

        if is_removed:
            print("Продуктът е премахнат успешно.")
        else:
            print("Няма продукт с такъв код.")

    elif choice == "0":
        print("Край на програмата.")
        break

    else:
        print("Невалидна опция. Опитайте отново.")