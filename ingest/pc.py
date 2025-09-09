import os
from pinecone import Pinecone
from dotenv import load_dotenv

load_dotenv(override = True)

pc = Pinecone(api_key = os.getenv('PINECONE_API_KEY'))

print(pc.list_indexes())
print()
print(pc.describe_index(name = 'sec-embeddings'))
print()
index = pc.Index(host = 'sec-embeddings-fxhay9g.svc.aped-4627-b74a.pinecone.io')
print(index.describe_index_stats())
