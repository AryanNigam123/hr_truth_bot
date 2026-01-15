# day3_text_chunker.py - Splitting text into chunks for AI processing
from langchain_text_splitters import RecursiveCharacterTextSplitter

print("✂️ Day 3: Text Chunking for AI")
print("=" * 55)

# 1. Load the text we saved yesterday
try:
    with open("hr_policies.txt", "r", encoding="utf-8") as file:
        full_text = file.read()
    print(f"✅ Loaded text from 'hr_policies.txt' ({len(full_text):,} characters)")
except FileNotFoundError:
    print("❌ Error: 'hr_policies.txt' not found. Please run Day 2's script first.")
    exit()

# 2. Initialize the Text Splitter
# We use a "recursive" splitter that tries to keep paragraphs/sentences together.
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,      # Aim for chunks of ~1000 characters
    chunk_overlap=200,    # Overlap chunks by 200 chars to keep context
    length_function=len,  # Use character count
    separators=["\n\n", "\n", ". ", " ", ""]  # Try to split on double newlines first, then single, etc.
)

# 3. Split the text into chunks
print("Splitting text into chunks...")
chunks = text_splitter.split_text(full_text)

# 4. Analyze and show the results
print(f"✅ Created {len(chunks)} text chunks.")
print("\n--- Sample Chunks ---")
for i, chunk in enumerate(chunks[:3]):  # Show first 3 chunks as a sample
    print(f"\n📄 Chunk {i+1} (Length: {len(chunk)} chars):")
    print("-" * 40)
    # Show first 300 chars of each chunk
    print(chunk[:300] + "..." if len(chunk) > 300 else chunk)
    print("-" * 40)

# 5. Save the chunks to a new file for inspection
with open("text_chunks.txt", "w", encoding="utf-8") as f:
    for i, chunk in enumerate(chunks):
        f.write(f"\n\n{'='*60}\n")
        f.write(f"CHUNK {i+1} (Length: {len(chunk)} chars)\n")
        f.write(f"{'='*60}\n\n")
        f.write(chunk)
print(f"\n💾 All chunks saved for review in 'text_chunks.txt'")

print("=" * 55)
print("✅ Day 3 Complete. Your text is now AI-ready!")
print("Next: We will store these chunks in a vector database.")