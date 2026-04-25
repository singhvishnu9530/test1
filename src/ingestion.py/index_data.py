from elasticsearch import Elasticsearch, helpers
import os
from dotenv import load_dotenv
from elasticsearch import Elasticsearch
import json

load_dotenv()

client = Elasticsearch(
    os.getenv("ES_LOCAL_URL"),
    api_key=os.getenv("ES_LOCAL_API_KEY")  # optional for local
)
# -----------------------------
# Define the index name and create index (if it doesn't exist)
# -----------------------------
index_name = "logs_index"
if not client.indices.exists(index=index_name):
    create_response = client.indices.create(index=index_name)
    print("Index created:", create_response)
else:
    print(f"Index '{index_name}' already exists.")
# -----------------------------
# Add or update mappings for the index
# -----------------------------
mapping = {
    "mappings": {
        "properties": {
            "content": {"type": "text"},        # ⭐ BM25 search field
            "timestamp": {"type": "date"},
            "source_ip": {"type": "keyword"},
            "dest_ip": {"type": "keyword"},
            "protocol": {"type": "keyword"},
            "action": {"type": "keyword"},
            "threat_label": {"type": "keyword"},
            "log_type": {"type": "keyword"},
            "bytes_transferred": {"type": "long"},
            "user_agent": {"type": "text"},
            "request_path": {"type": "keyword"}
        }
    }
}
if client.indices.exists(index=index_name):
    client.indices.delete(index=index_name)

client.indices.create(index=index_name, body=mapping)
print("Index created ✅")
# -----------------------------
# Step 5: Load JSON file
# -----------------------------
with open("/Users/vishnusingh/Desktop/test1/data/documents.json", "r") as f:
    documents = json.load(f)

print(f"Loaded {len(documents)} documents ✅")

# -----------------------------
# Step 6: Prepare bulk actions
# -----------------------------
actions = [
    {
        "_index": index_name,
        "_source": doc
    }
    for doc in documents
]


# -----------------------------
# Step 7: Bulk insert into ES
# -----------------------------
ingestion_timeout=300
helpers.bulk(client.options(request_timeout=ingestion_timeout)
             , actions,
             refresh="wait_for")

print("Data successfully stored in Elasticsearch 🚀")