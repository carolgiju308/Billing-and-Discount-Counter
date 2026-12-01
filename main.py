"""Simple membership discount calculator."""

DISCOUNTS = {
    "vegetables": 0.05,
    "beverages": 0.10,
    "dairy": 0.13,
    "clothing": 0.20,
    "accessories": 0.30,
    "packed food": 0.17,
    "grooming": 0.15,
}


def read_price():
    while True:
        try:
            price = float(input("Enter price: ").strip())
            if price < 0:
                print("Price cannot be negative.")
                continue
            return price
        except ValueError:
            print("Please enter a valid numeric price.")


def main():
    member = input("Are you a member? (yes/no): ").strip().casefold()
    if member not in {"yes", "no"}:
        print("Please answer yes or no.")
        return

    price = read_price()

    if member == "no":
        print("You are not eligible for member discounts.")
        print(f"Your total bill is {price:.2f}")
        return

    category = input("Enter the category of the item: ").strip().casefold()
    if category not in DISCOUNTS:
        print("Invalid category. No discount was applied.")
        print(f"Your total bill is {price:.2f}")
        return

    discount_rate = DISCOUNTS[category]
    discount_amount = price * discount_rate
    final_bill = price - discount_amount

    print(f"Member discount: {discount_rate:.0%}")
    print(f"Discount amount: {discount_amount:.2f}")
    print(f"Your new total is {final_bill:.2f}")


if __name__ == "__main__":
    main()
