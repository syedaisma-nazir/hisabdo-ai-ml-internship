import pandas as pd


# Load transaction data
data = pd.read_csv("Day_15/sample_transactions.csv")


print("===== TRANSACTION DATA =====")
print(data)


# --------------------------------
# Total Spending
# --------------------------------

total_spending = data["amount"].sum()

print("\n===== TOTAL SPENDING =====")
print(f"Rs. {total_spending:,.2f}")


# --------------------------------
# Spending by Category
# --------------------------------

category_spending = (
    data.groupby("category")["amount"]
    .sum()
    .sort_values(ascending=False)
)

print("\n===== SPENDING BY CATEGORY =====")

print(category_spending)


# --------------------------------
# Percentage by Category
# --------------------------------

category_percentage = (
    category_spending / total_spending * 100
)

print("\n===== CATEGORY PERCENTAGES =====")

for category, percentage in category_percentage.items():

    print(
        f"{category}: "
        f"{percentage:.2f}%"
    )


# --------------------------------
# Highest Spending Category
# --------------------------------

highest_category = category_spending.idxmax()

highest_amount = category_spending.max()

print("\n===== HIGHEST SPENDING CATEGORY =====")

print(
    f"{highest_category}: "
    f"Rs. {highest_amount:,.2f}"
)


# --------------------------------
# Generate Insight
# --------------------------------

highest_percentage = category_percentage[
    highest_category
]

print("\n===== AI FINANCIAL INSIGHT =====")

print(
    f"Your highest spending category is "
    f"{highest_category}. "
    f"You spent Rs. {highest_amount:,.2f}, "
    f"which represents "
    f"{highest_percentage:.2f}% of your total spending."
)