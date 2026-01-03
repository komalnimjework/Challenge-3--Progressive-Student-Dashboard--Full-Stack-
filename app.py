import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt

API = "http://localhost:8000"

st.title("🎓 Student Progress Dashboard")

email = st.text_input("Email")
password = st.text_input("Password", type="password")

if st.button("Login"):
    res = requests.post(f"{API}/login", params={"email": email, "password": password})
    if "token" in res.json():
        st.success("Login successful")
        user_id = 1

        data = requests.get(f"{API}/dashboard/{user_id}").json()
        df = pd.DataFrame(data)

        st.subheader("Progress Overview")
        st.dataframe(df)

        st.subheader("Time Spent Trend")
        plt.plot(df["timestamp"], df["time_spent"])
        st.pyplot(plt)

        st.subheader("Completion Status")
        completed = df["completed_lessons"].sum()
        remaining = df["total_lessons"].sum() - completed
        plt.pie([completed, remaining], labels=["Completed", "Remaining"], autopct="%1.1f%%")
        st.pyplot(plt)

        rec = requests.get(f"{API}/recommend/{user_id}").json()
        st.info(rec["recommendation"])

        st.download_button(
            "Export CSV",
            df.to_csv(index=False),
            file_name="progress.csv"
        )
