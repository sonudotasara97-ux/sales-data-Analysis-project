import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

print("My First Data Science Project")
print("All Libraries Imported Successfully")
# Create Customer Sales Dataset

data = {
    'Customer': ['Amit', 'Rahul', 'Priya', 'Neha', 'Riya',
                 'Ankit', 'Simran', 'Karan', 'Pooja', 'Rohit'],

    'Product': ['Laptop', 'Mobile', 'Laptop', 'Tablet', 'Mobile',
                'Laptop', 'Tablet', 'Mobile', 'Laptop', 'Tablet'],

    'Sales': [50000, 20000, 55000, 15000, 25000,
              60000, 18000, 22000, 52000, 17000],

    'Profit': [8000, 3000, 9000, 2000, 4000,
               10000, 2500, 3500, 8500, 2200]
}

df = pd.DataFrame(data)

print(df)
# Step 2: Sales Analysis

import matplotlib.pyplot as plt
import seaborn as sns

# Product-wise total sales
product_sales = df.groupby("Product")["Sales"].sum()

# Create bar chart
plt.figure(figsize=(8, 5))
product_sales.plot(kind="bar")

plt.title("Product Wise Sales Analysis")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)

plt.show()
# Step 3: Product Wise Profit Analysis

product_profit = df.groupby("Product")["Profit"].sum()

plt.figure(figsize=(8, 5))

product_profit.plot(kind="bar", color="green")

plt.title("Product Wise Profit Analysis")
plt.xlabel("Product")
plt.ylabel("Total Profit")
plt.xticks(rotation=0)

plt.show()
# Step 4: Customer Wise Sales Analysis

plt.figure(figsize=(10, 5))

plt.bar(df["Customer"], df["Sales"])

plt.title("Customer Wise Sales Analysis")
plt.xlabel("Customer Name")
plt.ylabel("Sales Amount")

plt.xticks(rotation=45)

plt.tight_layout()
plt.show()
# Top Performing Product

top_product = df.groupby("Product")["Profit"].sum()

print("\nTop Performing Product:")
print(top_product.sort_values(ascending=False))

plt.figure(figsize=(8,5))

top_product.sort_values().plot(kind="bar", color="green")

plt.title("Top Performing Product")
plt.xlabel("Product")
plt.ylabel("Total Profit")

plt.tight_layout()
plt.show()


# Final Business Summary

print("\n===== SALES ANALYSIS SUMMARY =====")

print("Total Sales:", df["Sales"].sum())

print("Total Profit:", df["Profit"].sum())

print("Best Performing Product:",
      top_product.idxmax())

print("Lowest Performing Product:",
      top_product.idxmin())

plt.show()
plt.savefig("Sales_Analysis.png")
plt.show()
plt.savefig("Sales_Analysis.png")