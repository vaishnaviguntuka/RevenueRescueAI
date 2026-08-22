# AI Revenue Recovery Agent

## Overview

RevenueRescueAI is an AI-inspired revenue recovery agent that identifies transactions at risk of revenue loss, determines the appropriate recovery strategy, and executes bounded recovery actions.

The system detects:

- Failed payments
- Abandoned checkouts
- Overdue payments

It classifies transactions as HIGH, MEDIUM, or LOW risk and selects an appropriate recovery action.

## Project Workflow

Transaction Data
→ Risk Detection
→ Risk Classification
→ Recovery Strategy
→ Safe Action Execution
→ Recovery Report

## Features

- Processes 100,000 transactions
- Detects revenue at risk
- HIGH / MEDIUM / LOW risk classification
- Handles failed payments
- Handles abandoned checkouts
- Handles overdue payments
- Automatically selects recovery actions
- Bounded and simulated action execution
- Calculates revenue at risk
- Generates recovery_report.csv

## Risk Classification

| Condition | Risk Level |
|---|---|
| Overdue more than 20 days | HIGH |
| Failed payment | MEDIUM |
| Abandoned checkout | MEDIUM |
| Other transactions | LOW |

## Recovery Strategies

| Risk Level | Recovery Action |
|---|---|
| HIGH | Send urgent payment recovery message |
| MEDIUM | Send payment reminder |
| LOW | No action required |

The action layer only executes predefined actions. Unknown actions are blocked for safety.

## Project Structure

RevenueRescueAI/
│
├── app.py
├── risk_engine.py
├── recovery.py
├── actions.py
├── utils.py
├── recovery_report.csv
├── README.md
├── requirements.txt
│
└── data/
    └── transactions.csv

## Results

Total transactions: 100,000

Transactions at risk: 49,936

HIGH risk: 9,948

MEDIUM risk: 39,988

Recovery actions: 49,936

### Revenue at Risk

Total revenue at risk: ₹634,442,430

HIGH-risk revenue: ₹125,993,277

MEDIUM-risk revenue: ₹508,449,153

## How to Run

Install dependencies:

pip install -r requirements.txt

Run the application:

python app.py

After execution, the system generates:

recovery_report.csv

## Future Improvements

- Machine-learning-based risk prediction
- Personalized recovery messages
- Real-time transaction monitoring
- Payment retry optimization
- Recovery success tracking
- Revenue-risk dashboard
- Integration with payment platforms