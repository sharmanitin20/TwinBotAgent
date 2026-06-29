"""
chunker.py — splits raw text into overlapping chunks for BM25 indexing.
"""

def chunk_text(text: str, chunk_size: int = 200, overlap: int = 40) -> list[str]:
    """
    Split text into word-based chunks with overlap so context isn't lost
    at boundaries.
    """
    words = text.split()
    chunks = []
    start = 0

    while start < len(words):
        end = start + chunk_size
        chunk = " ".join(words[start:end])
        chunks.append(chunk)
        start += chunk_size - overlap  

    return [c for c in chunks if c.strip()]
