import streamlit as st
import builtins
import io
import sys
from account_operations import create_account, view_account, deposit_money, withdraw_money, check_balance

st.set_page_config(page_title="Bank Management System", layout="centered")
st.title("🏦 Bank Management System")

# --- Helper to capture print output ---
def run_with_output(func, *args):
    old_stdout = sys.stdout
    sys.stdout = buffer = io.StringIO()
    try:
        func(*args)
    finally:
        sys.stdout = old_stdout
    return buffer.getvalue()

# --- Helper to override input() ---
def fake_input_generator(inputs):
    def fake_input(prompt=""):
        return next(inputs)
    return fake_input


menu = ["Create Account", "View Accounts", "Deposit Money", "Withdraw Money", "Check Balance"]
choice = st.sidebar.selectbox("Menu", menu)

if choice == "Create Account":
    st.subheader("Create a New Account")
    name = st.text_input("Enter your name")
    email = st.text_input("Enter your email")
    balance = st.text_input("Enter opening balance")
    if st.button("Create Account"):
        inputs = iter([name, email, balance])
        builtins.input = fake_input_generator(inputs)
        output = run_with_output(create_account)
        st.text(output)

elif choice == "View Accounts":
    st.subheader("All Accounts")
    if st.button("View Accounts"):
        output = run_with_output(view_account)
        st.text(output)

elif choice == "Deposit Money":
    st.subheader("Deposit Money")
    acc_id = st.text_input("Enter account ID")
    amount = st.text_input("Enter deposit amount")
    if st.button("Deposit"):
        inputs = iter([acc_id, amount])
        builtins.input = fake_input_generator(inputs)
        output = run_with_output(deposit_money)
        st.text(output)

elif choice == "Withdraw Money":
    st.subheader("Withdraw Money")
    acc_id = st.text_input("Enter account ID")
    amount = st.text_input("Enter withdraw amount")
    if st.button("Withdraw"):
        inputs = iter([acc_id, amount])
        builtins.input = fake_input_generator(inputs)
        output = run_with_output(withdraw_money)
        st.text(output)

elif choice == "Check Balance":
    st.subheader("Check Balance")
    acc_id = st.text_input("Enter account ID")
    if st.button("Check"):
        inputs = iter([acc_id])
        builtins.input = fake_input_generator(inputs)
        output = run_with_output(check_balance)
        st.text(output)
