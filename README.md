# 🚀 Customer Intelligence Platform

### AI-Powered Customer 360 Dashboard for Sales, Growth & Customer Success

This project was developed as part of the **Volopay Growth Squad Assessment**.

The application demonstrates how customer information from multiple business systems can be consolidated into a single intelligent dashboard that helps business teams understand customer context, identify risks, discover growth opportunities, and make faster data-driven decisions.

---

# 📸 Dashboard Preview

> *(Insert screenshots here after capturing your dashboard)*

![Dashboard](screenshots/dashboard.png)

---

# 📖 Problem Statement

Growing businesses often store customer information across multiple disconnected systems such as:

- CRM
- Customer Support
- Customer Emails
- Product Analytics
- Billing & Payments

As a result, Sales, Customer Success, Growth, and Partnership teams spend significant time switching between tools to understand customer status before taking action.

This project solves that challenge by providing a unified Customer Intelligence Platform that combines information from multiple data sources into a single actionable customer view.

---

# 🎯 Solution Overview

The dashboard consolidates customer information from five independent data sources and automatically generates:

- Customer Profile
- AI-style Executive Summary
- Customer Health Score
- Risk Assessment
- Growth Opportunities
- Product Usage Insights
- Payment Status
- Recommended Next Best Action

The solution enables business teams to quickly understand customer context and prioritize their actions.

---

# ✨ Features

- 📊 Executive KPI Dashboard
- 👤 Unified Customer Profile
- 🤖 AI Executive Summary
- ❤️ Customer Health Score
- ⚠️ Customer Risk Assessment
- 🚀 Opportunity Detection
- 💳 Payment Information
- 📈 Product Usage Analytics
- 📋 Unified Customer Database
- ✅ Next Best Action Recommendation

---

# 📂 Data Sources

The dashboard combines information from the following datasets:

| Source | Description |
|---------|-------------|
| CRM | Customer profile and account ownership |
| Support | Open tickets and issue history |
| Emails | Latest customer communication |
| Product Usage | Login activity and feature adoption |
| Payments | Subscription plan and payment status |

These datasets use realistic dummy data to simulate enterprise business systems, as permitted by the assessment.

---

# 🛠 Technology Stack

- Python 3.13
- Streamlit
- Pandas
- CSV (Dummy Dataset)

---

# 📁 Project Structure

```
Volopay_Task2/
│
├── app.py
├── crm.csv
├── support.csv
├── emails.csv
├── product_usage.csv
├── payments.csv
├── requirements.txt
├── README.md
└── screenshots/
        dashboard.png
```

---

# ⚙ Installation

Clone or download the project.

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python -m streamlit run app.py
```

Open your browser:

```
http://localhost:8501
```

---

# 🔄 Application Workflow

```
                CRM Data
                    │
                    │
Support Data ───────┤
                    │
Customer Emails ────┤
                    ▼
        Customer Intelligence Engine
                    │
                    ▼
        Streamlit Dashboard
                    │
                    ▼
 ┌────────────────────────────────────┐
 │ Customer Profile                   │
 │ AI Executive Summary               │
 │ Customer Health Score              │
 │ Risk Assessment                    │
 │ Growth Opportunities               │
 │ Product Usage                      │
 │ Payment Information                │
 │ Next Best Action                   │
 └────────────────────────────────────┘
```

---

# 📊 Dashboard Output

The application provides:

- Executive KPI Dashboard
- Customer Profile
- AI Executive Summary
- Customer Health Score
- Risk Assessment
- Product Usage Summary
- Payment Status
- Growth Opportunities
- Recommended Next Best Action
- Unified Customer Database

---

# 💡 Business Value

The dashboard helps business teams:

- Reduce time spent searching across multiple systems
- Identify high-risk customers early
- Detect upsell and cross-sell opportunities
- Improve customer engagement
- Make faster data-driven decisions
- Prioritize customer follow-ups

---

# 🚀 Future Improvements

With additional development time, this prototype could be enhanced with:

- Zoho CRM Integration
- Slack Integration
- Email Synchronization
- OpenAI/Gemini powered AI summaries
- PostgreSQL Database
- User Authentication
- Predictive Churn Analysis
- Real-time Customer Alerts
- Automated Follow-up Workflows
- Interactive Analytics Dashboard

---

# 👨‍💻 About

Developed as part of the **Volopay Growth Squad Assessment**.

This project demonstrates:

- Business Problem Solving
- Data Consolidation
- AI-assisted Decision Support
- Dashboard Design
- Customer Success Analytics
- Growth Intelligence
- Practical Python Development

---

## ⭐ Assessment Highlights

✔ Uses **5 independent customer data sources**

✔ Creates a **Unified Customer 360 View**

✔ Generates an **AI-style Executive Summary**

✔ Calculates **Customer Health Score**

✔ Highlights **Business Risks & Opportunities**

✔ Recommends the **Next Best Action**

✔ Built using **Python + Streamlit + Pandas**

✔ Uses **realistic dummy enterprise data**