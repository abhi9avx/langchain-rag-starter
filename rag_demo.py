"""
Simple RAG (Retrieval-Augmented Generation) Demo
Uses LangChain, FAISS, and OpenAI to answer questions from documents
"""

import os
from langchain.chains import RetrievalQA
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings, ChatOpenAI

# Sample documents
documents = [
    "The Eiffel Tower is in Paris and was completed in 1889.",
    "The Great Wall of China is a historic landmark spanning over 13,000 miles.",
    "Mount Everest is the tallest mountain, standing at 8,848 meters."
]

# Create embeddings and vector store
embeddings = OpenAIEmbeddings()
vector_store = FAISS.from_texts(documents, embeddings)

# Setup RAG chain
llm = ChatOpenAI(temperature=0)
rag_chain = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=vector_store.as_retriever(),
    chain_type="stuff"
)

# Example queries
if __name__ == "__main__":
    queries = [
        "Where is the Eiffel Tower?",
        "How long is the Great Wall of China?",
        "How tall is Mount Everest?"
    ]
    
    print("--- RAG Demo ---\n")
    for query in queries:
        result = rag_chain.invoke({"query": query})
        print(f"Q: {query}")
        print(f"A: {result['result']}\n")
