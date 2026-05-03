import pandas as pd
import os

def create_sample_data():
    data = {
        "order_id": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        "customer_name": ["Alice", "Bob", "Charlie", "David", "Eve",
                          "Frank", "Grace", "Heidi", "Ivan", "Julia"],
        "email": ["alice@gmail.com", "bob@yahoo.com", "charlie@gmail.com",
                  "INVALID_EMAIL", "eve@gmail.com", "frank@yahoo.com",
                  "grace@gmail.com", "heidi@gmail.com", "ivan@gmail.com", None],
        "amount": [100.50, 200.00, -50.00, 400.00, 500.00,
                   600.00, 700.00, 800.00, 900.00, 1000.00],
        "category": ["Electronics", "Clothing", "Electronics", "Food",
                     "Clothing", "Food", "Electronics", "Clothing", "Food", "Electronics"],
        "order_date": ["2024-01-01", "2024-01-02", "2024-01-03", "2024-01-04",
                       "2024-01-05", "2024-01-06", "2024-01-07", "2024-01-08",
                       "2024-01-09", "NOT_A_DATE"],
        "quantity": [1, 2, 1, 3, 2, 1, 4, 2, 3, 1],
        "country": ["USA", "UK", "USA", "India", "UK",
                    "USA", "India", "UK", "USA", None]
    }

    df = pd.DataFrame(data)
    os.makedirs("data", exist_ok=True)
    df.to_csv("data/raw_orders.csv", index=False)
    print("✅ Sample data created at data/raw_orders.csv")
    print(f"   Total rows: {len(df)}")
    print(f"   Columns: {list(df.columns)}")
    return df

if __name__ == "__main__":
    df = create_sample_data()
    print("\n📊 Preview:")
    print(df.to_string())