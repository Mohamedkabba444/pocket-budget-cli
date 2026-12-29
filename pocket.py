# This is a money tracker application

print("=== POCKET ===")
print('Your "pocket-sized" money tracker')

print()

name = input("What is your name?: ").strip().title()
print(f"Welcome, {name}!")

print() 

monthly_income = int(input("What is your monthly income?: "))

while monthly_income <= 0:
    print("Monthly income must be more than 0.")
    monthly_income = int(input("What is your monthly income?: "))

food_budget = int(input("Food budget: "))
rent_budget = int(input("Rent budget: "))
travel_budget = int(input("Travel budget: "))

total_budget = food_budget + rent_budget + travel_budget

while True:
    savings = input("Do you have savings? (yes/no): ").strip().lower()
    match savings:
        case "yes" | "y":
            has_savings = True
            break
        case "no" | "n":
            has_savings = False
            break
        case _:
            print("Please type yes or no.")

print()

left_over = monthly_income - total_budget
daily_budget = left_over // 30
balance = left_over % 30
is_over_budget = total_budget > monthly_income
is_healthy = (not is_over_budget) and (rent_budget <= monthly_income / 2)
is_treat_allowed = not is_over_budget and (daily_budget >= 20 or has_savings)

print(f"{name}'s budget".upper())
print(f"{'Category':<20}{'Budget':>10}", f"{'Food':<20}{food_budget:>10,.2f}", f"{'Rent':<20}{rent_budget:>10,.2f}", f"{'Travel':<20}{travel_budget:>10,.2f}", f"{'Total Budget':<20}{total_budget:>10,.2f}", sep="\n")

print()

if is_over_budget:
    print(f"{'Over budget by':<20}{total_budget - monthly_income:>10,.2f}")
else:
    print(f"{'Left over':<20}{left_over:>10,.2f}", f"{'Per day':<20}{daily_budget:>10,.2f}", f"{'Remainder':<20}{balance:>10,.2f}", sep="\n")
print()
print(f"Over budget: {is_over_budget}", f"Healthy budget: {is_healthy}", f"Treat allowed: {is_treat_allowed}", sep="\n")

if is_over_budget:
    print("Status: Over budget")
elif daily_budget >= 30:
    print("Status: Comfortable")
elif daily_budget >= 10:
    print("Status: Okay")
else:
    print("Status: Tight")

if is_over_budget and rent_budget > monthly_income / 2:
    print("Tip: Look for cheaper rent")
elif is_over_budget and rent_budget <= monthly_income / 2:
    print("Tip: Cut your food or travel budget")
elif not is_over_budget and not has_savings:
    print("Tip: Start saving")
else:
    print("Tip: Keep it up")

print()

if left_over > 0:
    skip_month = int(input("Which month will you skip? (1-6, or 0 for none): "))
    while not (0 <= skip_month <= 6):
        print("Please enter a number from 0 to 6.")
        skip_month = int(input("Which month will you skip? (1-6, or 0 for none): "))

    print("If you save what's left:")
    total = 0
    for month in range(1, 7):
        if skip_month == month:
            print(f"Month {month:<14}{'Skipped':>10}")
            continue
        total += left_over
        print(f"Month {month:<14}{total:>10,.2f}")

print()

print("Date: ", end="") # Keep label out of sep="/" so it doesn't get a slash after the colon
print("2026", "12", "22", sep="/") # Isolate slash formatting from the label and trailing status
print("Loading...", end=" ") 
print("done")
