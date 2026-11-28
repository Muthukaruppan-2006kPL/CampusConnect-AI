from src.loaders.pdf_loader import load_pdf
from src.retrieval.chunker import create_chunks


PDF_PATH = "data/campus_demo.pdf"


print("=" * 70)
print("CAMPUSCONNECT AI - PDF PIPELINE TEST")
print("=" * 70)


# STEP 1: Load PDF

pages = load_pdf(PDF_PATH)

print(f"\nPDF pages loaded: {len(pages)}")


# STEP 2: Create chunks

chunks = create_chunks(
    pages,
    chunk_size=500,
    chunk_overlap=100
)

print(f"Chunks created: {len(chunks)}")


# STEP 3: Display chunks

for chunk in chunks:

    print("\n" + "-" * 70)

    print(
        f"Chunk ID: {chunk['chunk_id']} | "
        f"Page: {chunk['page']} | "
        f"Source: {chunk['source']}"
    )

    print("-" * 70)

    print(chunk["text"])


print("\n" + "=" * 70)
print("PDF LOADING + CHUNKING COMPLETED SUCCESSFULLY")
print("=" * 70)