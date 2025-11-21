import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="PakWheels Viewer", layout="wide")
st.title("PakWheels Car Data Viewer")

# Load CSV safely
csv_file = "cars_data_cleaned.csv"
try:
    df = pd.read_csv(csv_file)
except Exception as e:
    st.error(f"Could not load {csv_file}: {e}")
    st.stop()

# CLEANING
# Extract brand safely
df["brand"] = df["title"].apply(lambda x: str(x).split()[0] if isinstance(x, str) else "Unknown")

# Show Dataset
st.subheader("Dataset (First 100 Rows)")
st.dataframe(df.head(100))

# Summary Stats
st.subheader("Summary Statistics")
try:
    st.write(df.describe(include='all'))
except:
    st.info("Some columns cannot be summarized.")

# Price Histogram
st.subheader("Price Distribution")
if "price_clean" in df.columns:
    fig_price, ax_price = plt.subplots()
    df["price_clean"].dropna().plot(kind="hist", bins=30, ax=ax_price)
    ax_price.set_xlabel("Price (PKR)")
    st.pyplot(fig_price)
else:
    st.warning("price_clean column missing!")

# Calculate top expensive, cheapest, brands
try:
    top10_expensive = df.sort_values("price_clean", ascending=False).head(10)
    cheapest_car = df.loc[df["price_clean"].idxmin()]
    top_brands = df["brand"].value_counts().head(10)
except:
    st.error("Error calculating price-based stats.")
    st.stop()

# Combined Summary Visuals
st.subheader("Summary Visuals")
fig_sub, axes = plt.subplots(3, 1, figsize=(14, 18))

# Top 10 Expensive
axes[0].barh(top10_expensive["title"], top10_expensive["price_clean"])
axes[0].set_title("Top 10 Most Expensive Cars")
axes[0].invert_yaxis()

# Cheapest Car
axes[1].barh([cheapest_car["title"]], [cheapest_car["price_clean"]])
axes[1].set_title("Cheapest Car")

# Brands
axes[2].bar(top_brands.index, top_brands.values)
axes[2].set_title("Top 10 Car Brands by Listings")
axes[2].tick_params(axis='x', rotation=45)

plt.tight_layout()
st.pyplot(fig_sub)

# Standalone top 10 expensive
st.subheader("Top 10 Most Expensive Cars (Standalone)")
fig_top10, ax_top10 = plt.subplots(figsize=(12, 6))
ax_top10.barh(top10_expensive["title"], top10_expensive["price_clean"])
ax_top10.invert_yaxis()
st.pyplot(fig_top10)
