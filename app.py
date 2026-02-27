import streamlit as st
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

# Load dataset
df = pd.read_excel(r"C:\Users\avula\my-project\datascience\disease_prediction_dataset.xlsx")

# Features and target
X = df[['Age', 'BP', 'SugarLevel']]
y = df['Disease']

# Train model
model = LogisticRegression()
model.fit(X, y)

st.title("Disease Prediction App")

st.write("Enter patient details:")

age = st.number_input("Age", min_value=0, max_value=120, value=30)
bp = st.number_input("Blood Pressure", min_value=0, max_value=200, value=120)
sugar = st.number_input("Sugar Level", min_value=0, max_value=300, value=90)

if st.button("Predict"):
    prediction = model.predict([[age, bp, sugar]])
health_score = st.slider("Health Score", 0, 100, 50)

if health_score >= 80:
    st.success("Excellent Health 🎉")
    st.balloons()

elif health_score >= 50:
    st.info("Moderate Health 🙂")

else:
    st.error("Poor Health 🚨")
    st.snow()

st.subheader("Dataset Preview")
st.dataframe(df)