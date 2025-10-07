import os, uuid
from azure.storage.blob import BlobServiceClient

def upload_to_blob(file_bytes, filename):
    conn_str = os.getenv("STORAGE_CONN_STR")
    container_name = "uploads"

    blob_service = BlobServiceClient.from_connection_string(conn_str)
    container = blob_service.get_container_client(container_name)

    blob_name = f"{uuid.uuid4()}-{filename}"
    container.upload_blob(blob_name, file_bytes, overwrite=True)

    return blob_name
