from app.retriever import Retriever


retriever = Retriever()

query = "What is machine learning?"

context = retriever.retrieve(query)

print("Retrieved Context:\n")
print(context)