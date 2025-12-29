# churn_app.py
import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

st.set_page_config(page_title="Churn Prediction", layout="wide")
st.title("📉 Customer Churn Prediction (Books to Scrape)")

# Load scraped data
books = pd.read_csv("books.csv")

# Simulate customers
np.random.seed(42)
customers = pd.DataFrame({
    "customer_id": [f"CUST_{i}" for i in range(200)],
    "avg_price_viewed": np.random.choice(books["price"], 200),
    "avg_rating_viewed": np.random.choice([1,2,3,4,5], 200),
    "sessions": np.random.randint(1, 10, 200),
    "purchases": np.random.randint(0, 5, 200),
    "recency_days": np.random.randint(1, 60, 200)
})
customers["churn"] = (customers["recency_days"] > 30).astype(int)

# Train model
X = customers[["avg_price_viewed","avg_rating_viewed","sessions","purchases","recency_days"]]
y = customers["churn"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Sidebar inputs
st.sidebar.header("Enter Customer Info")
avg_price = st.sidebar.number_input("Avg Price Viewed (£)", min_value=0.0, max_value=60.0, value=20.0)
avg_rating = st.sidebar.slider("Avg Rating Viewed", 1, 5, 3)
sessions = st.sidebar.slider("Sessions", 1, 10, 5)
purchases = st.sidebar.slider("Purchases", 0, 5, 2)
recency = st.sidebar.slider("Recency Days", 1, 60, 20)

# Predict churn
sample = pd.DataFrame([[avg_price, avg_rating, sessions, purchases, recency]],
                      columns=["avg_price_viewed","avg_rating_viewed","sessions","purchases","recency_days"])
pred = model.predict(sample)[0]
prob = model.predict_proba(sample)[0][1]

st.subheader("🔮 Prediction Result")
st.write("Churn:", "Yes" if pred==1 else "No")
st.write(f"Probability of Churn: {prob:.2f}")

# Show dataset stats
st.subheader("📊 Dataset Overview")
st.write(customers.head())

st.subheader("Churn Distribution")
st.bar_chart(customers["churn"].value_counts())
