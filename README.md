# Lead Automation System (n8n + Python)

This project is an automation-based lead generation system orchestrated using **n8n**, with a Python backend for scraping and data processing.

## Overview
The system automates the process of collecting business leads based on configurable parameters such as city and industry.

n8n is used for:
- Workflow orchestration
- Manual / webhook-based triggers
- Execution control

Python (FastAPI) is used for:
- Web scraping
- Data extraction and enrichment
- Background task execution

## Architecture
n8n → FastAPI API → Scraper → Data Storage

## Features
- Manual and webhook-triggered automation
- Background scraping using FastAPI
- Structured JSON outputs
- Google Sheets / Airtable integration
- Modular and extensible design

## Tech Stack
- n8n
- Python
- FastAPI
- Web scraping
- Google Sheets / Airtable

## How it works
1. Automation is triggered from n8n (manual or webhook).
2. n8n calls the FastAPI endpoint.
3. Scraper runs in the background.
4. Extracted leads are stored for further outreach.

## Notes
This project focuses on workflow orchestration and automation logic. Deployment and webhook exposure can be added later.
