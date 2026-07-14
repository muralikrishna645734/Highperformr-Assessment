# Highperformr Company Data Enrichment

## Overview

This project enriches incomplete company datasets using AI-based information extraction.

## Features

- Reads company CSV data
- Identifies missing company information
- Enriches CEO and Founder details
- Uses confidence scoring
- Handles unavailable information without hallucination

## Workflow

Input CSV
↓
Data Cleaning
↓
AI Enrichment Pipeline
↓
Leadership Extraction
↓
Output CSV

## Technologies Used

- Python
- Pandas
- Groq LLM API
- tqdm
- python-dotenv

## Output

Generated file:

output.csv

Columns:

- company_name
- company_domain
- ceo
- founder
- confidence

## Data Quality

The system returns "Not Found" when reliable information is unavailable instead of generating inaccurate data.