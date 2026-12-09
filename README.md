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
