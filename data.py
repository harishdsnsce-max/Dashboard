import pandas as pd
import numpy as np

def get_sales_data():
    np.random.seed(42)
    
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
              'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    regions = ['North', 'South', 'East', 'West']
    products = ['Product A', 'Product B', 'Product C']
    reps = ['Arun', 'Priya', 'Karthik', 'Meena', 'Raj']

    records = []
    for month in months:
        for region in regions:
            for product in products:
                records.append({
                    'Month': month,
                    'Region': region,
                    'Product': product,
                    'Sales Rep': np.random.choice(reps),
                    'Revenue': np.random.randint(50000, 200000),
                    'Units Sold': np.random.randint(50, 300),
                    'Target': np.random.randint(80000, 180000),
                })

    return pd.DataFrame(records)