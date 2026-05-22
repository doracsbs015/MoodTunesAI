import os
import gradio as gr
from utils.database import initialize_database, get_mood_categories
from utils.recommender import get_recommendations
from utils.ui_helpers import SPOTIFY_CSS, render_recommendations_html

# 1. Initialize persistent database collection and seed values on boot
print("[Startup] Seeding and checking persistent ChromaDB index...")
try:
    total_songs = initialize_database(force_rebuild=False)
except Exception as e:
    print(f"[Startup Error] Failed to initialize ChromaDB: {e}")
    total_songs = 0

mood_categories = get_mood_categories()

# 2. Core Search handler connecting the Gradio UI state to the vector search logic
def run_search(query: str, mood_filter: str, top_n: int, history_state: list) -> tuple:
    """
    Executes the semantic search, formats card outputs, and updates history.
    """
    if not query or not query.strip():
        # Do not execute query if empty, return unchanged state and hide history buttons
        btn_updates = [gr.update(visible=False) for _ in range(5)]
        return render_recommendations_html([]), history_state, *btn_updates
        
    try:
        clean_query = query.strip()
        
        # Call persistent vector retriever
        recommendations = get_recommendations(clean_query, mood_filter, int(top_n))
        
        # Compile Spotify-style responsive grid HTML cards
        html_results = render_recommendations_html(recommendations)
        
        # Manage search history state (avoid consecutive duplicates, limit to top 5)
        new_history = list(history_state)
        if clean_query in new_history:
            new_history.remove(clean_query)
        new_history.insert(0, clean_query)
        new_history = new_history[:5]
        
        # Generate visibility and label updates for history buttons
        btn_updates = []
        for i in range(5):
            if i < len(new_history):
                btn_updates.append(gr.update(value=new_history[i], visible=True))
            else:
                btn_updates.append(gr.update(visible=False))
                
        return html_results, new_history, *btn_updates
        
    except Exception as e:
        error_html = f"""
        <div style="text-align: center; padding: 40px 20px; color: #FF4A4A; background-color: rgba(255, 74, 74, 0.08); border-radius: 12px; border: 1px solid rgba(255, 74, 74, 0.25);">
            <svg style="margin: 0 auto 16px auto; display: block; width: 44px; height: 44px; fill: #FF4A4A;" viewBox="0 0 24 24">
                <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm1 15h-2v-2h2v2zm0-4h-2V7h2v6z"/>
            </svg>
            <b>Retrieval Error:</b> Failed to compute embeddings or query ChromaDB. Details: {str(e)}
        </div>
        """
        btn_updates = [gr.update(visible=False) for _ in range(5)]
        return error_html, history_state, *btn_updates

def clear_all() -> tuple:
    """
    Clears all search parameters and resets recommendations to the default state.
    """
    return (
        "",  # Clear query textbox
        "All",  # Reset category dropdown filter
        5,  # Reset Top-N slider to 5
        render_recommendations_html([])  # Empty search container markup
    )

# 3. Formulate Block-level Interface layout
with gr.Blocks(css=SPOTIFY_CSS, title="MoodTunes AI - Semantic Music Recommender") as demo:
    # State tracking user search history across inputs
    history_state = gr.State([])
    
    # Custom Spotify header block
    gr.HTML(f"""
    <div class="app-header">
        <h1 class="app-title">MoodTunes <span>AI</span></h1>
        <p class="app-subtitle">A polished semantic music recommender that understands how you feel.</p>
    </div>
    """)
    
    with gr.Row():
        # Left Panel - Input and Filter Controls
        with gr.Column(scale=2, elem_classes=["sidebar-panel"]):
            gr.Markdown("### 🎵 Describe Your Vibe")
            query_input = gr.Textbox(
                placeholder="Tell me how you feel... (e.g. 'A lonely midnight drive under rain', 'High-tempo riffs to get hyperactive', 'Deep instrumental focus')",
                lines=3,
                show_label=False
            )
            
            with gr.Row():
                mood_dropdown = gr.Dropdown(
                    choices=mood_categories,
                    value="All",
                    label="Mood Category Filter",
                    interactive=True
                )
                top_n_slider = gr.Slider(
                    minimum=1,
                    maximum=10,
                    value=5,
                    step=1,
                    label="Top-N Matches",
                    interactive=True
                )
                
            with gr.Row():
                search_btn = gr.Button("Find Vibe", elem_classes=["spotify-btn-green"])
                clear_btn = gr.Button("Clear", elem_classes=["spotify-btn-dark"])
                
            # Examples list
            gr.Markdown("### 💡 Click an Example Mood")
            gr.Examples(
                examples=[
                    ["A dreamy nostalgic synthwave track that feels like a lonely midnight drive through neon-lit city streets.", "Chill", 5],
                    ["An explosive energetic rock anthem with soaring vocals to pump me up.", "Energetic", 5],
                    ["A slow tranquil classical piano solo that helps me focus on complex code.", "Focus", 5],
                    ["Heartbreaking slow acoustic ballad reflecting on lost memories.", "Sad", 5]
                ],
                inputs=[query_input, mood_dropdown, top_n_slider],
                label=""
            )
            
            # Interactive Search History buttons list
            gr.HTML('<div class="history-title">Recent Searches</div>')
            history_buttons = []
            for _ in range(5):
                btn = gr.Button("", visible=False, elem_classes=["history-item-btn"])
                history_buttons.append(btn)
                
        # Right Panel - Recommendation Displays
        with gr.Column(scale=3, elem_classes=["sidebar-panel"]):
            gr.Markdown("### 💿 Semantic Recommendations")
            recommendations_output = gr.HTML(
                value=render_recommendations_html([]),
                label=""
            )
            
            # System status and index details
            gr.Markdown(
                f"🧬 **Model:** `sentence-transformers/all-MiniLM-L6-v2` | 📊 **Total Catalog:** {total_songs} songs indexed in local persistent `chroma_db`"
            )

    # 4. Bind interactive component callbacks
    
    # Executing search via Find Vibe button
    search_btn.click(
        fn=run_search,
        inputs=[query_input, mood_dropdown, top_n_slider, history_state],
        outputs=[recommendations_output, history_state, *history_buttons],
        show_progress="full"
    )
    
    # Executing search by pressing Enter inside the search textbox
    query_input.submit(
        fn=run_search,
        inputs=[query_input, mood_dropdown, top_n_slider, history_state],
        outputs=[recommendations_output, history_state, *history_buttons],
        show_progress="full"
    )
    
    # Clearing fields via Clear button
    clear_btn.click(
        fn=clear_all,
        inputs=[],
        outputs=[query_input, mood_dropdown, top_n_slider, recommendations_output]
    )
    
    # Dynamic click listener on active history items (copies label and triggers query search)
    for h_btn in history_buttons:
        h_btn.click(
            fn=lambda x: x,
            inputs=h_btn,
            outputs=query_input
        ).then(
            fn=run_search,
            inputs=[query_input, mood_dropdown, top_n_slider, history_state],
            outputs=[recommendations_output, history_state, *history_buttons],
            show_progress="full"
        )

# 5. Serve application
if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)
