import boto3
import time
import sys
from botocore.exceptions import ClientError

def fetch_customer_data():
    # Fix 1: Point to the real region you are using (us-east-1)
    dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
    table = dynamodb.Table('customer-data')

    print("🔄 Attempting to fetch customer profile from DynamoDB...", flush=True)
    
    try:
        # Fix 2: Match the exact key value "101" you added earlier
        response = table.get_item(Key={'customer_id': '101'})
        if 'Item' in response:
            print(f"✅ Success! Customer data found: {response['Item']}", flush=True)
        else:
            print("⚠️ Connected to table, but item '101' was not found.", flush=True)
    except ClientError as e:
        print("\n🚨 --- APPLICATION ERROR LOG --- 🚨", flush=True)
        print(f"botocore.exceptions.ClientError:\nAn error occurred ({e.response['Error']['Code']}) when calling the GetItem operation:", flush=True)
        print(f"{e.response['Error']['Message']}", flush=True)
        print("🚨 ----------------------------- 🚨\n", flush=True)

if __name__ == "__main__":
    while True:
        fetch_customer_data()
        time.sleep(10)
