# Problem Statement: Simple Billing System

## Overview
Develop a lightweight billing system in Python that allows small businesses to manage customer bills efficiently with basic CRUD operations and persistent data storage.

## Problem
Small businesses need a simple way to:
- Create and track customer bills
- Manage multiple items per bill with quantities and prices
- Update bill information and payment status
- Store billing data persistently
- View financial statistics (revenue and pending payments)

## Requirements

### Functional Requirements
1. **Create Bills**: Generate bills with customer name, multiple items, quantities, and prices
2. **Read Bills**: View individual bills or list all bills
3. **Update Bills**: Modify customer information, items, or payment status
4. **Delete Bills**: Remove bills from the system
5. **Data Persistence**: Store all bills in a file that persists between sessions
6. **Calculate Totals**: Automatically compute bill totals based on items
7. **Track Status**: Monitor payment status (paid/unpaid)
8. **Statistics**: Display total revenue and pending amounts

### Non-Functional Requirements
- Simple and easy to use
- Minimal dependencies (standard Python library only)
- Lightweight data storage (JSON format)
- Command-line interface for interaction

## Constraints
- Single-user system (no concurrent access handling)
- Local file-based storage only
- No authentication or security features
- Basic validation only

## Expected Deliverables
1. Core billing system class with CRUD operations
2. Interactive CLI interface
3. JSON-based data storage
4. Documentation and usage examples

## Success Criteria
- Users can create, view, update, and delete bills
- Data persists between application runs
- Bills accurately calculate totals
- System provides revenue and pending payment statistics
