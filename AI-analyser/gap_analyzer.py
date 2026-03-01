import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def analyze_queries(index, documents, queries, threshold=0.6):

    results = []

    for query in queries:

        # 🔥 Convert query to embedding
        query_vector = model.encode([query])

        D, I = index.search(np.array(query_vector), k=1)

        similarity = 1 - D[0][0]
        best_match = documents[I[0][0]]

        if similarity < threshold:
            status = "GAP"
            best_match = "No relevant documentation found"
            suggestion = "Add new documentation for this topic"
        else:
            status = "Covered"
            suggestion = "No action needed"

        results.append({
            "Query": query,
            "Best Match": best_match,
            "Similarity": round(float(similarity), 4),
            "Status": status,
            "Suggestion": suggestion
        })

    return pd.DataFrame(results)