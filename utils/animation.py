import streamlit as st
from streamlit_lottie import st_lottie
import requests
import json

# Common Lottie asset URLs (High quality public URLs from Lottiefiles)
LOTTIE_URLS = {
    "cricket_player": "https://lottie.host/e28be674-c361-422c-a292-0b1bf80153f3/3o1sV0Jd76.json",
    "trophy":         "https://lottie.host/7ef17dfa-281b-417f-b6fe-2cfb0caad91c/Q5xH1oY21W.json",
    "confetti":       "https://lottie.host/a61c3272-3580-4963-95c5-e51c81d36d4f/tZ5hJqTqN5.json",
    "ball_hit":       "https://lottie.host/5a0cde0e-ca22-4217-a068-98e3768f7f2b/mYxJ9Q8yJg.json",
    "analytics":      "https://lottie.host/17e2e34d-176c-4861-be3c-db9cfefb7d2f/gAqyW2Dk3I.json"
}

@st.cache_data(show_spinner=False, ttl=3600)
def load_lottie_url(url: str):
    """
    Fetch and parse Lottie JSON from a URL.
    Returns the JSON dict if successful, None otherwise.
    """
    try:
        r = requests.get(url, timeout=5)
        if r.status_code == 200:
            return r.json()
    except Exception:
        pass
    return None

def render_lottie(animation_key: str, height: int = 300, key: str = None):
    """
    Loads and renders a Lottie animation using streamlit-lottie.
    If the network request fails, renders a CSS/HTML fallback to prevent broken UI.
    """
    url = LOTTIE_URLS.get(animation_key)
    animation_data = None
    if url:
        animation_data = load_lottie_url(url)

    if animation_data:
        st_lottie(animation_data, height=height, key=key or animation_key, speed=1.0)
    else:
        # Beautiful CSS fallback renderings
        if animation_key == "trophy":
            st.markdown(f"""
            <div style="display: flex; justify-content: center; align-items: center; height: {height}px;">
                <div class="text-gold-glow" style="font-size: 80px; animation: pulse 2s infinite;"></div>
            </div>
            <style>
                @keyframes pulse {{
                    0%   {{ transform: scale(1);   filter: drop-shadow(0 0 10px rgba(234,179,8,0.5)); }}
                    50%  {{ transform: scale(1.1); filter: drop-shadow(0 0 25px rgba(234,179,8,0.8)); }}
                    100% {{ transform: scale(1);   filter: drop-shadow(0 0 10px rgba(234,179,8,0.5)); }}
                }}
            </style>
            """, unsafe_allow_html=True)

        elif animation_key == "confetti":
            # Full CSS confetti burst effect
            st.markdown(f"""
            <div style="display: flex; justify-content: center; align-items: center; height: {height}px; position: relative; overflow: hidden;">
                <div style="font-size: 28px; font-weight: 800; color: #eab308; text-shadow: 0 0 20px rgba(234,179,8,0.6); z-index: 10; animation: celebrationPop 0.5s ease-out;">
                    🎉 Prediction Complete! 🎉
                </div>
                <div class="confetti-particle" style="--x: 20%; --y: 30%; --c: #6366f1;"></div>
                <div class="confetti-particle" style="--x: 50%; --y: 10%; --c: #38bdf8;"></div>
                <div class="confetti-particle" style="--x: 75%; --y: 40%; --c: #eab308;"></div>
                <div class="confetti-particle" style="--x: 35%; --y: 60%; --c: #10b981;"></div>
                <div class="confetti-particle" style="--x: 85%; --y: 20%; --c: #f43f5e;"></div>
                <div class="confetti-particle" style="--x: 10%; --y: 70%; --c: #a855f7;"></div>
            </div>
            <style>
                @keyframes celebrationPop {{
                    0%   {{ transform: scale(0.5); opacity: 0; }}
                    70%  {{ transform: scale(1.15); }}
                    100% {{ transform: scale(1); opacity: 1; }}
                }}
                .confetti-particle {{
                    position: absolute;
                    left: var(--x);
                    top: var(--y);
                    width: 10px; height: 10px;
                    background: var(--c);
                    border-radius: 2px;
                    animation: confettiFall 1.5s ease-in forwards;
                    opacity: 0;
                }}
                @keyframes confettiFall {{
                    0%   {{ transform: translateY(-30px) rotate(0deg); opacity: 1; }}
                    100% {{ transform: translateY(80px) rotate(540deg); opacity: 0; }}
                }}
            </style>
            """, unsafe_allow_html=True)

        elif animation_key == "cricket_player":
            st.markdown(f"""
            <div style="display: flex; flex-direction: column; justify-content: center; align-items: center; height: {height}px; gap: 16px;">
                <div style="font-size: 80px; animation: batSwingSmall 1.2s ease-in-out infinite alternate;"></div>
                <div style="font-size: 14px; color: #94a3b8; letter-spacing: 1px; text-transform: uppercase; font-weight: 600;">Crunching Cricket Intelligence...</div>
            </div>
            <style>
                @keyframes batSwingSmall {{
                    0%   {{ transform: rotate(-15deg); }}
                    100% {{ transform: rotate(25deg); }}
                }}
            </style>
            """, unsafe_allow_html=True)

        else:
            # General spinner fallback
            st.markdown(f"""
            <div style="display: flex; flex-direction: column; justify-content: center; align-items: center; height: {height}px; gap: 16px;">
                <div style="width: 50px; height: 50px; border: 5px solid rgba(99, 102, 241, 0.2); border-top: 5px solid #6366f1; border-radius: 50%; animation: spin 1s linear infinite;"></div>
                <div style="font-size: 14px; color: #94a3b8; font-weight: 600;">Loading Intelligence...</div>
            </div>
            <style>
                @keyframes spin {{
                    0%   {{ transform: rotate(0deg); }}
                    100% {{ transform: rotate(360deg); }}
                }}
            </style>
            """, unsafe_allow_html=True)
