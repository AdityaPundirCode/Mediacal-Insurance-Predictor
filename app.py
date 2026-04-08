import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression

# =========================
# Load and Train Model
# =========================
df = pd.read_csv("insurance.csv")

# Cleaning

df['gender'] = df['gender'].str.strip().str.lower()
df['diabetic'] = df['diabetic'].str.strip()
df['smoker'] = df['smoker'].str.strip()
df['region'] = df['region'].str.strip().str.lower()

df['gender'] = df['gender'].map({'male': 0, 'female': 1})
df['diabetic'] = df['diabetic'].map({'No': 0, 'Yes': 1})
df['smoker'] = df['smoker'].map({'No': 0, 'Yes': 1})

df = pd.get_dummies(df, columns=['region'], drop_first=True)
df = df.drop('Id', axis=1)
df = df.dropna()

X = df.drop('claim', axis=1)
y = df['claim']

model = LinearRegression()
model.fit(X, y)


# =========================
# UI
# =========================

st.title("🏥 Medical Insurance Cost Predictor")

st.write("Enter details below:")

# User Inputs


age = st.slider("Age", 18, 100, 30)
gender = st.selectbox("Gender", ["male", "female"])
bmi = st.number_input("BMI", 10.0, 50.0, 25.0)
bp = st.number_input("Blood Pressure", 50, 150, 90)
diabetic = st.selectbox("Diabetic", ["No", "Yes"])
children = st.number_input("Children", 0, 5, 0)
smoker = st.selectbox("Smoker", ["No", "Yes"])
region = st.selectbox("Region", ["northwest", "southeast", "southwest"])

# Convert input


gender = 0 if gender == "male" else 1
diabetic = 1 if diabetic == "Yes" else 0
smoker = 1 if smoker == "Yes" else 0

# Create input dataframe

input_data = pd.DataFrame({
    'age': [age],
    'gender': [gender],
    'bmi': [bmi],
    'bloodpressure': [bp],
    'diabetic': [diabetic],
    'children': [children],
    'smoker': [smoker],
    'region_northwest': [1 if region == "northwest" else 0],
    'region_southeast': [1 if region == "southeast" else 0],
    'region_southwest': [1 if region == "southwest" else 0],
})

# Predict

if st.button("Predict Insurance Cost"):
    prediction = model.predict(input_data)
    st.success(f"💰 Estimated Claim: ₹ {prediction[0]:.2f}")
