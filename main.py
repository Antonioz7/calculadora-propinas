# main.py
from calculadora import calcular_cuenta_completa


def request_number(message: str, value_type: type = float, minimum: float = 0):
    while True:
        try:
            value = value_type(input(message))
            if value < minimum:
                print(f"  Value must be greater than or equal to {minimum}. Try again.")
                continue
            return value
        except ValueError:
            print("  Invalid number. Try again.")


def show_tip_menu() -> float:
    print("\n  Choose a tip percentage:")
    print("  [1] 10%")
    print("  [2] 15%")
    print("  [3] 20%")
    print("  [4] Custom")

    tip_options = {"1": 10.0, "2": 15.0, "3": 20.0}

    while True:
        choice = input("\n  Your choice (1-4): ").strip()

        if choice in tip_options:
            return tip_options[choice]
        elif choice == "4":
            return request_number("  Enter percentage: ", float, 0)
        else:
            print("  Invalid option. Choose between 1 and 4.")


def display_bill_summary(result: dict[str, float], tip_percentage: float) -> None:
    divider = "-" * 35
    print(f"\n  {divider}")
    print("  BILL SUMMARY")
    print(f"  {divider}")
    print(f"  Subtotal:          ${result['subtotal']:>10.2f}")
    print(f"  Tip ({tip_percentage:.0f}%):           ${result['propina']:>10.2f}")
    print(f"  {divider}")
    print(f"  TOTAL:             ${result['total']:>10.2f}")
    print(f"  {divider}")
    print(f"  Per person:        ${result['por_persona']:>10.2f}")
    print(f"  {divider}\n")


def main() -> None:
    print("\n" + "=" * 37)
    print("      TIP CALCULATOR")
    print("=" * 37)

    while True:
        subtotal = request_number("\n  Bill total: $", float, 0)
        tip_percentage = show_tip_menu()
        num_people = request_number("\n  How many people? ", int, 1)

        result = calcular_cuenta_completa(subtotal, tip_percentage, int(num_people))

        display_bill_summary(result, tip_percentage)

        again = input("  Calculate another bill? (y/n): ").strip().lower()
        if again != "y":
            print("\n  Goodbye!\n")
            break


if __name__ == "__main__":
    main()