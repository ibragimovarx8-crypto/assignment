def read_amount(text):
    text = text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    num = int(text)
    if not (1<=num and num<=10):
        raise ValueError("amount must be from 1 to 10")
    return num

assert read_amount(" 3 ") == 3
assert read_amount("10") == 10

stock = {"vanilla": 8, "chocolate": 6, "mango": 5, "strawberry": 7}


def sell(stock, flavour, amount):
    cups = stock[flavour]
    if cups < amount:
            raise ValueError(f"only {cups} left")
    else:
        stock[flavour] = stock[flavour] - amount

test = {"vanilla": 8, "chocolate": 6}
sell(test, "vanilla", 2)
assert test == {"vanilla": 6, "chocolate": 6}

def handle_line(stock, line):

    arr = line.split(":")
    if len(arr) != 2:
        raise ValueError("use the format 'flavour: amount'")

    flavour = arr[0].strip().lower()
    amount = read_amount(arr[1])
    sell(stock, flavour, amount)
    return flavour, amount

test = {"vanilla": 8, "chocolate": 6}
assert handle_line(test, " vanilla: 3") == ("vanilla", 3)
assert test == {"vanilla": 5, "chocolate": 6}

sold = {}
accepted = 0
rejected = 0

while True:
    line = input("Enter a sale: ")
    if line.strip().lower() == "done":
        break
    try:
        flavour, amount = handle_line(stock, line)
        sold[flavour] = sold.get(flavour, 0) + amount
        accepted += 1
        print(f"{line} -> sold")
    except ValueError as error:
        rejected += 1
        print(f"{line} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{line} -> unknown flavour '{error.args[0]}'")


print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if sold:
    print("Sold:")
    for flavour, amount in sold.items():
        print(f"  {flavour}: {amount}")

    best = max(sold, key=sold.get)
    print(f"Best seller: {best} ({sold[best]} cups)")
else:
    print("Sold: none")
out = [flavour for flavour, cups in stock.items() if cups == 0]
if out:
    print(f"Out of stock: {', '.join(out)}")
else:
    print("Out of stock: none")
