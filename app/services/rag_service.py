import os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
import ollama

model = SentenceTransformer('all-MiniLM-L6-v2')

documents = []
document_sources = []

folder_path = "data/rag_docs"

for file_name in os.listdir(folder_path):

    file_path = os.path.join(folder_path, file_name)

    with open(file_path, "r", encoding="utf-8") as file:

        content = file.read()

        documents.append(content)

        document_sources.append(file_name)

embeddings = model.encode(documents)

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(np.array(embeddings))


def ask_question(question: str):

    question_embedding = model.encode([question])

    distances, indices = index.search(
        np.array(question_embedding),
        k=2
    )

    retrieved_docs = []

    citations = []

    for idx in indices[0]:

        retrieved_docs.append(documents[idx])

        citations.append(document_sources[idx])

    context = "\n\n".join(retrieved_docs)

    prompt = f"""
    Answer ONLY using the provided context.

    If the answer is not available in the context,
    say:
    "I do not know based on the provided documents."

    Context:
    {context}

    Question:
    {question}
    """

    response = ollama.chat(
        model="phi3",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return {
        "answer": response["message"]["content"],
        "citations": citations
    }