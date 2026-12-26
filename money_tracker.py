"""Money tracker: monthly salary, expenses, spending cap, and savings goal."""


def total_expenses(emi, household, outside_food, other_expenses):
    return emi + household + outside_food + sum(other_expenses)


def remaining_after_expenses(salary, expenses):
    return salary - expenses


def spending_cap_remaining(cap, spent):
    return cap - spent


def total_saved(monthly_aed, months):
    return monthly_aed * months


def to_inr(amount_aed, rate):
    return amount_aed * rate


def shortfall(target_inr, saved_inr):
    return max(target_inr - saved_inr, 0)


def monthly_needed(target_inr, months, rate):
    return target_inr / months / rate


def main():
    salary = float(input("Monthly salary (AED): "))
    emi = float(input("EMI expense (AED): "))
    household = float(input("Household expense (AED): "))
    outside_food = float(input("Outside food spent (AED): "))
    cap = float(input("Outside food monthly cap (AED): "))
    other_text = input("Other expenses (AED, comma-separated, or 0): ")
    other_expenses = [
        float(item.strip()) for item in other_text.split(",") if item.strip()
    ]
    target = float(input("Savings target (INR): "))
    months = int(input("Months: "))
    rate = float(input("AED to INR rate: "))

    expenses = total_expenses(emi, household, outside_food, other_expenses)
    remaining = remaining_after_expenses(salary, expenses)
    cap_remaining = spending_cap_remaining(cap, outside_food)
    saved_aed = total_saved(remaining, months)
    saved_inr = to_inr(saved_aed, rate)

    print()
    print("--- Monthly Summary ---")
    print(f"Salary: {salary:.0f} AED")
    print(f"EMI expense: {emi:.0f} AED")
    print(f"Household expense: {household:.0f} AED")
    print(f"Outside food spent: {outside_food:.0f} AED")
    print(f"Outside food cap: {cap:.0f} AED")
    print(f"Outside food cap remaining: {cap_remaining:.0f} AED")
    print(f"Other expenses: {sum(other_expenses):.0f} AED")
    print(f"Total expenses: {expenses:.0f} AED")
    print(f"Remaining money / monthly saving: {remaining:.0f} AED")
    print(f"Total saved in {months} months: {saved_aed:.0f} AED = {saved_inr:.0f} INR")
    print(f"Target: {target:.0f} INR")
    print(f"Shortfall: {shortfall(target, saved_inr):.0f} INR")
    print(f"Monthly needed to reach target: {monthly_needed(target, months, rate):.0f} AED")


if __name__ == "__main__":
    main()
