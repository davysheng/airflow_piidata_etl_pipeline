import pandas as pd
import hashlib
import os

def hash_value(value):
    #Irreversible hashing using SHA-256 preserves the complete 64-bit hexadecimal character set
    
    if pd.isna(value):
        return value
    # Convert to string -> Encode -> Calculate the complete 64-bit hash
    return hashlib.sha256(str(value).encode()).hexdigest()

def mask_pii_data():
    # The path corresponds exactly to your local folder structure.
    input_file = "/opt/airflow/piidata/piirawdata/piirawdata.csv"
    output_file = "/opt/airflow/piidata/piidata_encrypted/piidata_encrypted.csv"
    
    # Check if the original file exists
    if not os.path.exists(input_file):
        return

    # Read data
    df = pd.read_csv(input_file)

    # Scan all columns of the DataFrame and perform a hash
    for col in df.columns:
        df[col] = df[col].apply(hash_value)

    # Save to the manually created folder
    df.to_csv(output_file, index=False)

if __name__ == "__main__":
    mask_pii_data()