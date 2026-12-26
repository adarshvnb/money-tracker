# Money Tracker

A small Python tool for personal finance: track monthly salary and expenses, keep outside-food spending within a cap, and check progress toward a savings goal.

## Features
- Monthly salary input
- EMI expense
- Household expense
- Outside food / spending tracker with a monthly cap (e.g. 100 AED) and remaining cap
- Other expenses list
- Total expenses and remaining money
- Savings target (e.g. 5,00,000 INR), months, AED to INR conversion, total saved, shortfall, and monthly amount needed to reach the target
- A monthly summary report printed at the end

## Usage
```bash
python money_tracker.py
```

Enter your monthly salary, EMI expense, household expense, outside food spent and its monthly cap, and any other expenses (comma-separated, or 0). Then enter your savings target in INR, the number of months, and the AED to INR rate. The remaining money after expenses is treated as your monthly saving, and a monthly summary report is printed at the end.

## Example
```
Monthly salary (AED): 2250
EMI expense (AED): 680
Household expense (AED): 610
Outside food spent (AED): 100
Outside food monthly cap (AED): 100
Other expenses (AED, comma-separated, or 0): 0
Savings target (INR): 500000
Months: 24
AED to INR rate: 25.28

--- Monthly Summary ---
Salary: 2250 AED
EMI expense: 680 AED
Household expense: 610 AED
Outside food spent: 100 AED
Outside food cap: 100 AED
Outside food cap remaining: 0 AED
Other expenses: 0 AED
Total expenses: 1390 AED
Remaining money / monthly saving: 860 AED
Total saved in 24 months: 20640 AED = 521971 INR
Target: 500000 INR
Shortfall: 0 INR
Monthly needed to reach target: 824 AED
```

## What I learned
- Python functions, lists, loops and user input
- Tracking expenses against a monthly spending cap
- Currency conversion and goal-based saving
