import pickle
import streamlit as st
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials

# ------------------ PAGE SETUP ------------------
st.set_page_config(page_title="Music AI", layout="wide")

# ------------------ ULTRA MODERN CSS ------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
    background-image: url("https://images.unsplash.com/photo-1511379938547-c1f69419868d");
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    background-attachment: fixed;
}

/* DARK OVERLAY */
.stApp {
    background: rgba(0, 0, 0, 0.78);
}

/* HERO */
.hero {
    text-align: center;
    padding: 20px;
}

.hero h1 {
    font-size: 4rem;
    font-weight: 700;
    background: linear-gradient(to right, #1DB954, #1ed760);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero p {
    color: #bbbbbb;
    font-size: 1.1rem;
}

/* MUSIC WAVE ANIMATION */
.wave {
    display: flex;
    justify-content: center;
    margin: 20px 0;
}

.wave span {
    width: 6px;
    height: 35px;
    margin: 0 4px;
    background: #1db954;
    border-radius: 10px;
    animation: wave 1.2s infinite ease-in-out;
}

.wave span:nth-child(2) { animation-delay: -1.1s; }
.wave span:nth-child(3) { animation-delay: -1.0s; }
.wave span:nth-child(4) { animation-delay: -0.9s; }
.wave span:nth-child(5) { animation-delay: -0.8s; }

@keyframes wave {
    0%, 40%, 100% { transform: scaleY(0.4); }
    20% { transform: scaleY(1); }
}

/* Glass Cards */
.glass {
    background: rgba(255,255,255,0.07);
    border-radius: 20px;
    padding: 15px;
    backdrop-filter: blur(14px);
    box-shadow: 0 8px 30px rgba(0,0,0,0.4);
    transition: 0.4s ease;
}

.glass:hover {
    transform: translateY(-10px) scale(1.05);
}

/* Button Glow */
div.stButton > button {
    background: linear-gradient(to right, #1DB954, #16e25f);
    border: none;
    color: black;
    border-radius: 25px;
    padding: 12px 28px;
    font-size: 17px;
    box-shadow: 0px 0px 18px #1db954;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #000000, #121212);
}

/* Footer */
.footer {
    text-align: center;
    color: #aaaaaa;
    margin-top: 40px;
    padding-bottom: 15px;
    font-size: 0.9rem;
}
</style>
""", unsafe_allow_html=True)

# ------------------ HERO SECTION ------------------
st.markdown("""
<div class='hero'>
    <h1>🎶 Smart DJ</h1>
    <p>AI-powered music recommendations</p>
</div>

<div class="wave">
    <span></span><span></span><span></span><span></span><span></span>
</div>
""", unsafe_allow_html=True)

# ------------------ SPOTIFY CONFIG ------------------
CLIENT_ID = "70a9fb89662f4dac8d07321b259eaad7"
CLIENT_SECRET = "4d6710460d764fbbb8d8753dc094d131"

client_credentials_manager = SpotifyClientCredentials(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET
)
sp = spotipy.Spotify(client_credentials_manager=client_credentials_manager)

# ------------------ FUNCTIONS ------------------
def get_song_album_cover_url(song_name, artist_name):
    results = sp.search(q=f"track:{song_name} artist:{artist_name}", type="track")
    if results["tracks"]["items"]:
        return results['tracks']['items'][0]['album']['images'][0]['url']
    return "https://i.postimg.cc/0QNxYz4V/social.png"


def get_spotify_track_id(song, artist):
    results = sp.search(q=f"track:{song} artist:{artist}", type="track")
    if results["tracks"]["items"]:
        return results["tracks"]["items"][0]["id"]
    return None


def recommend(song):
    index = music[music['song'] == song].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])

    names, posters, ids = [], [], []

    for i in distances[1:6]:
        artist = music.iloc[i[0]].artist
        song_name = music.iloc[i[0]].song
        names.append(song_name)
        posters.append(get_song_album_cover_url(song_name, artist))
        ids.append(get_spotify_track_id(song_name, artist))

    return names, posters, ids


# ------------------ DATA ------------------
music = pickle.load(open('df.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))
music_list = music['song'].values


# ------------------ SIDEBAR ------------------
with st.sidebar:
    st.markdown("## 🎧 Select Song")
    selected_song = st.selectbox("", music_list)
    recommend_btn = st.button("✨ Discover Music")


# ------------------ DISPLAY ------------------
st.markdown("## 🔥 Recommendations Just For You")

if recommend_btn:
    names, posters, ids = recommend(selected_song)
    cols = st.columns(5)

    for i in range(5):
        with cols[i]:
            st.markdown("<div class='glass'>", unsafe_allow_html=True)
            st.image(posters[i], use_container_width=True)
            st.markdown(f"### {names[i]}")
            if ids[i]:
                st.markdown(
                    f"""<iframe style="border-radius:12px"
                    src="https://open.spotify.com/embed/track/{ids[i]}"
                    width="100%" height="80"
                    frameborder="0" allow="autoplay; clipboard-write; encrypted-media"></iframe>""",
                    unsafe_allow_html=True
                )
            st.markdown("</div>", unsafe_allow_html=True)

# ------------------ FOOTER ------------------
st.markdown("""
<div class='footer'>
© 2025 Smart DJ – Music Recommendation System | Powered by Spotify API
</div>
""", unsafe_allow_html=True)


