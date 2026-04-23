from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from openai import OpenAI

load_dotenv()

openai_client = OpenAI()

# Vector Embeddings
embedding_model = OpenAIEmbeddings(model="text-embedding-3-small")

vector_db = QdrantVectorStore.from_existing_collection(
    embedding=embedding_model,
    url="http://localhost:6333",
    collection_name="learning_rag",
)


def process_query(query: str) -> str:
    # Relevant chunks from vector DB
    print("Searching chunks", query)
    search_results = vector_db.similarity_search(query=query)

    context = "\n\n\n".join(
        [
            f"Page Content: {result.page_content}\n"
            f"Page Number: {result.metadata.get('page_label', 'N/A')}\n"
            f"File Location: {result.metadata.get('source', 'Unknown')}"
            for result in search_results
        ]
    )

    SYSTEM_PROMPT = f"""
    You're an expert AI Assistant in resolving user queries using the following context retrieved from pdf file along with page_content and page number.

    You should only answer the user based on the context given and naviagate the user to open the right page in the pdf to know more.

    Context:
    {context}
    """
    response = openai_client.chat.completions.create(
        model="gpt-5",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT,
            },
            {"role": "user", "content": query},
        ],
    )
    print("\n\n=== Response from RAG Chatbot ===\n\n")
    print(f"🤖: {response.choices[0].message.content}")

    return response.choices[0].message.content
