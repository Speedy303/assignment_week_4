stock = {"cumin": 9, "pepper": 7, "barberry": 5, "saffron": 3}

def read_amount(text):
    text = text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    amount = int(text)
    if amount < 1 or amount > 12:
        raise ValueError("amount must be from 1 to 12")
    return amount


def sell(stock, spice, amount):
    left = stock[spice]
    if amount > left:
        raise ValueError(f"only {left} left")
    stock[spice] = left - amount


def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'spice: amount'")
    parts = line.split(":")
    spice = parts[0].strip().lower()
    amount = read_amount(parts[1])
    sell(stock, spice, amount)
    return (spice, amount)


assert read_amount(" 3 ") == 3
assert read_amount("12") == 12

test = {"cumin": 9, "pepper": 7}
sell(test, "cumin", 2)
assert test == {"cumin": 7, "pepper": 7}

test = {"cumin": 9, "pepper": 7}
assert handle_line(test, " Cumin : 3") == ("cumin", 3)
assert test == {"cumin": 6, "pepper": 7}


sold = {}
accepted = 0
rejected = 0

line = input("Enter a sale: ")

while line.strip().lower() != "done":
    try:
        spice, amount = handle_line(stock, line)
    except ValueError as error:
        rejected += 1
        print(f"{line} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{line} -> unknown spice {error}")
    else:
        sold[spice] = sold.get(spice, 0) + amount
        accepted += 1
        print(f"{line} -> sold")
    line = input("Enter a sale: ")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if len(sold) == 0:
    print("Sold: none")
else:
    print("Sold:")
    for spice, packs in sold.items():
        print(f"  {spice}: {packs}")

    best = None
    best_count = 0
    for spice, packs in sold.items():
        if packs > best_count:
            best = spice
            best_count = packs
    print(f"Best seller: {best} ({best_count} packs)")

empty = []
for spice, packs in stock.items():
    if packs == 0:
        empty.append(spice)

if len(empty) == 0:
    print("Out of stock: none")
else:
    names = ", ".join(empty)
    print(f"Out of stock: {names}")
