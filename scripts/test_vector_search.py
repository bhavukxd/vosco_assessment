from src.vector_search import search_similar_customers

results = search_similar_customers("John")

for r in results:
    print(r)
