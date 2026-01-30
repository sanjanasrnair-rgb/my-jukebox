import streamlit as st
import streamlit.components.v1 as components
import random

st.set_page_config(page_title="VibeMixer Pro", page_icon="🎵", layout="wide")

# --- PRO TIP BOX ---
st.info("💡 To hear FULL songs instead of 30-second previews, make sure you are logged into [Spotify](https://open.spotify.com) in another tab on this browser!")

st.title("🎵 My Ultimate Spotify Jukebox")

# --- CATEGORY LISTS ---
happy_songs = ["https://open.spotify.com/embed/track/4BiPsAV070dg3eLSVf727A?utm_source=generator", "https://open.spotify.com/embed/track/5czJMpadRTKwheBXCfiJkm?utm_source=generator", "https://open.spotify.com/embed/track/0ayku1IzLHuA3cHY4HxOCN?utm_source=generator", "https://open.spotify.com/embed/track/6A7Je9w8n2Zg2zLJnkYuv2?utm_source=generator", "https://open.spotify.com/embed/track/65dt1vedDHPOCCPS3mVhtN?utm_source=generator", "https://open.spotify.com/embed/track/7xxxQG1BupSnOBo4qId9kl?utm_source=generator", "https://open.spotify.com/embed/track/0qPoQiQIhgyMaP7X78hxri?utm_source=generator", "https://open.spotify.com/embed/track/7BjQqiOJio4RdPL33yALKE?utm_source=generator", "https://open.spotify.com/embed/track/0og9wKFGgFFNQnrBe7eisG?utm_source=generator"]
sad_songs = ["https://open.spotify.com/embed/track/79jYT83v4bMOWEgwjQxSx2?utm_source=generator", "https://open.spotify.com/embed/track/2FCXQHugkoHE1K3tiDu8pu?utm_source=generator", "https://open.spotify.com/embed/track/1hA697u7e1jX2XM8sWA6Uy?utm_source=generator", "https://open.spotify.com/embed/track/5zCnGtCl5Ac5zlFHXaZmhy?utm_source=generator", "https://open.spotify.com/embed/track/0Y6YW1552df031DjV8qBHv?utm_source=generator", "https://open.spotify.com/embed/track/7F1CiKqrY44kh5cDqwHOnx?utm_source=generator", "https://open.spotify.com/embed/track/3cvDUJKnGT9N43dwJB3EcC?utm_source=generator", "https://open.spotify.com/embed/track/6JSBYB0nBXpmJ6AVcBQzI8?utm_source=generator", "https://open.spotify.com/embed/track/18d1pubaNYUpaKIeSoxPFA?utm_source=generator", "https://open.spotify.com/embed/track/4fRia0fHIXiG8NDj66WH2D?utm_source=generator"]
love_songs = ["https://open.spotify.com/embed/track/1UNEuG9DYOWiikf00ayr52?utm_source=generator", "https://open.spotify.com/embed/track/2plbrEY59IikOBgBGLjaoe?utm_source=generator", "https://open.spotify.com/embed/track/748mdHapucXQri7IAO8yFK?utm_source=generator", "https://open.spotify.com/embed/track/7qiZfU4dY1lWllzX7mPBI3?utm_source=generator", "https://open.spotify.com/embed/track/0TK2YIli7K1leLovkQiNik?utm_source=generator", "https://open.spotify.com/embed/track/0lYBSQXN6rCTvUZvg9S0lU?utm_source=generator", "https://open.spotify.com/embed/track/7xoUc6faLbCqZO6fQEYprd?utm_source=generator", "https://open.spotify.com/embed/track/4RCpHnkhMmm67EKbI4aEO7?utm_source=generator", "https://open.spotify.com/embed/track/5d6Mjuu2uCGRPYpFjGpCX5?utm_source=generator", "https://open.spotify.com/embed/track/0nJW01T7XtvILxQgC5J7Wh?utm_source=generator"]
anger_songs = ["https://open.spotify.com/embed/track/5abKWMQPFxoZm9pO5TtbR5?utm_source=generator", "https://open.spotify.com/embed/track/3kSBSSsXtebECjCggW87yq?utm_source=generator", "https://open.spotify.com/embed/track/7EadaXiYHu40vxlHyE1ib7?utm_source=generator", "https://open.spotify.com/embed/track/45GXsEdPxpFLnqQMPR2Cyy?utm_source=generator", "https://open.spotify.com/embed/track/3JT0mVof65rIHpRZITwRx1?utm_source=generator", "https://open.spotify.com/embed/track/66Ae3p10Em3KdTaM787Ptx?utm_source=generator", "https://open.spotify.com/embed/track/4ZtFanR9U6ndgddUvNcjcG?utm_source=generator", "https://open.spotify.com/embed/track/0AUvWawuP0ibk4SQ3sIZjk?utm_source=generator", "https://open.spotify.com/embed/track/0yvPEnB032fojLfVluFjUv?utm_source=generator", "https://open.spotify.com/embed/track/5Z2MiIZ5I3jJvvmeWMLbOQ?utm_source=generator", "https://open.spotify.com/embed/track/0lUSd7TCG8srh6HpIAEIWL?utm_source=generator", "https://open.spotify.com/embed/track/5lAnYvAIkSDNXqfo7DyFUm?utm_source=generator", "https://open.spotify.com/embed/track/78qd8dvwea0Gosb6Fe6j3k?utm_source=generator", "https://open.spotify.com/embed/track/6IbnUaczZBT34DhaD6S18F?utm_source=generator"]
revenge_songs = ["https://open.spotify.com/embed/track/314QzMOrpNUqWBUozYshf6?utm_source=generator", "https://open.spotify.com/embed/track/0puf9yIluy9W0vpMEUoAnN?utm_source=generator", "https://open.spotify.com/embed/track/3pYDZTJM2tVBUhIRifWVzI?utm_source=generator", "https://open.spotify.com/embed/track/1uNePI826aqh9uC9pgbeHU?utm_source=generator", "https://open.spotify.com/embed/track/4kV4N9D1iKVxx1KLvtTpjS?utm_source=generator", "https://open.spotify.com/embed/track/2gam98EZKrF9XuOkU13ApN?utm_source=generator", "https://open.spotify.com/embed/track/1W7zkKgRv9mrLbfdQ8XyH3?utm_source=generator", "https://open.spotify.com/embed/track/3TcMyNevhQZ35yaA8jHSBq?utm_source=generator", "https://open.spotify.com/embed/track/6qAcApH8obo8eqatCKUHd9?utm_source=generator", "https://open.spotify.com/embed/track/210JJAa9nJOgNa0YNrsT5g?utm_source=generator"]

