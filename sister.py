import streamlit as st
from streamlit_extras.let_it_rain import rain
import os

# Page Config
st.set_page_config(page_title="HBD Sister! 🎂", layout="centered")

# --- NEW AESTHETIC: CANDY PARTY (KID-FRIENDLY) ---
st.markdown("""
    <style>
    /* Vibrant Candy Background */
    .stApp {
        background-color: #FFEFF5;
    }

    /* Remove all borders/shadows from images */
    img {
        border: none !important;
        border-radius: 30px !important;
        box-shadow: none !important;
    }

    /* Big, Bold, Fun Headings */
    h1, h2, h3 {
        color: #FF1493 !important; /* Hot Pink */
        font-family: 'Comic Sans MS', cursive, sans-serif;
        text-align: center;
        -webkit-text-stroke: 1px #880E4F;
    }

    /* Darker, Clearer labels for readability */
    label, p, .stMarkdown {
        color: #C2185B !important; 
        font-weight: 900 !important;
        font-size: 1.2rem !important;
    }

    /* Round Sky Blue Input Boxes */
    .stTextInput>div>div>input {
        background-color: #E1F5FE !important;
        color: #01579B !important;
        border: 3px solid #03A9F4 !important;
        border-radius: 25px !important;
        font-weight: bold;
    }

    /* Massive 'Press Me' Button Styling */
    .stButton>button {
        background: linear-gradient(180deg, #FF69B4 0%, #FF1493 100%);
        color: white !important;
        font-size: 25px !important;
        font-weight: bold !important;
        border-radius: 50px !important;
        padding: 20px 50px !important;
        border: 5px solid white !important;
        box-shadow: 0 8px 15px rgba(0,0,0,0.2) !important;
        display: block;
        margin: 0 auto;
    }

    .stButton>button:hover {
        transform: scale(1.1);
        background: #03A9F4 !important; /* Switch to Blue on hover */
    }
    </style>
    """, unsafe_allow_html=True)

if 'page' not in st.session_state:
    st.session_state.page = 'login'

# --- 1. LOGIN PAGE ---
if st.session_state.page == 'login':
    st.title("🌈 HAPPY BIRTHDAY SURPRISE! 🌈")
    st.write("Type your secret details to enter the party!")
    
    name = st.text_input("What is your Name?")
    nick = st.text_input("What is your Nickname?")
    
    if st.button("ENTER THE PARTY ✨"):
        if name and nick:
            st.session_state.page = 'wishes'
            st.rerun()

# --- 2. WISHES PAGE ---
elif st.session_state.page == 'wishes':
    # Kid-friendly poppers
    rain(emoji="🎈", font_size=54, falling_speed=3, animation_length="infinite")
    rain(emoji="🍰", font_size=40, falling_speed=4, animation_length="infinite")

    st.title("YAY! HAPPY 22ND BIRTHDAY! 🎁")
    
    # Displaying images without borders
    col1, col2 = st.columns(2)
    st.balloons()
    with col1:
        if os.path.exists("IMG-20240128-WA0009.jpg"):
            st.image("IMG-20240128-WA0009.jpg")
    with col2:
        if os.path.exists("Screenshot 2025-04-01 095135.png"):
            st.image("Screenshot 2025-04-01 095135.png")

    st.markdown("<br>", unsafe_allow_html=True)
    
    if st.button("PRESS ME 🌸"):
        st.session_state.show_heart = True

    if st.session_state.get('show_heart', False):
        # The heart image section
        st.markdown("<h2 style='text-align: center;'>❤️ CLICK THE HEART! ❤️</h2>", unsafe_allow_html=True)
        if os.path.exists("ChatGPT Image Apr 1, 2025, 09_34_52 AM.jpg"):
            st.image("ChatGPT Image Apr 1, 2025, 09_34_52 AM.jpg", use_container_width=True)
        
        if st.button("CLICK FOR SECRET MESSAGE"):
            st.balloons()
            st.success("## 💖 Love you dear sister, Happy happy 22nd birthday... 💖 If I get another life, i choose to be your sister again. All the best wishes for your future and career 🎂🎈 Happy Birthday chakkarakuttyeeeee umma LUV U")

    # Exit Button - Bottom Right
    st.write("---")
    c1, c2, c3 = st.columns([1,1,1])
    with c3:
        if st.button("EXIT 🚪"):
            st.session_state.page = 'video'
            st.rerun()

# --- 3. VIDEO PAGE ---
elif st.session_state.page == 'video':
    st.title("WOW! A Special Movie! 🍿")
    st.balloons()
    video_path = 'WhatsApp Video 2024-01-01 at 19.21.38_5595781d.mp4'
    if os.path.exists(video_path):
        st.video(video_path)
    
    if st.button("Back to Party 🎈"):
        st.balloons()
        st.session_state.page = 'login'
        st.rerun()