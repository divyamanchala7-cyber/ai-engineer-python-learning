employees = {
    "oracle": "Oracle is an enterprise database system.",
    "python": "Python is widely used in AI engineering.",
    "rag": "RAG combines retrieval with LLM generation."
}

question = input("Ask a question: ").lower()

if question in employees:
    print(employees[question])
else:
    print("Information not available.")