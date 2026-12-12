# lead-recovery-hvac

Lead recovery and follow-up system for HVAC companies (practice project, fictional data).

## What it does
1. Receives a lead through a webhook (POST /lead).
2. Validates the data and classifies the lead: Urgent, Normal or Rejected.
3. Stores it in a SQLite database.
4. Returns a summary report (GET /relatorio).

## Tech
Python, Flask, SQLite.

## Status
Learning project. Uses fictional data only.

## Demo (fictional data)

1. The system receives, validates and classifies leads. Duplicate and incomplete requests are blocked, and a report is generated.

![Demo output](demo-output.png.jpeg)

2. Urgent leads trigger an email alert to the team right away.

![Email alert](demo-alert.png.jpeg)
