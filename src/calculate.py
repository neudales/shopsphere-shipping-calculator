BASE_FEE = 5
ADDITIONAL_RATE = 2
DESTINATION = "HQ"


def validate_weight(raw_input):
    """Validate that the parcel weight is a whole number >= 1."""
    if isinstance(raw_input, bool):
        raise ValueError("Error: That is not a valid whole number. Please try again.")

    text = str(raw_input).strip()

    if "." in text or "-" in text:
        raise ValueError("Error: Decimals or Negatives are not allowed! Please try again.")

    try:
        weight = int(text)
    except ValueError:
        raise ValueError("Error: That is not a valid whole number. Please try again.")

    if weight < 1:
        raise ValueError("Error: Weight must be at least 1 kg. Please try again.")

    return weight


def calculate_shipping_fee(weight):
    """Calculate base, additional, and total shipping fee in RM."""
    additional_kg = weight - 1
    additional_fee = additional_kg * ADDITIONAL_RATE
    total_fee = BASE_FEE + additional_fee
    return BASE_FEE, additional_fee, total_fee


def main():
    print("=== ShopSphere Shipping Fee Calculator ===")
    print(f"Destination: {DESTINATION}")
    print("Minimum weight is 1KG, price is RM5 for the first KG and +RM2 per additional KG")
    print("*Please enter whole numbers only (no decimals)*\n")

    while True:
        user_input = input("Enter weight (KG): ")
        try:
            weight = validate_weight(user_input)
            break
        except ValueError as error:
            print(error)

    base_fee, additional_fee, total_fee = calculate_shipping_fee(weight)

    print("\nStatus: Ready for Dispatch to HQ")
    print(f"Destination: {DESTINATION}")
    print(f"Parcel Weight: {weight} KG")
    print(f"Base Cost: RM {base_fee}")
    print(f"Additional Cost: RM {additional_fee}")
    print(f"Total Cost: RM {total_fee}")


if __name__ == "__main__":
    main()