from vector_store import build_vector_store
from gap_analyzer import analyze_queries

def main():

    # Sample documentation
    documents = [
        "How to reset password",
        "How to delete account",
        "How to create API key",
        "How to change email address"
    ]

    # Sample queries
    queries = [
        "Reset my password",
        "Dark mode API",
        "Webhook retry fix",
        "Create API key",
        "Dark theme settings",
        "Account deletion process"
    ]

    print("Building Vector Store...")
    index, documents = build_vector_store(documents)

    print("Analyzing Queries...")
    df = analyze_queries(index, documents, queries)

    print("\n=== Analysis Report ===\n")
    print(df)


if __name__ == "__main__":
    main()