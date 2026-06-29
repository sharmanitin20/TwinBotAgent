"""
retriever.py — BM25 index over document chunks.
"""

from rank_bm25 import BM25Okapi


class Retriever:
    def __init__(self, chunks: list[str]):
        """
        Build a BM25 index from a list of text chunks.
        Call this once at startup — it's fast (milliseconds).
        """
        self.chunks = chunks
        tokenized = [chunk.lower().split() for chunk in chunks]
        self.bm25 = BM25Okapi(tokenized)

    def search(self, query: str, top_k: int = 3) -> str:
        """
        Return the top_k most relevant chunks joined as a single string.
        This becomes the 'context' injected into the LLM prompt.
        """
        tokens = query.lower().split()
        scores = self.bm25.get_scores(tokens)

        # pair each chunk with its score, sort descending, take top_k
        ranked = sorted(
            zip(self.chunks, scores),
            key=lambda x: x[1],
            reverse=True,
        )
        top_chunks = [chunk for chunk, score in ranked[:top_k] if score > 0]

        if not top_chunks:
            return ""  

        return "\n\n---\n\n".join(top_chunks)
