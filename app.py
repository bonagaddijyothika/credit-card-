import streamlit as st
import numpy as np
from sklearn.linear_model import LogisticRegression

# ---------------- PAGE SETTINGS ----------------
st.set_page_config(
    page_title="Transaction Safety Checker",
    page_icon="💳",
    layout="centered"
)

# ---------------- BACKGROUND IMAGE ----------------
def add_bg():
    st.markdown(
        """
        <style>
        .stApp {
            background-image: url("https://carajput.com/blog/wp-content/uploads/2023/08/Types-of-Credit-Cards-scaled.jpg");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

add_bg()

# ---------------- TITLE ----------------
st.markdown(
    "<h1 style='text-align:center; color:white;'>💳 Transaction Safety Checker</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center; color:white;'>Enter your Transaction Code to check whether it is SAFE or FRAUD</p>",
    unsafe_allow_html=True
)

st.write("")

# ---------------- SIMPLE ML MODEL ----------------
# Dummy training data
X = np.array([
    [1001], [1002], [1003], [1004], [1005],
    [2001], [2002], [2003], [2004], [2005]
])

# Labels: 0 = Fraud, 1 = Safe
y = np.array([0, 1, 0, 1, 0, 0, 1, 0, 1, 0])

model = LogisticRegression()
model.fit(X, y)

# ---------------- USER INPUT ----------------
transaction_code = st.text_input("🔢 Enter Transaction Code")

# ---------------- BUTTON ----------------
if st.button("🔍 Check Transaction"):

    if transaction_code == "":
        st.warning("⚠ Please enter the transaction code")

    elif not transaction_code.isdigit():
        st.error("❌ Transaction code must contain only numbers")

    else:
        code = int(transaction_code)
        prediction = model.predict([[code]])

        if prediction[0] == 1:
            st.success("✅ Transaction is SAFE")
        else:
            st.error("❌ Transaction is FRAUD")

# ---------------- FOOTER ----------------
st.markdown(
    "<p style='text-align:center; color:white;'>Mini Project | Fraud Detection Demo</p>",
    unsafe_allow_html=True
)
