import os
import boto3
from boto3.s3.transfer import TransferConfig

LOCAL_FOLDER = "/Users/anurag/Desktop/yelp_dataset_copy"
BUCKET_NAME = "anurag-yelp-project"
S3_PREFIX = "rawData"  # "folder" name in S3

s3 = boto3.client("s3")

config = TransferConfig(
    multipart_threshold=50 * 1024 * 1024,
    multipart_chunksize=50 * 1024 * 1024,
    max_concurrency=10,
    use_threads=True,
)

def upload_folder(local_folder: str, bucket: str, s3_prefix: str):
    for root, _, files in os.walk(local_folder):
        for filename in files:
            local_path = os.path.join(root, filename)

            # Preserve relative structure
            rel_path = os.path.relpath(local_path, start=local_folder)
            s3_key = f"{s3_prefix}/{rel_path}".replace("\\", "/")

            print(f"Uploading {local_path} -> s3://{bucket}/{s3_key}")
            s3.upload_file(local_path, bucket, s3_key, Config=config)

    print("Upload completed for folder.")

if __name__ == "__main__":
    upload_folder(LOCAL_FOLDER, BUCKET_NAME, S3_PREFIX)
