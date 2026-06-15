import streamlit as st
import time

# Set up page configuration
st.set_page_config(page_title="Secure Bank", page_icon="🏦", layout="centered")

# Initialize session state for user data and transactions
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'balance' not in st.session_state:
    st.session_state.balance = 500.00  # Default starting balance
if 'transactions' not in st.session_state:
    st.session_state.transactions = []

# --- Login System ---
def login_screen():
    st.markdown("<h2 style='text-align: center;'>🏦 Welcome to SecureBank</h2>", unsafe_allow_html=True)
    st.subheader("Account Login")
    
    user_pin = st.text_input("Enter 4-Digit PIN", type="password")
    
    if st.button("Login", type="primary"):
        if user_pin == "1234":  # Demo PIN
            st.session_state.logged_in = True
            st.success("Login Successful!")
            time.sleep(1)
            st.rerun()
        else:
            st.error("Invalid PIN. Try '1234'")

# --- Main Banking Dashboard ---
def bank_dashboard():
    st.markdown("<h2 style='text-align: center;'>🏦 SecureBank Dashboard</h2>", unsafe_allow_html=True)
    
    # Display Balance
    st.metric(label="Current Account Balance", value=f"${st.session_state.balance:.2f}")
    
    # Sidebar for Actions
    st.sidebar.title("Banking Menu")
    action = st.sidebar.radio("Choose an action:", ["Dashboard", "Deposit", "Withdraw", "Transaction History"])
    
    if action == "Deposit":
        st.subheader("💰 Deposit Money")
        amount = st.number_input("Amount to Deposit ($)", min_value=1.0, step=10.0)
        if st.button("Confirm Deposit"):
            st.session_state.balance += amount
            st.session_state.transactions.append(f"Deposited: ${amount:.2f}")
            st.success(f"Successfully deposited ${amount:.2f}")
            time.sleep(1)
            st.rerun()

    elif action == "Withdraw":
        st.subheader("💵 Withdraw Money")
        amount = st.number_input("Amount to Withdraw ($)", min_value=1.0, step=10.0)
        if st.button("Confirm Withdrawal"):
            if amount <= st.session_state.balance:
                st.session_state.balance -= amount
                st.session_state.transactions.append(f"Withdrew: ${amount:.2f}")
                st.success(f"Successfully withdrew ${amount:.2f}")
                time.sleep(1)
                st.rerun()
            else:
                st.error("Insufficient funds!")

    elif action == "Transaction History":
        st.subheader("📜 Recent Transactions")
        if not st.session_state.transactions:
            st.info("No transactions yet.")
        else:
            for trans in reversed(st.session_state.transactions):
                st.write(f"- {trans}")

    # Logout Button in Sidebar
    if st.sidebar.button("Log Out", type="secondary"):
        st.session_state.logged_in = False
        st.rerun()

# --- Main App Logic ---
if not st.session_state.logged_in:
    login_screen()
else:
    bank_dashboard()
