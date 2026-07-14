import streamlit as st
import pandas as pd

# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="Customer 360 AI Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Customer 360 AI Dashboard")
st.caption("Unified Customer Intelligence for Sales, Growth & Customer Success Teams")

# -------------------------------
# Load Data
# -------------------------------
crm = pd.read_csv("crm.csv")
support = pd.read_csv("support.csv")
emails = pd.read_csv("emails.csv")

# Merge Data
data = crm.merge(support, on="CustomerID").merge(emails, on="CustomerID")

# -------------------------------
# KPI Cards
# -------------------------------
st.subheader("Business Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Customers", len(data))
col2.metric("Open Tickets", int(data["OpenTickets"].sum()))
col3.metric("High Risk Accounts", len(data[data["OpenTickets"] >= 2]))
col4.metric(
    "Growth Opportunities",
    len(data[data["LastEmail"].str.contains("upgrade", case=False)])
)

st.divider()

# -------------------------------
# Customer Selection
# -------------------------------
customer = st.selectbox(
    "Select Customer",
    data["CustomerName"]
)

row = data[data["CustomerName"] == customer].iloc[0]

# -------------------------------
# Customer Profile
# -------------------------------
left, right = st.columns(2)

with left:
    st.subheader("👤 Customer Profile")

    st.write("**Customer Name:**", row["CustomerName"])
    st.write("**Company:**", row["Company"])
    st.write("**Industry:**", row["Industry"])
    st.write("**Account Owner:**", row["Owner"])

with right:
    st.subheader("📞 Support Details")

    st.write("**Open Tickets:**", row["OpenTickets"])
    st.write("**Last Issue:**", row["LastIssue"])
    st.write("**Recent Email:**")
    st.info(row["LastEmail"])

st.divider()

# -------------------------------
# AI Executive Summary
# -------------------------------
st.subheader("🤖 AI Executive Summary")

summary = f"""
**Customer:** {row['CustomerName']}

**Company:** {row['Company']}

This customer belongs to the **{row['Industry']}** industry.

Currently there are **{row['OpenTickets']} open support ticket(s)**.

Latest reported issue:
**{row['LastIssue']}**

Recent communication:

"{row['LastEmail']}"

Based on available customer information, proactive engagement is recommended to improve customer satisfaction and strengthen long-term retention.
"""

st.info(summary)

# -------------------------------
# Customer Health Score
# -------------------------------
score = 100

score -= row["OpenTickets"] * 15

if "refund" in row["LastEmail"].lower():
    score -= 20

if "payment" in row["LastIssue"].lower():
    score -= 10

if "upgrade" in row["LastEmail"].lower():
    score += 10

score = max(0, min(score, 100))

st.subheader("❤️ Customer Health Score")

st.progress(score / 100)

st.metric("Health Score", f"{score}/100")

st.divider()

# -------------------------------
# Risk Assessment
# -------------------------------
st.subheader("⚠️ Risk Assessment")

if row["OpenTickets"] >= 3:
    st.error("""
### HIGH RISK

• Multiple unresolved support tickets

• Customer experiencing payment issues

• Immediate follow-up recommended
""")

elif row["OpenTickets"] >= 1:
    st.warning("""
### MEDIUM RISK

Customer has active support issues that should be monitored.
""")

else:
    st.success("""
### LOW RISK

No active customer issues.
""")

# -------------------------------
# Growth Opportunity
# -------------------------------
st.subheader("🚀 Growth Opportunity")

if "upgrade" in row["LastEmail"].lower():
    st.success("""
### Upsell Opportunity

Customer has shown interest in upgrading.

Recommend scheduling a product demo.
""")

else:
    st.info("""
### Customer Engagement

Maintain regular engagement and monitor future opportunities.
""")

# -------------------------------
# Next Best Action
# -------------------------------
st.subheader("✅ Next Best Action")

if row["OpenTickets"] >= 3:

    st.warning("""
### Priority: HIGH

1. Contact customer today

2. Resolve payment issue

3. Arrange Customer Success meeting

4. Follow up within 24 hours
""")

elif "upgrade" in row["LastEmail"].lower():

    st.success("""
### Priority: MEDIUM

1. Send Premium Plan information

2. Schedule product demonstration

3. Follow up after two days
""")

else:

    st.info("""
### Priority: NORMAL

1. Send follow-up email

2. Check customer satisfaction

3. Continue regular engagement
""")

st.divider()

# -------------------------------
# Complete Customer Database
# -------------------------------
st.subheader("📋 Unified Customer Database")

st.dataframe(data, use_container_width=True)

st.divider()

# -------------------------------
# Dashboard Footer
# -------------------------------
st.caption(
    "Built as part of the Volopay Growth Squad Assessment | Customer 360 AI Dashboard Prototype"
)