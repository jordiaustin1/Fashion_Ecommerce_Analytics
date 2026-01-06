import pandas as pd
import mysql.connector

# EXTRACT
df = pd.read_csv("dataset/data_produk.csv")

# 2. TRANSFORM
df["price"] = df["price"].astype(int)
df["category"] = df["category"].str.strip().str.title()
df["shop_name"] = df["shop_name"].str.strip()
df["colour"] = df["colour"].str.strip()
df["item_name"] = df["item_name"].str.strip()


# 3. LOAD
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="ecommerce_id"
)
cursor = conn.cursor()

# -----------------------
# DIM: CATEGORY
# -----------------------
for category in df["category"].drop_duplicates():
    cursor.execute(
        "INSERT IGNORE INTO dim_category (category_name) VALUES (%s)",
        (category,)
    )
conn.commit()

cursor.execute("SELECT category_id, category_name FROM dim_category")
category_map = {name: cid for cid, name in cursor.fetchall()}

# -----------------------
# DIM: PRODUCT (WITH category_id)
# -----------------------
product_df = df[["item_name", "description", "category"]].drop_duplicates()

for _, row in product_df.iterrows():
    cursor.execute(
        """
        INSERT IGNORE INTO dim_product (item_name, description, category_id)
        VALUES (%s, %s, %s)
        """,
        (
            row["item_name"],
            row["description"],
            category_map[row["category"]]
        )
    )
conn.commit()

cursor.execute("SELECT product_id, item_name FROM dim_product")
product_map = {name: pid for pid, name in cursor.fetchall()}

# -----------------------
# DIM: SHOP
# -----------------------
for shop in df["shop_name"].drop_duplicates():
    cursor.execute(
        "INSERT IGNORE INTO dim_shop (shop_name) VALUES (%s)",
        (shop,)
    )
conn.commit()

cursor.execute("SELECT shop_id, shop_name FROM dim_shop")
shop_map = {name: sid for sid, name in cursor.fetchall()}

# -----------------------
# DIM: COLOUR
# -----------------------
for colour in df["colour"].drop_duplicates():
    cursor.execute(
        "INSERT IGNORE INTO dim_colour (colour_name) VALUES (%s)",
        (colour,)
    )
conn.commit()

cursor.execute("SELECT colour_id, colour_name FROM dim_colour")
colour_map = {name: cid for cid, name in cursor.fetchall()}

# -----------------------
# FACT TABLE
# -----------------------
for _, row in df.iterrows():
    cursor.execute(
        """
        INSERT INTO fact_products
        (product_id, shop_id, colour_id, price)
        VALUES (%s, %s, %s, %s)
        """,
        (
            product_map[row["item_name"]],
            shop_map[row["shop_name"]],
            colour_map[row["colour"]],
            row["price"]
        )
    )

conn.commit()
cursor.close()
conn.close()

print("ETL completed successfully!")
