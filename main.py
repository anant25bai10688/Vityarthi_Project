from billing_system import BillingSystem

def print_bill(bill):
    if not bill:
        print("Bill not found!")
        return
    
    print(f"\n{'='*50}")
    print(f"Bill ID: {bill['id']}")
    print(f"Customer: {bill['customer_name']}")
    print(f"Date: {bill['date']}")
    print(f"Status: {bill['status'].upper()}")
    print(f"{'-'*50}")
    print(f"{'Item':<20} {'Qty':<10} {'Price':<10} {'Total':<10}")
    print(f"{'-'*50}")
    for item in bill['items']:
        total = item['price'] * item['quantity']
        print(f"{item['name']:<20} {item['quantity']:<10} ${item['price']:<9.2f} ${total:<9.2f}")
    print(f"{'-'*50}")
    print(f"{'TOTAL':<42} ${bill['total']:.2f}")
    print(f"{'='*50}\n")

def main():
    bs = BillingSystem()
    
    while True:
        print("\n=== Billing System ===")
        print("1. Create Bill")
        print("2. View Bill")
        print("3. View All Bills")
        print("4. Update Bill")
        print("5. Delete Bill")
        print("6. View Statistics")
        print("7. Exit")
        
        choice = input("\nEnter choice: ").strip()
        
        if choice == '1':
            customer_name = input("Customer name: ")
            items = []
            while True:
                item_name = input("Item name (or 'done' to finish): ")
                if item_name.lower() == 'done':
                    break
                quantity = int(input("Quantity: "))
                price = float(input("Price: "))
                items.append({'name': item_name, 'quantity': quantity, 'price': price})
            
            bill = bs.create_bill(customer_name, items)
            print(f"\nBill created successfully! Bill ID: {bill['id']}")
            print_bill(bill)
        
        elif choice == '2':
            bill_id = input("Enter Bill ID: ")
            bill = bs.read_bill(bill_id)
            print_bill(bill)
        
        elif choice == '3':
            bills = bs.read_all_bills()
            if not bills:
                print("\nNo bills found!")
            else:
                print(f"\n{'ID':<5} {'Customer':<20} {'Total':<10} {'Status':<10} {'Date':<20}")
                print("-"*65)
                for bill in bills.values():
                    print(f"{bill['id']:<5} {bill['customer_name']:<20} ${bill['total']:<9.2f} {bill['status']:<10} {bill['date']:<20}")
        
        elif choice == '4':
            bill_id = input("Enter Bill ID: ")
            print("What to update? (1) Customer (2) Items (3) Status")
            update_choice = input("Choice: ").strip()
            
            if update_choice == '1':
                customer_name = input("New customer name: ")
                bill = bs.update_bill(bill_id, customer_name=customer_name)
            elif update_choice == '2':
                items = []
                while True:
                    item_name = input("Item name (or 'done' to finish): ")
                    if item_name.lower() == 'done':
                        break
                    quantity = int(input("Quantity: "))
                    price = float(input("Price: "))
                    items.append({'name': item_name, 'quantity': quantity, 'price': price})
                bill = bs.update_bill(bill_id, items=items)
            elif update_choice == '3':
                status = input("New status (paid/unpaid): ")
                bill = bs.update_bill(bill_id, status=status)
            
            if bill:
                print("\nBill updated successfully!")
                print_bill(bill)
            else:
                print("Bill not found!")
        
        elif choice == '5':
            bill_id = input("Enter Bill ID: ")
            if bs.delete_bill(bill_id):
                print("Bill deleted successfully!")
            else:
                print("Bill not found!")
        
        elif choice == '6':
            print(f"\nTotal Revenue (Paid): ${bs.get_total_revenue():.2f}")
            print(f"Pending Amount (Unpaid): ${bs.get_pending_amount():.2f}")
            print(f"Total Bills: {len(bs.read_all_bills())}")
        
        elif choice == '7':
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice!")

if __name__ == '__main__':
    main()
