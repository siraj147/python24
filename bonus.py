import streamlit as st

def calculate_bonus(salary):
    return salary * 0.2

st.title("Bonus Calculator")

salary = st.number_input(
    "Enter Salary",
    min_value=0.0
)

if salary > 0:

    bonus = calculate_bonus(salary)

    st.success(
        f"Bonus = {bonus}"
    )