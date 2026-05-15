print("PART A\n")


def add_item(item, cart=[]):
    cart.append(item)
    return cart


print(add_item("apple"))
print(add_item("banana"))
print(add_item("milk", cart=["bread"]))
print(add_item("eggs"))

print("\nPART B\n")


def add_item_fixed(item, cart=None):

    if cart is None:
        cart = []

    cart.append(item)

    return cart


print(add_item_fixed("apple"))
print(add_item_fixed("banana"))
print(add_item_fixed("milk", ["bread"]))
print(add_item_fixed("eggs"))


print("\nPART C\n")


def create_cart(owner, discount=0):

    return {
        "owner": owner,
        "items": [],
        "discount": discount
    }


def add_to_cart(cart, name, price, qty=1):

    item = {
        "name": name,
        "price": price,
        "qty": qty
    }

    cart["items"].append(item)


def update_price(price_tuple, new_price):

    try:
        price_tuple[0] = new_price

    except TypeError:
        print("Tuples are immutable, cannot modify values")


def calculate_total(cart):

    total = 0

    for item in cart["items"]:

        total += item["price"] * item["qty"]

    discount_amount = (total * cart["discount"]) / 100

    final_total = total - discount_amount

    return final_total


cart1 = create_cart("Ravi", 10)

add_to_cart(cart1, "Rice", 50, 2)
add_to_cart(cart1, "Milk", 30, 1)

cart2 = create_cart("Sita", 5)

add_to_cart(cart2, "Bread", 40, 2)
add_to_cart(cart2, "Eggs", 10, 12)

print("Cart 1")
print(cart1)

print("Total:", calculate_total(cart1))

print()

print("Cart 2")
print(cart2)

print("Total:", calculate_total(cart2))

print()

price_data = (100,)

update_price(price_data, 200)


# Discussion Points

# discount=0 is safe because integers are immutable.
# cart=[] is dangerous because lists are mutable and shared between calls.

# Rebinding means assigning a new object reference.
# Mutating means changing the existing object itself.

# Mutable types:
# list, dict, set

# Immutable types:
# tuple, str, int

# When a list is passed into a function and modified,
# changes reflect outside because lists are mutable
# and both variables point to the same object.