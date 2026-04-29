import sys
from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator

# 1. 强行把根目录加入搜索雷达 Forcibly adding the root directory to the search radar
sys.path.append('/opt/airflow')

# 2. 导入三个脚本中确切的函数名 Import the exact function names from the three scripts.
from scripts.piidata_generate import generate_pii_data
from scripts.piidata_masking import mask_pii_data
from scripts.piidata_s3_upload import upload_to_s3

# 3. 定义默认参数 Define default parameters
default_args = {
    'owner': 'davy',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'retries': 1,
    'retry_delay': timedelta(minutes=1),
}

# 4. 实例化 DAG Instantiate DAG
with DAG(
    'piidata_etl_pipieline',
    default_args=default_args,
    description='Final Clean PII Pipeline',
    schedule=None,
    catchup=False,
    tags=['PII', 'S3', 'Security'],
) as dag:

    # Task 1: Generate Data
    t1 = PythonOperator(
        task_id='generate_raw_pii_data',
        python_callable=generate_pii_data
    )

    # Task 2: Desensitization Process
    t2 = PythonOperator(
        task_id='mask_pii_with_sha256',
        python_callable=mask_pii_data
    )

    # Task 3: Upload S3
    t3 = PythonOperator(
        task_id='upload_encrypted_to_s3',
        python_callable=upload_to_s3
    )

    # 串联流水线 Serial production line
    t1 >> t2 >> t3