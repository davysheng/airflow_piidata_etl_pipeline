import os
import logging
from airflow.providers.amazon.aws.hooks.s3 import S3Hook

def upload_to_s3():
    # 1. Define variables
    local_file = "/opt/airflow/piidata/piidata_encrypted/piidata_encrypted.csv"
    bucket_name = "davy-djproject"
    s3_object_key = "piidata/piidata_encrypted.csv"

    # 2. Check if the file exists
    if not os.path.exists(local_file):
        # 找不到文件属于严重错误，用 logging.error 记录
        logging.error(f" can't find thr filw: {local_file}")
        return

    # Progress indicators for normal operation are logged using logging.info.
    logging.info("🚀 Begin to use aws_s3_conn to uplopad to S3...")
    
    # 3. Upload directly using Airflow Hook
    hook = S3Hook(aws_conn_id='aws_s3_conn')
    hook.load_file(
        filename=local_file,
        key=s3_object_key,
        bucket_name=bucket_name,
        replace=True
    )
    
    logging.info("upload successfully")

if __name__ == "__main__":
    upload_to_s3()