import pandas as pd
import random
from datetime import datetime, timedelta
import os

def generate_synthetic_data(num_records=500):
    
    expense_categories = ['Housing', 'Food', 'Transportation', 'Entertainment', 'Utilities', 'Healthcare']
    expense_weights = [0.2, 0.3, 0.15, 0.1, 0.15, 0.1]

    income_categories = ['Salary', 'Freelance', 'Business', 'Investments']

    payment_methods = ['Credit Card', 'Debit Card', 'Cash', 'UPI', 'Bank Transfer']
    
    start_date = datetime.now() - timedelta(days=180)
    
    data = []
    for _ in range(num_records):
        date = start_date + timedelta(days=random.randint(0, 180))
        
        # Decide whether it's income or expense
        transaction_type = random.choices(['Expense', 'Income'], weights=[0.75, 0.25])[0]
        
        if transaction_type == 'Expense':
            category = random.choices(expense_categories, weights=expense_weights, k=1)[0]
            
            if category == 'Housing':
                amount = round(random.uniform(500, 1500), 2)
            elif category == 'Food':
                amount = round(random.uniform(10, 100), 2)
            elif category == 'Transportation':
                amount = round(random.uniform(15, 200), 2)
            elif category == 'Entertainment':
                amount = round(random.uniform(20, 250), 2)
            elif category == 'Utilities':
                amount = round(random.uniform(50, 300), 2)
            else:  # Healthcare
                amount = round(random.uniform(30, 400), 2)

        else:  # Income
            category = random.choice(income_categories)
            
            if category == 'Salary':
                amount = round(random.uniform(2000, 5000), 2)
            elif category == 'Freelance':
                amount = round(random.uniform(200, 1500), 2)
            elif category == 'Business':
                amount = round(random.uniform(500, 3000), 2)
            else:  # Investments
                amount = round(random.uniform(100, 2000), 2)

        payment_method = random.choice(payment_methods)
        
        data.append([
            date.strftime('%Y-%m-%d'),
            transaction_type,
            category,
            amount,
            payment_method
        ])
        
    df = pd.DataFrame(data, columns=['Date', 'Type', 'Category', 'Amount', 'Payment_Method'])
    
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/transactions.csv', index=False)
    
    print("Synthetic income + expense data generated at data/transactions.csv!")

if __name__ == "__main__":
    generate_synthetic_data()