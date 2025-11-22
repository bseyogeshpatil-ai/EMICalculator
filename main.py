import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="EMI Calculator", page_icon="💰", layout="centered")

st.title("💰 EMI Calculator")
st.write("GUI based EMI Calculator with graphical and tabular representation")

# Sidebar inputs
st.sidebar.header("Enter Loan Details")

P = st.sidebar.number_input("Loan Amount (₹)", min_value=1000.0, value=100000.0, step=1000.0)
annual_rate = st.sidebar.number_input("Annual Interest Rate (%)", min_value=1.0, value=10.0, step=0.1)
years = st.sidebar.number_input("Loan Tenure (Years)", min_value=1, value=5, step=1)

# EMI Calculation Function
def calculate_emi(P, annual_rate, years):
    r = annual_rate / (12 * 100)   # Monthly interest rate
    n = years * 12                 # Total months

    emi = P * r * (1 + r) ** n / ((1 + r) ** n - 1)
    total_payment = emi * n
    total_interest = total_payment - P

    return emi, total_interest, total_payment, r, n

if st.sidebar.button("Calculate EMI"):
    emi, total_interest, total_payment, r, n = calculate_emi(P, annual_rate, years)

    # Results
    st.subheader("📊 EMI Results")
    st.success(f"Monthly EMI: ₹{emi:.2f}")
    st.info(f"Total Interest Payable: ₹{total_interest:.2f}")
    st.warning(f"Total Payment: ₹{total_payment:.2f}")

    # Create amortization table
    balance = P
    schedule = []

    for month in range(1, n + 1):
        interest = balance * r
        principal = emi - interest
        balance -= principal

        if balance < 0:
            balance = 0

        schedule.append([month, emi, principal, interest, balance])

    df = pd.DataFrame(schedule, columns=[
        "Month", "EMI (₹)", "Principal (₹)", "Interest (₹)", "Remaining Balance (₹)"
    ])

    # Display table
    st.subheader("📋 EMI Amortization Table")
    st.dataframe(df.style.format("{:.2f}"))

    # Donut Chart: Principal vs Interest
    st.subheader("🍩 Payment Breakdown (Donut Chart)")
    labels = ["Principal Amount", "Total Interest"]
    values = [P, total_interest]

    fig1, ax1 = plt.subplots()
    ax1.pie(values, labels=labels, autopct='%1.1f%%', startangle=90,
            wedgeprops=dict(width=0.4))
    ax1.axis('equal')
    st.pyplot(fig1)

    # Line Chart: Repayment Over Time
    st.subheader("📈 Loan Balance Over Time")

    fig2, ax2 = plt.subplots()
    ax2.plot(df["Month"], df["Remaining Balance (₹)"])
    ax2.set_xlabel("Month")
    ax2.set_ylabel("Remaining Balance (₹)")
    ax2.set_title("Loan Repayment Timeline")

    st.pyplot(fig2)

else:
    st.info("Enter values and click 'Calculate EMI' to view results.")
