import functions_framework
from google.cloud import storage
from datetime import datetime
import os

storage_client = storage.Client()

@functions_framework.cloud_event
def copy_and_rename(cloud_event):
    data = cloud_event.data
    bucket_name = data["bucket"]
    file_name = data["name"]

    source_bucket = storage_client.bucket(bucket_name)
    source_blob = source_bucket.blob(file_name)

    dest_bucket_name = os.getenv("DEST_BUCKET")
    dest_bucket = storage_client.bucket(dest_bucket_name)

    base, ext = os.path.splitext(os.path.basename(file_name))
    timestamp = datetime.utcnow().strftime("%Y%m%d")
    new_filename = f"{base}_{timestamp}{ext}"

    source_bucket.copy_blob(source_blob, dest_bucket, new_filename)
    print(f"Copied {file_name} → {dest_bucket_name}/{new_filename}")
