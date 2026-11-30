def read_amount(text):
    text = text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    num = int(text)
    if num < 1 or num > 12:
        raise ValueError("amount must be from 1 to 12")
    return num


def sell(stock, spice, amount):
    packs = stock[spice]
    if amount > packs:
        raise ValueError(f"only {packs} left")
    stock[spice] = packs - amount


def handle_line(stock, line):
    parts = line.split(":")
    if len(parts) != 2:
        raise ValueError("use the format 'spice: amount'")
    name = parts[0].strip().lower()
    amount = read_amount(parts[1])
    sell(stock, name, amount)
    return (name, amount)


assert read_amount(" 3 ") == 3
assert read_amount("12") == 12

test = {"cumin": 9, "pepper": 7}
sell(test, "cumin", 2)
assert test == {"cumin": 7, "pepper": 7}

test = {"cumin": 9, "pepper": 7}
assert handle_line(test, " Cumin : 3") == ("cumin", 3)
assert test == {"cumin": 6, "pepper": 7}


stock = {"cumin": 9, "pepper": 7, "barberry": 5, "saffron": 3}
sold = {}
accepted = 0
rejected = 0

while True:
    sale = input("Enter a sale: ")
    if sale.strip().lower() == "done":
        break
    try:
        spice, amount = handle_line(stock, sale)
        sold[spice] = sold.get(spice, 0) + amount
        accepted = accepted + 1
        print(f"{sale} -> sold")
    except ValueError as error:
        rejected = rejected + 1
        print(f"{sale} -> {error}")
    except KeyError as error:
        rejected = rejected + 1
        print(f"{sale} -> unknown spice {error}")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if len(sold) == 0:
    print("Sold: none")
else:
    print("Sold:")
    for spice, packs in sold.items():
        print(f"  {spice}: {packs}")

    best_spice = ""
    best_packs = 0
    for spice, packs in sold.items():
        if packs > best_packs:
            best_spice = spice
            best_packs = packs
    print(f"Best seller: {best_spice} ({best_packs} packs)")

empty = []
for spice, packs in stock.items():
    if packs == 0:
        empty.append(spice)

if len(empty) == 0:
    print("Out of stock: none")
else:
    print(f"Out of stock: {', '.join(empty)}")
