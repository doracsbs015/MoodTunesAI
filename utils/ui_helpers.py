import html

# Sleek minimalist Spotify-inspired CSS definition
SPOTIFY_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap');

/* Global Container Styles */
body, .gradio-container {
    background-color: #121212 !important;
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
    color: #FFFFFF !important;
}

/* Header Section */
.app-header {
    text-align: center;
    padding: 30px 0 20px 0;
    border-bottom: 1px solid #282828;
    margin-bottom: 25px;
}

.app-title {
    font-size: 2.5rem;
    font-weight: 800;
    letter-spacing: -1px;
    margin: 0;
    color: #FFFFFF;
}

.app-title span {
    color: #1DB954;
}

.app-subtitle {
    font-size: 1.05rem;
    color: #A7A7A7;
    margin-top: 5px;
    font-weight: 400;
}

/* Sidebar and Results Panel Container blocks */
.sidebar-panel {
    background-color: #181818 !important;
    border: 1px solid #282828 !important;
    border-radius: 12px !important;
    padding: 24px !important;
}

/* Recommendation cards grid layout */
.recommendations-container {
    display: grid;
    grid-template-columns: 1fr;
    gap: 16px;
    width: 100%;
}

@media (min-width: 992px) {
    .recommendations-container {
        grid-template-columns: repeat(2, 1fr);
    }
}

/* Song card styles */
.song-card {
    background-color: #181818;
    border: 1px solid #282828;
    border-radius: 10px;
    padding: 20px;
    display: flex;
    flex-direction: column;
    position: relative;
    overflow: hidden;
    box-sizing: border-box;
    transition: border-color 0.3s ease, transform 0.3s cubic-bezier(0.25, 0.8, 0.25, 1), box-shadow 0.3s ease;
}

.song-card:hover {
    transform: translateY(-3px);
    border-color: #1DB954;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.5);
}

.song-card-header {
    display: flex;
    flex-direction: column;
    margin-bottom: 12px;
}

