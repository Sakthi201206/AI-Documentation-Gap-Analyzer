import streamlit as st
from vector_store import build_vector_store
from gap_analyzer import analyze_queries
import matplotlib.pyplot as plt

st.title("AI Documentation Gap Analyzer")

# ✅ Predefined documentation (internal knowledge base)
documents = [
    "How to reset password",
    "How to delete account",
    "How to create API key",
    "How to change email address"
]

# Build vector store once
index, documents = build_vector_store(documents)

st.header("Enter Queries (one per line)")
query_input = st.text_area("Queries")

if st.button("Analyze"):

    queries = [q.strip() for q in query_input.split("\n") if q.strip()]

    if not queries:
        st.error("Please enter at least one query.")
    else:
        df = analyze_queries(index, documents, queries)

        st.subheader("Analysis Report")
        st.dataframe(df)

        st.subheader("Similarity Score Distribution")
        fig, ax = plt.subplots()
        ax.hist(df["Similarity"], bins=5)
        ax.set_xlabel("Similarity Score")
        ax.set_ylabel("Frequency")
        st.pyplot(fig)