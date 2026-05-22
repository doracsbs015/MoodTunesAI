import os
from sentence_transformers import SentenceTransformer

# Define a cache directory within the project folder for fast startup on Hugging Face Spaces
CACHE_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 
    "assets", 
    "model_cache"
)

# Global model instance for memory efficiency and reuse
_model_instance = None

def get_model():
    """
    Retrieves or initializes the SentenceTransformer model.
    Uses lazy loading to delay weight loading until first query and 
    stores weights in a local cache directory for startup speedups.
    """
    global _model_instance
    if _model_instance is None:
        os.makedirs(CACHE_DIR, exist_ok=True)
        # Load sentence-transformers/all-MiniLM-L6-v2
        _model_instance = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2", 
            cache_folder=CACHE_DIR
        )
    return _model_instance

def get_embedding(text: str) -> list[float]:
    """
    Encodes a single natural language string into a dense vector.
    Returns a 384-dimensional float list.
    """
    model = get_model()
    embedding = model.encode(text, convert_to_numpy=True)
    return embedding.tolist()

def get_embeddings_batch(texts: list[str]) -> list[list[float]]:
    """
    Encodes a list of natural language strings in a single batch.
    Returns a list of 384-dimensional float lists.
    """
    model = get_model()
    embeddings = model.encode(texts, convert_to_numpy=True)
    return [emb.tolist() for emb in embeddings]
