import sys
import storage
import utils


def add_item(name, qty, price):

    items = storage.load_list()

    items.append({
        "name": name,
        "qty": int(qty),
        "price": float(price)
    })

    storage.save_list(items)

    print(f"Pievienots: {name} x{qty} ({price} EUR)")


def list_items():

    items = storage.load_list()

    if not items:
        print("Saraksts ir tukšs")
        return

    print("Iepirkumu saraksts:")

    for i, item in enumerate(items, 1):
        print(f"{i}. {item['name']} — {item['qty']} x {item['price']} EUR")


def total():

    items = storage.load_list()

    total_price = utils.calc_grand_total(items)

    print("Kopējā summa:", round(total_price, 2), "EUR")


def clear():

    storage.save_list([])

    print("Saraksts notīrīts")


def main():

    if len(sys.argv) < 2:
        print("Komandas: add, list, total, clear")
        return

    command = sys.argv[1]

    if command == "add":
        add_item(sys.argv[2], sys.argv[3], sys.argv[4])

    elif command == "list":
        list_items()

    elif command == "total":
        total()

    elif command == "clear":
        clear()

    else:
        print("Nezināma komanda")


if __name__ == "__main__":
    main()