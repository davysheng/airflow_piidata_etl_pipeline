import os
import pandas as pd
from faker import Faker

def generate_pii_data():
    fake = Faker()
    data = []
    
    # Generate 200 records in a loop.
    for _ in range(200):
        record = {
            "user_id": fake.uuid4(),
            "full_name": fake.name(),
            "email": fake.email(),
            "phone_number": fake.phone_number(),
            "birthday": fake.date_of_birth(minimum_age=18, maximum_age=80).strftime('%Y-%m-%d')
        }
        data.append(record)

    df = pd.DataFrame(data)

    # piidata/piirawdata/piirawdata.csv
    output_path = "/opt/airflow/piidata/piirawdata/piirawdata.csv"
    
    # Ensure the folder exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # SAVE AS CSV
    df.to_csv(output_path, index=False)

if __name__ == "__main__":
    generate_pii_data()