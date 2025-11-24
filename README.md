# Simple Billing System

A lightweight Python billing system with CRUD operations and JSON-based data storage.

## Features

- **Create** bills with multiple items
- **Read** individual or all bills
- **Update** customer info, items, or payment status
- **Delete** bills
- **Data Storage** using JSON (persistent)
- **Statistics** - view revenue and pending amounts
- Simple CLI interface

## Usage

Run the application:
```bash
python main.py
```

## Example

```python
from billing_system import BillingSystem

# Initialize
bs = BillingSystem()

# Create a bill
items = [
    {'name': 'Laptop', 'quantity': 1, 'price': 999.99},
    {'name': 'Mouse', 'quantity': 2, 'price': 25.50}
]
bill = bs.create_bill('John Doe', items)

# Read bill
bill = bs.read_bill('1')

# Update status
bs.update_bill('1', status='paid')

# Delete bill
bs.delete_bill('1')

# Get statistics
revenue = bs.get_total_revenue()
pending = bs.get_pending_amount()
```

## Data Storage

Bills are stored in `bills.json` with the following structure:
```json
{
  "1": {
    "id": "1",
    "customer_name": "John Doe",
    "items": [...],
    "total": 1050.99,
    "date": "2024-01-01 12:00:00",
    "status": "unpaid"
  }
}
```
