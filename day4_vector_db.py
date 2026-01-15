# day4_vector_db.py - Creating a vector database for semantic search
from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings

print("🗄️ Day 4: Building the Vector Database")
print("=" * 55)

# 1. Load the chunks from the file we created yesterday
print("Loading text chunks...")
try:
    with open("text_chunks.txt", "r", encoding="utf-8") as f:
        content = f.read()
    # A simple way to split the saved file back into chunks
    # (We split on the separator we used when saving)
    raw_chunks = [chunk.strip() for chunk in content.split('='*60) if chunk.strip()]
    # Filter to get just the chunk text (skip the header lines)
    chunks = []
    for raw in raw_chunks:
        lines = raw.split('\n')
        if len(lines) > 3:
            chunks.append('\n'.join(lines[3:]).strip())
    
    print(f"✅ Loaded {len(chunks)} chunks from file.")
except FileNotFoundError:
    print("❌ Error: 'text_chunks.txt' not found. Please run Day 3's script first.")
    exit()

# 2. Initialize the embedding function
# This converts text into numerical vectors. We use a free, local model.
print("Initializing embedding model (this may download a small model on first run)...")
embedding_function = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

# 3. Create and populate the vector database
print("Creating vector database...")
# This single line does all the work: creates DB, generates embeddings, stores them.
vector_db = Chroma.from_texts(
    texts=chunks,
    embedding=embedding_function,
    persist_directory="./chroma_db"  # Saves to a local folder
)

# 4. Test the retrieval with a sample query
print("\n🧪 Testing semantic search...")
test_query = "What is the policy on vacation leave?"
print(f"Test Query: '{test_query}'")

# Search for the 3 most similar chunks to our query
similar_chunks = vector_db.similarity_search(test_query, k=3)

print(f"\nTop {len(similar_chunks)} most relevant chunks found:")
for i, chunk in enumerate(similar_chunks):
    print(f"\n📄 Result {i+1}:")
    print("-" * 40)
    print(chunk.page_content[:300] + "..." if len(chunk.page_content) > 300 else chunk.page_content)
    print("-" * 40)

print(f"\n💾 Vector database saved to folder: './chroma_db'")
print("   (You will see a new 'chroma_db' folder in your project)")

print("=" * 55)
print("✅ Day 4 Complete! You now have a searchable knowledge base.")
print("Next: We will create the AI brain that answers questions using this DB.")