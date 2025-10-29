"""Simple Daily Budget Calculator."""


def prompt_float(prompt: str) -> float:
    """Prompt the user for a floating-point number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def prompt_int(prompt: str) -> int:
    """Prompt the user for an integer greater than zero."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")
            continue
        if value <= 0:
            print("Please enter a number greater than zero.")
            continue
        return value


def main() -> None:
    """Run the daily budget calculator interactively."""
    total_money = prompt_float("Enter your total money (in your currency): ")
    days = prompt_int("Enter how many days you want it to last: ")
    daily_budget = total_money / days
    print(f"You can spend {daily_budget:.2f} per day.")


if __name__ == "__main__":
    main()
