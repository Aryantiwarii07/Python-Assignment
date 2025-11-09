

from datetime import datetime
import os

def prompt_positive_number(prompt, allow_zero=False):
    while True:
        val = input(prompt).strip()
        try:
            num = float(val)
            if allow_zero:
                if num >= 0:
                    return num
            else:
                if num > 0:
                    return num
            print("Please enter a positive number.")
        except ValueError:
            print("Invalid number. Try again.")

def prompt_nonempty(prompt):
    while True:
        s = input(prompt).strip()
        if s:
            return s
        print("Input cannot be empty. Try again.")

def collect_meals():
    print("\n--- Meal Entry ---")
    while True:
        n_raw = input("How many meals do you want to enter? ").strip()
        try:
            n = int(n_raw)
            if n >= 0:
                break
            else:
                print("Please enter 0 or a positive integer.")
        except ValueError:
            print("Please enter a valid whole number (e.g., 3).")

    meal_names = []
    calories = []
    for i in range(1, n+1):
        print(f"\nMeal #{i}:")
        name = prompt_nonempty("  Meal name (e.g., Breakfast): ")
        cal = prompt_positive_number("  Calories for this meal: ")
        meal_names.append(name)
        calories.append(cal)

    return meal_names, calories

def print_report(meal_names, calories, daily_limit):
    num = len(calories)
    total = sum(calories)
    avg = (total / num) if num else 0.0

    print("\n" + "="*44)
    print("DAILY CALORIE REPORT".center(44))
    print("="*44 + "\n")

    print(f"{'Meal Name':<20}{'Calories':>12}")
    print("-"*32)

    for name, cal in zip(meal_names, calories):
        print(f"{name:<20}{cal:>12.2f}")

    print("\n" + "-"*32)
    print(f"{'Total:':<20}{total:>12.2f}")
    if num:
        print(f"{'Average per meal:':<20}{avg:>12.2f}")
    else:
        print(f"{'Average per meal:':<20}{'N/A':>12}")

    print(f"\nDaily limit: {daily_limit:.2f}")
    if total > daily_limit:
        diff = total - daily_limit
        print(f"WARNING: You have exceeded your daily limit by {diff:.2f} calories.")
    else:
        diff = daily_limit - total
        print(f"Good job — you are within the limit by {diff:.2f} calories.")

    return {
        "num_meals": num,
        "total": total,
        "average": avg,
        "limit": daily_limit,
        "exceeded": total > daily_limit,
        "difference": abs(diff)
    }

def save_log(meal_names, calories, summary, filename=None):
    if filename is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"calorie_log_{timestamp}.txt"

    lines = []
    lines.append("Daily Calorie Tracker Session")
    lines.append(f"Timestamp: {datetime.now().isoformat(sep=' ', timespec='seconds')}")
    lines.append("")
    lines.append(f"{'Meal Name':<20}{'Calories':>12}")
    lines.append("-"*32)
    for name, cal in zip(meal_names, calories):
        lines.append(f"{name:<20}{cal:>12.2f}")
    lines.append("-"*32)
    lines.append(f"{'Total:':<20}{summary['total']:>12.2f}")
    if summary['num_meals']:
        lines.append(f"{'Average:':<20}{summary['average']:>12.2f}")
    else:
        lines.append(f"{'Average:':<20}{'N/A':>12}")
    lines.append(f"Daily limit: {summary['limit']:.2f}")
    if summary['exceeded']:
        lines.append(f"Status: EXCEEDED by {summary['difference']:.2f} calories")
    else:
        lines.append(f"Status: WITHIN limit by {summary['difference']:.2f} calories")

    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))
        print(f"\nSession saved to: {os.path.abspath(filename)}")
    except Exception as e:
        print(f"Failed to save session: {e}")

def show_sample_menu():
    print("Welcome to the Daily Calorie Tracker CLI.")
    print("This tool helps you log meals, compute total & average calories,")
    print("compare against your daily limit, and optionally save a session log.\n")

def main():
    show_sample_menu()

    meal_names, calories = collect_meals()

    daily_limit = prompt_positive_number("\nEnter your daily calorie limit: ", allow_zero=False)

    summary = print_report(meal_names, calories, daily_limit)

    while True:
        save = input("\nDo you want to save this session to a file? (y/n): ").strip().lower()
        if save in ("y","yes"):
            custom = input("Enter filename to save (leave blank for automatic name): ").strip()
            filename = custom if custom else None
            save_log(meal_names, calories, summary, filename)
            break
        elif save in ("n","no"):
            print("Session not saved.")
            break
        else:
            print("Please answer 'y' or 'n'.")

    print("\nThank you for using the Daily Calorie Tracker. Goodbye!")

if __name__ == "__main__":
    main()