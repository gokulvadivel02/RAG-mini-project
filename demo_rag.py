from app.rag_pipeline import ask


query = "What is knn ?"

response = ask(query)

print("\nAnswer:\n")

print(response)