def play_spotify(link):
    components.html(
        f"""
        <iframe style="border-radius:12px" 
        src="{link}" 
        width="100%" height="352" 
        frameBorder="0" allowfullscreen="" 
        allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" 
        loading="lazy"></iframe>
        """,
        height=360,
    )

# --- SIDEBAR MENU ---
st.sidebar.title("Vibe Controls")
mood = st.sidebar.selectbox("Select your mood:", ["Happy", "Sad", "Love", "Anger", "Revenge", "Show All"])

# --- DISPLAY LOGIC ---
if mood == "Show All":
    st.header("📚 All Songs")
    all_combined = happy_songs + sad_songs + love_songs + anger_songs + revenge_songs
    cols = st.columns(2)
    for i, link in enumerate(all_combined):
        with cols[i % 2]:
            play_spotify(link)
else:
    st.header(f"Selected Vibe: {mood}")
    # Map selection to list
    vibe_map = {
        "Happy": happy_songs,
        "Sad": sad_songs,
        "Love": love_songs,
        "Anger": anger_songs,
        "Revenge": revenge_songs
    }
    
    selected_list = vibe_map[mood]
    
    # Show 2 random ones so it's fresh every time
    random_picks = random.sample(selected_list, 2)
    for song in random_picks:
        play_spotify(song)

    if st.button("Shuffle New Songs"):
        st.rerun()