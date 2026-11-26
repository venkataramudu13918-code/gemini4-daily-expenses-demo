expenses = [
    {"day": "Day 1", "category": "Food", "amount": 120, "status": "Paid"},
    {"day": "Day 2", "category": "Travel", "amount": 80, "status": "Paid"},
    {"day": "Day 3", "category": "Study", "amount": 200, "status": "Pending"},
    {"day": "Day 4", "category": "Food", "amount": 150, "status": "Paid"},
    {"day": "Day 5", "category": "Travel", "amount": 100, "status": "Paid"},
]

total = 0

print("--- Expense Report ---")
for item in expenses:
    total += item["amount"]
    if item["status"] == "Pending":
        print(f"{item['day']} | {item['category']} | Rs.{item['amount']} -> Check Payment")
    else:
        print(f"{item['day']} | {item['category']} | Rs.{item['amount']} -> Completed")

average = total / len(expenses)
print(f"\nTotal Expense: Rs.{total}")
print(f"Average Expense: Rs.{average}") 
