import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="PakWheels Viewer", layout="wide")
st.title("PakWheels Car Data Viewer")

# Load CSV
csv_file = "cars_data_cleaned.csv"
try:
    df = pd.read_csv(csv_file)
except Exception as e:
    st.error(f"Could not load {csv_file}: {e}")
    st.stop()

st.subheader("Dataset (first 100 rows)")
st.dataframe(df.head(100))

st.subheader("Summary Statistics")
st.write(df.describe(include='all'))

# Price plot if exists
if "price_clean" in df.columns:
    st.subheader("Price Distribution")
    fig_price, ax_price = plt.subplots()
    df["price_clean"].dropna().plot(kind="hist", bins=30, ax=ax_price)
    ax_price.set_xlabel("Price (PKR)")
    st.pyplot(fig_price)
else:
    st.info("Column 'price_clean' not found - add price cleaning step first.")

# Extract brand from title
df["brand"] = df["title"].str.split().str[0]

# Top 10 most expensive cars
top10_expensive = df.sort_values("price_clean", ascending=False).head(10)

# Cheapest car
cheapest_car = df.loc[df["price_clean"].idxmin()]

# Top 10 car brands by number of listings
top_brands = df["brand"].value_counts().head(10)

# Subplots: Top 10 expensive, Cheapest, Top brands
fig_sub, axes = plt.subplots(3, 1, figsize=(14, 18))

# 1️⃣ Top 10 Most Expensive Cars
axes[0].barh(top10_expensive["title"], top10_expensive["price_clean"], color="red")
axes[0].set_title("Top 10 Most Expensive Cars")
axes[0].set_xlabel("Price (PKR)")
axes[0].invert_yaxis()

# 2️⃣ Cheapest Car
axes[1].barh(cheapest_car["title"], cheapest_car["price_clean"], color="green")
axes[1].set_title("Cheapest Car")
axes[1].set_xlabel("Price (PKR)")

# 3️⃣ Top 10 Car Companies by Listings
axes[2].bar(top_brands.index, top_brands.values, color="orange")
axes[2].set_title("Top 10 Car Companies by Listings")
axes[2].set_xlabel("Brand")
axes[2].set_ylabel("Number of Cars Listed")
axes[2].tick_params(axis='x', rotation=45)

plt.tight_layout()
st.subheader("Summary Visuals")
st.pyplot(fig_sub)

# Standalone Top 10 Most Expensive Cars figure
fig_top10, ax_top10 = plt.subplots(figsize=(12,6))
ax_top10.barh(top10_expensive["title"], top10_expensive["price_clean"])
ax_top10.set_title("Top 10 Most Expensive Cars (Standalone)")
ax_top10.set_xlabel("Price (PKR)")
ax_top10.set_ylabel("Car")
ax_top10.invert_yaxis()
st.pyplot(fig_top10)
