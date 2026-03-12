import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from ingest.embeddings import get_embedding_model

model = get_embedding_model()

print("Embedding model loaded successfully")