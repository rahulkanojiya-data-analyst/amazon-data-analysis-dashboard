import pandas as pd
sal=pd.read_excel('Sales project.xlsx')
print(sal)
print(sal.info())
print(sal.columns)
print(sal.isnull().sum())
sal.dropna(subset=["rating_count"],inplace=True)
print(sal.info())
sal["discounted_price"] = sal["discounted_price"].astype(str).str.replace("â‚¹", "")
sal["discounted_price"] = sal["discounted_price"].str.replace(",", "")
sal["discounted_price"] = sal["discounted_price"].astype(float)

# Clean actual price
sal["actual_price"] = sal["actual_price"].astype(str).str.replace("â‚¹", "")
sal["actual_price"] = sal["actual_price"].str.replace(",", "")
sal["actual_price"] = sal["actual_price"].astype(float)
print(sal.head(5))
sal["rating_count"] = sal["rating_count"].astype(str).str.replace(",", "")
sal["rating_count"] = pd.to_numeric(sal["rating_count"], errors="coerce")
sal["rating_count"].fillna(0, inplace=True)
sal.drop_duplicates(subset="product_id",inplace=True)

top_products = sal.sort_values(by="rating_count", ascending=False)[
    ["product_name", "rating", "rating_count"]
].head(10)
print(top_products)
sal["main_category"] = sal["category"].str.split("|").str[0]

sal.groupby("main_category")["rating_count"].sum().sort_values(ascending=False)
print(sal.head(10))
sal.to_excel("cleaned_amazon_data.xlsx", index=False)