.song-title {
    font-size: 1.2rem;
    font-weight: 700;
    color: #FFFFFF;
    margin-bottom: 2px;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

.song-artist {
    font-size: 0.92rem;
    color: #A7A7A7;
    font-weight: 500;
}

/* Badges section */
.song-badges {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
    margin-bottom: 16px;
}

.badge {
    font-size: 0.72rem;
    font-weight: 700;
    padding: 4px 10px;
    border-radius: 20px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

.genre-badge {
    background-color: #282828;
    color: #E5E5E5;
    border: 1px solid #3E3E3E;
}

.mood-badge {
    background-color: rgba(29, 185, 84, 0.08);
    color: #1DB954;
    border: 1px solid rgba(29, 185, 84, 0.18);
}

.similarity-badge {
    margin-left: auto;
    font-size: 0.8rem;
    font-weight: 700;
    padding: 4px 8px;
    border-radius: 6px;
}

.similarity-high {
    background-color: rgba(29, 185, 84, 0.15);
    color: #1DB954;
    border: 1px solid rgba(29, 185, 84, 0.25);
}

.similarity-mid {
    background-color: rgba(255, 165, 0, 0.12);
    color: #FFB347;
    border: 1px solid rgba(255, 165, 0, 0.22);
}

.similarity-low {
    background-color: rgba(167, 167, 167, 0.1);
    color: #A7A7A7;
    border: 1px solid rgba(167, 167, 167, 0.2);
}

/* Explanation block inside card */
.song-explanation {
    font-size: 0.88rem;
    line-height: 1.45;
    color: #E5E5E5;
    background-color: #202020;
    padding: 12px;
    border-radius: 8px;
    border-left: 3px solid #1DB954;
    margin-top: auto;
}

.song-explanation b {
    color: #1DB954;
    font-weight: 700;
}

/* Custom Gradio styling overrides */
.gradio-container textarea, .gradio-container input[type="text"] {
    background-color: #242424 !important;
    border: 1px solid #3E3E3E !important;
    color: #FFFFFF !important;
    border-radius: 8px !important;
    font-size: 1rem !important;
}

.gradio-container textarea:focus, .gradio-container input[type="text"]:focus {
    border-color: #1DB954 !important;
    box-shadow: 0 0 0 2px rgba(29, 185, 84, 0.2) !important;
}

/* Beautiful Spotify green buttons */
.spotify-btn-green {
    background-color: #1DB954 !important;
    color: #FFFFFF !important;
    font-weight: 700 !important;
    border-radius: 30px !important;
    border: none !important;
    font-size: 0.95rem !important;
    transition: background-color 0.2s ease, transform 0.1s ease !important;
}

.spotify-btn-green:hover {
    background-color: #1ed760 !important;
    transform: scale(1.02) !important;
}

.spotify-btn-dark {
    background-color: #282828 !important;
    color: #FFFFFF !important;
    font-weight: 700 !important;
    border-radius: 30px !important;
    border: 1px solid #3E3E3E !important;
    font-size: 0.95rem !important;
    transition: background-color 0.2s ease, transform 0.1s ease !important;
}

.spotify-btn-dark:hover {
    background-color: #3E3E3E !important;
    transform: scale(1.02) !important;
}

/* History Box Styling */
.history-title {
    font-size: 0.95rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    color: #A7A7A7;
    margin-bottom: 12px;
}

.history-item-btn {
    text-align: left !important;
    background-color: #202020 !important;
    border: 1px solid #282828 !important;
    color: #E5E5E5 !important;
    border-radius: 6px !important;
    margin-bottom: 8px !important;
    font-size: 0.88rem !important;
    transition: background-color 0.2s, border-color 0.2s !important;
}

.history-item-btn:hover {
    background-color: #282828 !important;
    border-color: #3E3E3E !important;
}

/* Loading indicators */
.loading-box {
    text-align: center;
    padding: 30px;
    font-weight: 600;
    color: #1DB954;
}
"""

def render_recommendations_html(recommendations: list[dict]) -> str:
    """
    Renders structured recommendations list as premium Spotify-style HTML.
    
    Args:
        recommendations (list[dict]): Song properties list.
        
    Returns:
        str: Raw safe HTML string ready to render in Gradio.
    """
    if not recommendations:
        return """
        <div style="text-align: center; padding: 50px 20px; color: #A7A7A7; font-size: 1.05rem; background-color: #181818; border-radius: 12px; border: 1px solid #282828;">
            <svg style="margin: 0 auto 16px auto; display: block; width: 44px; height: 44px; fill: #A7A7A7;" viewBox="0 0 24 24">
                <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm1 16h-2v-2h2v2zm0-4h-2V7h2v7z"/>
            </svg>
            No recommendations to display. Enter your mood above and click <b>Find Vibe</b>!
        </div>
        """
        
    html_out = '<div class="recommendations-container">'
    
    for rec in recommendations:
        title = html.escape(rec["title"])
        artist = html.escape(rec["artist"])
        genre = html.escape(rec["genre"])
        mood = html.escape(rec["mood_category"])
        similarity = rec["similarity"]
        explanation = rec["explanation"]
        
        # Convert Markdown-style double stars (**) to HTML bold elements for premium card style
        explanation_html = explanation.replace("**", "<b>", 1).replace("**", "</b>", 1)
        
        # Select confidence badge style
        if similarity >= 80.0:
            sim_class = "similarity-high"
        elif similarity >= 60.0:
            sim_class = "similarity-mid"
        else:
            sim_class = "similarity-low"
            
        html_out += f"""
        <div class="song-card">
            <div class="song-card-header">
                <span class="song-title" title="{title}">{title}</span>
                <span class="song-artist">by {artist}</span>
            </div>
            <div class="song-badges">
                <span class="badge genre-badge">{genre}</span>
                <span class="badge mood-badge">{mood}</span>
                <span class="similarity-badge {sim_class}">{similarity}% Match</span>
            </div>
            <div class="song-explanation">
                {explanation_html}
            </div>
        </div>
        """
        
    html_out += '</div>'
    return html_out
