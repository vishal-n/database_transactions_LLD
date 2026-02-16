# DB Transactions Filter - Low Level Design

A FastAPI-based application for filtering database transactions using the Specification Pattern.

## Project Structure

```
.
├── app/
│   ├── api/              # API routes and endpoints
│   ├── core/             # Core interfaces and abstract classes
│   ├── database/         # Database configuration and session management
│   ├── dto/              # Data Transfer Objects
│   ├── models/           # Database models
│   ├── repositories/     # Data access layer
│   ├── services/         # Business logic layer
│   └── specifications/   # Specification pattern implementations
├── docs/                 # Documentation
├── tests/                # Test files
├── main.py               # Application entry point
├── requirements.txt      # Python dependencies
└── README.md             # This file
```

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Configure database connection in `src/app/database/engine.py`

3. Run the application:
```bash
uvicorn main:app --reload
```

## API Usage

### Get Transactions with Filters

```bash
GET /transactions?customer_id=123&status=completed&min_amount=10.0&max_amount=1000.0
```

### Available Filters

- `customer_id` (string): Filter by customer ID
- `start_date` (datetime): Start date for date range filter
- `end_date` (datetime): End date for date range filter
- `min_amount` (float): Minimum transaction amount
- `max_amount` (float): Maximum transaction amount
- `status` (string): Transaction status
- `merchant` (string): Merchant name

## Design Patterns Used

- **Specification Pattern**: For flexible and composable filtering
- **Repository Pattern**: For data access abstraction
- **Service Layer**: For business logic separation
