# DB Transactions Filter - Low Level Design

## Overview

We have many transactions stored in the DB. We need to make a system that should be able to filter the transactions based on filters such as customer_id, start & end duration, etc. provided by the user.

## Architecture

This application uses:
- **FastAPI** for the REST API
- **SQLAlchemy** for database ORM
- **Specification Pattern** for flexible filtering
- **Repository Pattern** for data access
- **Service Layer** for business logic

## Project Structure

```
app/
├── api/              # API routes and endpoints
├── core/             # Core interfaces and abstract classes
├── database/         # Database configuration and session management
├── dto/              # Data Transfer Objects
├── models/           # Database models
├── repositories/     # Data access layer
├── services/         # Business logic layer
└── specifications/   # Specification pattern implementations
```

## Features

- Filter transactions by:
  - Customer ID
  - Date range (start_date, end_date)
  - Amount range (min_amount, max_amount)
  - Status
  - Merchant

## API Endpoints

- `GET /transactions` - Fetch transactions with optional filters
