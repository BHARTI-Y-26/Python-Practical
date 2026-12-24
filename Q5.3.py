# Name: Bharti Yadav
# Roll Number: 10381
# Unit: 5
# Question Number: 5.3

import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create 12-month business dataset
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
              "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],

    "Revenue": [50000, 55000, 60000, 58000, 65000, 70000,
                75000, 72000, 80000, 85000, 90000, 95000],

    "Expenses": [30000, 32000, 35000, 34000, 37000, 40000,
                 42000, 41000, 45000, 47000, 50000, 52000],

    "Advertising_Spend": [5000, 6000, 7000, 6500, 8000, 9000,
                          9500, 8500, 10000, 11000, 12000, 13000]
}

df = pd.DataFrame(data)

# Step 2: Calculate profit
df["Profit"] = df["Revenue"] - df["Expenses"]

# Step 3: Category-wise sales
category_sales = {
    "Electronics": 250000,
    "Clothing": 180000,
    "Food": 120000,
    "Furniture": 150000
}

# Step 4: Create order value data
order_values = [
    500, 700, 800, 900, 1000, 1200, 1500,
    1800, 2000, 2200, 2500, 2800, 3000,
    3500, 4000, 4500, 5000, 5500, 6000
]

# Step 5: Create 2x2 dashboard
fig, axes = plt.subplots(2, 2, figsize=(13, 9))

fig.suptitle(
    "EXECUTIVE BUSINESS ANALYTICS DASHBOARD",
    fontsize=16,
    fontweight="bold"
)

# Chart 1: Revenue vs Expenses
axes[0, 0].plot(
    df["Month"], df["Revenue"],
    marker="o", label="Revenue"
)

axes[0, 0].plot(
    df["Month"], df["Expenses"],
    marker="s", label="Expenses"
)

axes[0, 0].set_title("Monthly Revenue vs Expenses")
axes[0, 0].set_xlabel("Month")
axes[0, 0].set_ylabel("Amount (Rs.)")
axes[0, 0].legend()
axes[0, 0].grid(True)

# Chart 2: Advertising Spend vs Profit
axes[0, 1].scatter(
    df["Advertising_Spend"],
    df["Profit"],
    marker="o"
)

axes[0, 1].set_title("Advertising Spend vs Profit")
axes[0, 1].set_xlabel("Advertising Spend (Rs.)")
axes[0, 1].set_ylabel("Profit (Rs.)")
axes[0, 1].grid(True)

# Chart 3: Category-wise Sales
axes[1, 0].bar(
    category_sales.keys(),
    category_sales.values()
)

axes[1, 0].set_title("Category-wise Sales")
axes[1, 0].set_xlabel("Product Category")
axes[1, 0].set_ylabel("Sales (Rs.)")
axes[1, 0].tick_params(axis="x", rotation=15)

# Chart 4: Order Value Distribution
axes[1, 1].hist(
    order_values,
    bins=6,
    edgecolor="black"
)

axes[1, 1].set_title("Order Value Distribution")
axes[1, 1].set_xlabel("Order Value (Rs.)")
axes[1, 1].set_ylabel("Frequency")

# Step 6: Adjust layout and save dashboard
plt.tight_layout(rect=[0, 0, 1, 0.95])

plt.savefig("dashboard.png", dpi=300)

plt.show()

print("Dashboard created and saved successfully.")