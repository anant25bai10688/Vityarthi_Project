import json
import os
from datetime import datetime

class BillingSystem:
    def __init__(self, data_file='bills.json'):
        self.data_file = data_file
        self.bills = self.load_data()
    
    def load_data(self):
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r') as f:
                return json.load(f)
        return {}
    
    def save_data(self):
        with open(self.data_file, 'w') as f:
            json.dump(self.bills, f, indent=2)
    
    def create_bill(self, customer_name, items):
        bill_id = str(len(self.bills) + 1)
        total = sum(item['price'] * item['quantity'] for item in items)
        
        bill = {
            'id': bill_id,
            'customer_name': customer_name,
            'items': items,
            'total': total,
            'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'status': 'unpaid'
        }
        
        self.bills[bill_id] = bill
        self.save_data()
        return bill
    
    def read_bill(self, bill_id):
        return self.bills.get(bill_id)
    
    def read_all_bills(self):
        return self.bills
    
    def update_bill(self, bill_id, customer_name=None, items=None, status=None):
        if bill_id not in self.bills:
            return None
        
        if customer_name:
            self.bills[bill_id]['customer_name'] = customer_name
        if items:
            self.bills[bill_id]['items'] = items
            self.bills[bill_id]['total'] = sum(item['price'] * item['quantity'] for item in items)
        if status:
            self.bills[bill_id]['status'] = status
        
        self.save_data()
        return self.bills[bill_id]
    
    def delete_bill(self, bill_id):
        if bill_id in self.bills:
            del self.bills[bill_id]
            self.save_data()
            return True
        return False
    
    def get_total_revenue(self):
        return sum(bill['total'] for bill in self.bills.values() if bill['status'] == 'paid')
    
    def get_pending_amount(self):
        return sum(bill['total'] for bill in self.bills.values() if bill['status'] == 'unpaid')
