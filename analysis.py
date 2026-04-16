import pandas as pd

df = pd.read_csv("sales_data.csv")

print("First 5 rows:")
print(df.head())
print()

print("Shape of dataset:")
print(df.shape)
print()

print("Column names:")
print(df.columns)
print()

print("Dataset info:")
print(df.info())
print()

print("Summary statistics:")
print(df.describe())

print("Full dataset:")
print(df)
print()

print("Product column:")
print(df["Product"])
print()

print("Product and Price columns:")
print(df[["Product", "Price"]])
print()

print("Items with price greater than 100:")
print(df[df["Price"] > 100])
print()

print("Items in Electronics category:")
print(df[df["Category"] == "Electronics"])
print()

print("Items with quantity greater than 3:")
print(df[df["Quantity"] > 3])
print()

df["TotalSales"] = df["Quantity"] * df["Price"]

print("Dataset with TotalSales column:")
print(df)
print()

print("Sorted by Price (highest first):")
print(df.sort_values("Price", ascending=False))
print()

print("Sorted by TotalSales (highest first):")
print(df.sort_values("TotalSales", ascending=False))
print()

'''

After running, answer these yourself:
	1.	Which product has the highest price?
	2.	Which product has the highest total sales?
	3.	How many items are in Electronics?
	4.	Which items have quantity greater than 3?
	5.	What is the TotalSales for Notebook?
 '''
print("product has the highest price:")
print(df.sort_values("Price", ascending=False).head(1))
print()

print("product has the highest total sales:")
print(df.sort_values("TotalSales", ascending=False).head(1))
print()

print("Items in Electronics category:")
print(df[df["Category"] == "Electronics"].shape[0])
print()

print("Items with quantity greater than 3:")
print(df[df["Quantity"] > 3])
print()


print("Total sales of Notebook:")
print(df[df["Product"] == "Notebook"]["TotalSales"])
print()

print("Total sales of Notebook:")
print(df[df["Product"] == "Notebook"]["TotalSales"].values[0])
print()



print("Dataset with TotalSales:")
print(df)
print()

print("Category-wise total sales:")
category_sales = df.groupby("Category")["TotalSales"].sum()
print(category_sales)
print()

print("Category-wise average price:")
category_avg_price = df.groupby("Category")["Price"].mean()
print(category_avg_price)
print()

print("Category-wise total quantity sold:")
category_quantity = df.groupby("Category")["Quantity"].sum()
print(category_quantity)
print()

print("Category-wise sales sorted highest first:")
print(category_sales.sort_values(ascending=False))
print()

print("Top category by total sales:")
print(category_sales.sort_values(ascending=False).head(1))
print()


print("Product-wise total sales:")
product_wise_sales = df.groupby("Product")["TotalSales"].sum()
print(product_wise_sales.sort_values(ascending=False))
print()

print("Top product by total sales:")
product_wise_sales = df.groupby("Product")["TotalSales"].sum()
print(product_wise_sales.sort_values(ascending=False).head(1))
print()