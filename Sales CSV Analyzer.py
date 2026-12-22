

import pandas as pd
import random

# =========================================
# PART 1: GENERATE SALES DATASET
# =========================================

random.seed(42)

products = {
    "Laptop": ("Electronics", 50000),
    "Phone": ("Electronics", 80000),
    "Mouse": ("Accessories", 1500),
    "Keyboard": ("Accessories", 2500),
    "Chair": ("Furniture", 12000),
    "Table": ("Furniture", 20000),
    "Monitor": ("Electronics", 25000),
    "Headphones": ("Accessories", 5000)
}

cities = ["Colombo", "Kandy", "Galle", "Jaffna", "Matara"]

records = []

for i in range(100):
    product = random.choice(list(products.keys()))
    category, price = products[product]

    quantity = random.randint(1, 10)
    revenue = quantity * price

    records.append({
        "Order ID": 1001 + i,
        "Product": product,
        "Category": category,
        "Quantity": quantity,
        "Price": price,
        "Revenue": revenue,
        "City": random.choice(cities),
        "Date": pd.Timestamp("2026-01-01") +
                pd.Timedelta(days=random.randint(0, 180))
    })

df = pd.DataFrame(records)

df.to_csv("sales_data.csv", index=False)

print("100 sales records created successfully!")


# =========================================
# PART 2: SALES CSV ANALYZER
# =========================================

# Get CSV filename from user
filename = input("\nEnter CSV filename: ")

# Load CSV file
df = pd.read_csv(filename)

print("\n===================================================================================")
print("                     SALES DATA ANALYZER                     ")
print("===================================================================================")

# Dataset information
print("\nDATASET INFORMATION\n")
df.info()
print ("----------------------------------------------------------------------------------")

# Dataset shape
print("\nDATASET SHAPE\n")
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])
print ("----------------------------------------------------------------------------------")

# First records
print("\nFIRST 5 RECORDS\n")
print(df.head())
print ("----------------------------------------------------------------------------------")

# Last records
print("\nLAST 5 RECORDS\n")
print(df.tail())
print ("----------------------------------------------------------------------------------")

# Convert Date into datetime
df["Date"] = pd.to_datetime(df["Date"])

# Calculate Revenue
df["Revenue"] = df["Quantity"] * df["Price"]

# Total revenue
total_revenue = df["Revenue"].sum()

print("\nTOTAL REVENUE")
print("Total Revenue:", total_revenue)

# Highest-value order
highest_order = df.loc[df["Revenue"].idxmax()]
print ("----------------------------------------------------------------------------------")

print("\nHIGHEST VALUE ORDER\n")
print(highest_order)
print ("----------------------------------------------------------------------------------")

# Save analyzed CSV
df.to_csv("sales_data_analyzed.csv", index=False)

print("\nFILE SAVED\n")
print("sales_data_analyzed.csv")

print("\n=============================== ANALYSIS COMPLETED ===============================")
