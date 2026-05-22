import traceback
from utils.embeddings import get_embedding
from utils.database import get_collection

def get_similarity_label(similarity: float) -> str:
    """
    Returns a descriptive semantic match strength label.
    """
    if similarity >= 85.0:
        return "Perfect Match"
    elif similarity >= 70.0:
        return "Strong Resonance"
    elif similarity >= 50.0:
        return "Moderate Alignment"
    else:
        return "Subtle Echo"

def generate_reason(similarity: float, song_description: str, mood_category: str) -> str:
    """
    Crafts a professional, context-rich match explanation. It explains the sonic 
    and emotional profile of the song in relation to the query's match percentage.
    """
    label = get_similarity_label(similarity)
    
    # We formulate a fluid sentence structure using the song's semantic description.
    # This presents a highly intelligent, customized recommendation justification.
    if similarity >= 85.0:
        return f"**{label}** ({round(similarity, 1)}%): {song_description} This song mirrors your exact emotional state with high precision."
    elif similarity >= 70.0:
        return f"**{label}** ({round(similarity, 1)}%): {song_description} The general soundscape and vibes offer strong alignment."
    elif similarity >= 50.0:
        return f"**{label}** ({round(similarity, 1)}%): {song_description} While not identical, its general energy is highly complementary."
    else:
        return f"**{label}** ({round(similarity, 1)}%): {song_description} A lighter sonic match that provides a soft thematic echo."

def get_recommendations(query_text: str, mood_filter: str = "All", top_n: int = 5) -> list[dict]:
    """
    Transforms the raw text query into semantic vector matches.
    
    Args:
        query_text (str): Natural language user emotion/mood input.
        mood_filter (str): Dropdown mood category selector (e.g. 'Chill', 'Happy', 'All').
        top_n (int): Max number of recommendations to retrieve.
        
    Returns:
        List[Dict]: Structured song cards containing scores and descriptions.
    """
    if not query_text or not query_text.strip():
        return []
        
    try:
        # 1. Convert user's mood query into a dense embedding vector
        query_vector = get_embedding(query_text)
        
        # 2. Retrieve collection from PersistentClient
        collection = get_collection()
        
        if collection.count() == 0:
            raise ValueError("The music database is empty. Please run initialization first.")
            
        # 3. Setup DB metadata filter if not matching all categories
        where_clause = None
        if mood_filter and mood_filter != "All":
            where_clause = {"mood_category": mood_filter}
            
        # 4. Perform vector search in HNSW Cosine Space
        # Querying with native database filtering prevents loading and filtering Python-side.
        results = collection.query(
            query_embeddings=[query_vector],
            n_results=top_n,
            where=where_clause
        )
        
        recommendations = []
        if not results or not results["ids"] or len(results["ids"][0]) == 0:
            return []
            
        ids = results["ids"][0]
        distances = results["distances"][0]
        metadatas = results["metadatas"][0]
        documents = results["documents"][0]
        
        # 5. Extract metadata, compute similarity percentage, and build reasons
        for i in range(len(ids)):
            distance = distances[i]
            meta = metadatas[i]
            doc = documents[i]
            
            # Map cosine distance to percentage: similarity = (1 - distance) * 100
            similarity = (1.0 - distance) * 100.0
            similarity = max(0.0, min(100.0, similarity))  # Clamped boundary [0, 100]
            
            explanation = generate_reason(similarity, doc, meta.get("mood_category", ""))
            
            recommendations.append({
                "id": ids[i],
                "title": meta.get("title", "Unknown Track"),
                "artist": meta.get("artist", "Unknown Artist"),
                "genre": meta.get("genre", "Unknown Genre"),
                "mood_category": meta.get("mood_category", "Unknown Mood"),
                "similarity": round(similarity, 1),
                "explanation": explanation
            })
            
        # Guarantee descending similarity sort
        recommendations.sort(key=lambda x: x["similarity"], reverse=True)
        return recommendations
        
    except Exception as e:
        print(f"[Recommender Error] Semantic query failed: {e}")
        traceback.print_exc()
        raise e
