stock = {"rose": 12, "tulip": 8, "lily": 6, "daisy": 10}
def read_amount(text):
    cleaned = text.strip()
    if not cleaned.isdigit():
        raise ValueError("amount must be a whole number")
    amount = int(cleaned)
    if amount < 1 or amount > 20:
        raise ValueError("amount must be from 1 to 20")
    return amount

def sell(stock, flower, amount):
    current = stock[flower]
    if amount > current:
        raise ValueError(f"only {current} left")
    stock[flower] -= amount

def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'flower: amount'")
    flower_part, amount_part = line.split(":")
    flower = flower_part.strip().lower()
    amount = read_amount(amount_part)
    sell(stock, flower, amount)
    return flower, amount

def main():
    current_stock = stock.copy()
    sold={}
    accepted = 0
    rejected = 0

    while True:
        sale = input("Enter a sale: ")
        if sale.strip().lower() == "done":
            break

        try:
            flower, amount = handle_line(current_stock, sale)
        except ValueError as error:
            rejected += 1
            print(f"{sale} -> {error}")
        except KeyError as error:
            rejected += 1
            print(f"{sale} -> unknown flower {error}")
        else:
            sold[flower] = sold.get(flower, 0) + amount
            accepted += 1
            print(f"{sale} -> sold")
    print(f"Accepted: {accepted}")
    print(f"Rejected: {rejected}")

    if not sold:
        print("Sold: none")
    else:
        print("Sold: ")
        best_flower = None
        best_amount = 0

        for flower, count in sold.items():
            print(f"{flower}: {count}")
            if count > best_amount:
                best_amount = count
                best_flower = flower
        print(f"Best seller : {best_flower} ({best_amount} flowers)")
    out_of_stock = []
    for flower, count in current_stock.items():
        if count == 0:
            out_of_stock.append(flower)

    if out_of_stock:
        print(f"Out of stock: {' ,'.join(out_of_stock)}")
    else:
        print("Out of stock: none")
if __name__ == "__main__":
    main()        