import os
import pandas as pd
import chromadb
from utils.embeddings import get_embeddings_batch

# Resolve exact absolute paths for persistent db and songs dataset
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "chroma_db")
CSV_PATH = os.path.join(BASE_DIR, "songs.csv")

_db_client = None
_collection = None

def get_db_client():
    """
    Creates and returns a single persistent ChromaDB client.
    """
    global _db_client
    if _db_client is None:
        os.makedirs(DB_PATH, exist_ok=True)
        _db_client = chromadb.PersistentClient(path=DB_PATH)
    return _db_client

def get_collection():
    """
    Returns or initializes the primary ChromaDB collection.
    Uses 'cosine' distance for precise semantic vector calculations.
    """
    global _collection
    if _collection is None:
        client = get_db_client()
        # Initialize with HNSW Cosine space configuration
        _collection = client.get_or_create_collection(
            name="moodtunes_library",
            metadata={"hnsw:space": "cosine"}
        )
    return _collection

def initialize_database(force_rebuild: bool = False) -> int:
    """
    Checks database health and indexes songs.csv if the collection is empty.
    If database contains records, it skips embedding entirely for faster launches.
    
    Args:
        force_rebuild (bool): If True, deletes and re-embeds the entire catalog.
        
    Returns:
        int: The total count of songs in the vector collection.
    """
    collection = get_collection()
    current_count = collection.count()
    
    # If database is already loaded, skip heavy embeddings rebuild
    if current_count > 0 and not force_rebuild:
        print(f"[Database] Found {current_count} indexed songs. Skipping ingestion.")
        return current_count
        
    print("[Database] Initializing vector index...")
    
    if force_rebuild and current_count > 0:
        client = get_db_client()
        print("[Database] Force-rebuilding index. Dropping collection...")
        try:
            client.delete_collection("moodtunes_library")
        except Exception as e:
            print(f"[Database] Error dropping collection: {e}")
        
        global _collection
        _collection = None
        collection = get_collection()
        
    if not os.path.exists(CSV_PATH):
        raise FileNotFoundError(f"Missing required dataset: {CSV_PATH}")
        
    df = pd.read_csv(CSV_PATH)
    
    ids = []
    documents = []
    embeddings = []
    metadatas = []
    
    # Generate sentence embeddings in a single batch to maximize processing speed
    descriptions = df["emotional_description"].tolist()
    print(f"[Database] Generating embeddings for {len(descriptions)} songs in batch...")
    dense_vectors = get_embeddings_batch(descriptions)
    
    for idx, row in df.iterrows():
        song_id = f"song_{idx}"
        ids.append(song_id)
        documents.append(row["emotional_description"])
        embeddings.append(dense_vectors[idx])
        metadatas.append({
            "title": str(row["title"]),
            "artist": str(row["artist"]),
            "genre": str(row["genre"]),
            "mood_category": str(row["mood_category"])
        })
        
    # Bulk-load into ChromaDB
    collection.add(
        ids=ids,
        embeddings=embeddings,
        metadatas=metadatas,
        documents=documents
    )
    
    final_count = collection.count()
    print(f"[Database] Successful indexing completed. Total songs: {final_count}")
    return final_count

def get_mood_categories() -> list[str]:
    """
    Extracts all unique mood categories directly from songs.csv.
    Ensures the UI dropdown values dynamically match data rows.
    """
    if not os.path.exists(CSV_PATH):
        return ["All"]
    try:
        df = pd.read_csv(CSV_PATH)
        categories = sorted(df["mood_category"].dropna().unique().tolist())
        return ["All"] + categories
    except Exception as e:
        print(f"[Database Error] Failed to read categories: {e}")
        return ["All"]
