import streamlit as st
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

st.title("Dynamic Pricing System")

# Load data
df = pd.read_csv("retail_sales_dataset.csv")

df.columns = [
    "transaction_id","date","customer_id","gender",
    "age","category","quantity","price","total_amount"
]

# Preprocessing
df['date'] = pd.to_datetime(df['date'])
df['month'] = df['date'].dt.month
df['day_of_week'] = df['date'].dt.dayofweek

df['competitor_price'] = df['price'] * (1 + np.random.uniform(-0.1, 0.1, len(df)))
df['price_diff'] = df['price'] - df['competitor_price']
df['revenue'] = df['price'] * df['quantity']

# Encode original categories for model
df['category'] = df['category'].astype('category').cat.codes

# Model
X = df[['price','competitor_price','price_diff','day_of_week','month','category','age']]
y = df['revenue']

model = LinearRegression()
model.fit(X, y)

# --- UI ---
st.subheader("Enter Product Details")

price = st.number_input("Enter Price", value=100)

# Expanded category list (user-friendly)
ui_categories = [
    "Electronics", "Clothing", "Beauty",
    "Groceries", "Furniture", "Toys",
    "Books", "Sports", "Automotive"
]

selected_category = st.selectbox("Category", ui_categories)

# Map UI categories → model categories
mapping = {
    "Electronics": 2,
    "Clothing": 1,
    "Beauty": 0,
    "Groceries": 0,
    "Furniture": 1,
    "Toys": 1,
    "Books": 0,
    "Sports": 2,
    "Automotive": 2
}

category = mapping[selected_category]

day = st.slider("Day of Week (0=Mon, 6=Sun)", 0, 6, 3)
month = st.slider("Month", 1, 12, 6)
age = st.slider("Customer Age", 18, 60, 25)

# Simulate competitor price
competitor_price = price * (1 + np.random.uniform(-0.1, 0.1))
price_diff = price - competitor_price

# Prediction
input_data = pd.DataFrame([[
    price, competitor_price, price_diff, day, month, category, age
]], columns=X.columns)

predicted_revenue = model.predict(input_data)[0]

# Suggested price
suggested_price = competitor_price * 1.1

# Output
st.subheader("Results")
st.write("Suggested Price:", round(suggested_price, 2))
st.write("Predicted Revenue:", round(predicted_revenue, 2))