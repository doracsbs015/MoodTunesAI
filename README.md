# MoodTunes AI

MoodTunes AI is a **polished AI portfolio project**, a **deployable semantic recommendation engine**, and a **modern AI application**. 

Instead of traditional keyword matching, it maps natural-language descriptions of emotional states, settings, or vibes directly to dense vectors, querying a persistent local vector database (`ChromaDB`) to recommend songs that match your mood.

---

## 🧬 Semantic Retrieval Architecture

```
User Query ──> Sentence Embeddings ──> ChromaDB Vector Search ──> Semantic Recommendations
```

1. **User Query**: Accepts natural-language emotional descriptions (e.g., *"A dreamy nostalgic synthwave track that feels like a lonely midnight drive through neon-lit city streets"*).
2. **Sentence Embeddings**: Converts the query string into a dense 384-dimensional vector using the pre-cached `sentence-transformers/all-MiniLM-L6-v2` model.
3. **ChromaDB Vector Search**: Performs high-speed Cosine Similarity index querying against loaded song vectors using `chromadb.PersistentClient`.
4. **Interactive Recommendations Grid**: Renders high-fidelity, Spotify-style HTML recommendation cards showing track names, artists, genre badges, mood category tags, similarity percentage matches, and dynamic matching explanations.

---

## ⚡ Key Features

- **Persistent Vector Database**: Embeddings are stored locally in the `./chroma_db` folder using `chromadb.PersistentClient` and are indexed exactly once. Subsequent launches skip costly encoding steps.
- **Efficient Local Model Caching**: Caches `SentenceTransformer` weight files inside `./assets/model_cache/` to speed up Hugging Face Spaces boot times.
- **Cosine Distance Scaling**: Properly scales vector distance to similarity percentage using the formula:
  $$\text{Similarity \%} = \max(0.0, \min(100.0, (1 - \text{distance}) \times 100))$$
- **Preloaded Catalog**: Includes 50+ diverse, high-quality songs (Ambient, Synthwave, Classical, Jazz, Metal, etc.) annotated with concise, semantic-friendly, single-sentence emotional descriptions.
- **Sleek Minimal Dark UI**: Spotify-inspired custom CSS injected directly into `Gradio Blocks` featuring responsive grids, rounded badges, and subtle hover scale adjustments.
- **Search History Tracking**: Stores the top 5 recent search queries in `Gradio State`, making recent history items instantly clickable.

---

## 📁 File Structure

```
moodtunes-ai/
│
├── app.py                  # Main executable & Gradio event handling
├── requirements.txt        # Python package declarations
├── README.md               # App documentation & deployment manual
├── songs.csv               # Loaded catalog of 50+ songs
├── packages.txt            # System dependencies (sqlite3) for HF deployment
├── chroma_db/              # ChromaDB persistence folder (created dynamically)
├── assets/                 # Storage for cached models & graphics (created dynamically)
└── utils/                  # Clean modular utilities
    ├── database.py         # DB setup, CSV seeding, and category utilities
    ├── embeddings.py       # SentenceTransformers model lazy-loader and cache config
    ├── recommender.py      # Embedding querying, similarity math, and explanation generation
    └── ui_helpers.py       # Spotify dark styling sheet and card HTML templates
```

---

## 🛠️ Local Setup and Ingestion

Ensure you have Python 3.10+ installed.

1. **Clone the repository and open the workspace**:
   ```bash
   cd moodtunes-ai
   ```

2. **Create a virtual environment and activate it**:
   ```bash
   python -m venv venv
   # On Windows:
   venv\\Scripts\\activate
   # On Linux/macOS:
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Launch the application**:
   ```bash
   python app.py
   ```
   *At first launch, the app will download `all-MiniLM-L6-v2` into the local assets cache, read `songs.csv`, generate vector embeddings, and save them in `./chroma_db/`. Subsequent launches take less than a second.*

5. **Access the web application**:
   Open [http://localhost:7860](http://localhost:7860) in your web browser.

---

## 🚀 Deploying to Hugging Face Spaces

1. Create a free account on [Hugging Face](https://huggingface.co/).
2. Create a new Space:
   - Select **Gradio** as the SDK.
   - Choose the **Blank** template.
   - Set the space visibility to **Public** or **Private**.
3. Push files to your Hugging Face Space repository:
   - Upload `app.py`, `requirements.txt`, `packages.txt`, `songs.csv`, and the `utils/` directory.
   - *Do not push `chroma_db/` or `assets/` to Git. The space environment will automatically download the model on boot, construct `chroma_db/` on startup, and persist them between user interactions.*

---

## 📝 License

This project is open-source and free to adapt for personal portfolio use!
