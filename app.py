import streamlit as st
from PIL import Image
import os

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="Happy Birthday Bestie!",
    page_icon="🎂",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# --- CUSTOM CSS (Navy, Cream, Beige & Soft Rose Aesthetic) ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,600&family=Quicksand:wght@400;600&display=swap');

    .stApp {
        background-color: #FAF6F0; /* Warm Cream */
        color: #1B2A4A; /* Deep Navy */
        font-family: 'Quicksand', sans-serif;
    }

    h1, h2, h3 {
        font-family: 'Playfair Display', serif;
        color: #1B2A4A;
        text-align: center;
    }

    /* Hide default Streamlit header/footer for a clean card look */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Envelope & Letter Card Styling */
    .card-box {
        background-color: #F2E8DC; /* Soft Beige */
        border: 2px solid #1B2A4A;
        border-radius: 18px;
        padding: 35px 25px;
        text-align: center;
        box-shadow: 0 10px 25px rgba(27, 42, 74, 0.12);
        margin: 20px 0;
    }

    /* Polaroid Photo Frame */
    .polaroid {
        background: #FFFFFF;
        padding: 12px 12px 25px 12px;
        border-radius: 6px;
        box-shadow: 0 6px 18px rgba(0,0,0,0.15);
        text-align: center;
        margin-bottom: 20px;
        border: 1px solid #E6DCD0;
    }
    .polaroid-caption {
        font-family: 'Playfair Display', serif;
        font-style: italic;
        color: #1B2A4A;
        margin-top: 10px;
        font-size: 15px;
    }

    /* Custom Buttons */
    div.stButton > button {
        background-color: #1B2A4A;
        color: #FAF6F0;
        border-radius: 25px;
        padding: 10px 28px;
        font-weight: 600;
        border: none;
        display: block;
        margin: 0 auto;
        transition: all 0.3s ease;
    }
    div.stButton > button:hover {
        background-color: #324A7A;
        color: #FFFFFF;
        transform: scale(1.03);
    }

    /* CSS Birthday Cake */
    .cake-container {
        text-align: center;
        font-size: 65px;
        margin: 20px 0;
        letter-spacing: 8px;
    }
</style>
""", unsafe_allow_html=True)

# --- SESSION STATE NAVIGATION ---
if "page" not in st.session_state:
    st.session_state.page = 1
if "candles_blown" not in st.session_state:
    st.session_state.candles_blown = False

def next_page():
    st.session_state.page += 1

def prev_page():
    st.session_state.page -= 1

# --- HELPER TO LOAD & AUTO-ORIENT PHOTOS FROM DOC1 ---
def load_oriented_image(path, rotate_degrees=0):
    if not os.path.exists(path):
        return None
    img = Image.open(path)
    if rotate_degrees != 0:
        # Negative angle rotates clockwise in Pillow
        img = img.rotate(rotate_degrees, expand=True)
    return img

# --- PROGRESS BAR ---
st.progress(st.session_state.page / 5)

# ==========================================
# PAGE 1: THE ENVELOPE (MyHeartCraft Intro)
# ==========================================
if st.session_state.page == 1:
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <div class="card-box">
        <p style="letter-spacing: 3px; text-transform: uppercase; font-size: 12px; color: #5C6B8A;">
            Special Delivery • For My Best Friend
        </p>
        <h1>💌 You Have a Secret Letter</h1>
        <p style="font-size: 17px; line-height: 1.6; max-width: 480px; margin: 15px auto;">
            I put together a little corner of the internet just for you today. 
            Tap the wax seal below to open your birthday surprise.
        </p>
        <div style="font-size: 55px; margin: 15px 0;">🕯️📜✨</div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("Open Envelope 💌"):
        st.balloons()
        next_page()
        st.rerun()

# ==========================================
# PAGE 2: MAKE A WISH (Interactive Cake)
# ==========================================
elif st.session_state.page == 2:
    st.markdown("""
    <div class="card-box">
        <h2>🎂 Make a Birthday Wish</h2>
        <p>Close your eyes, think of your biggest dream for this year, and blow out the candles!</p>
    </div>
    """, unsafe_allow_html=True)

    if not st.session_state.candles_blown:
        st.markdown('<div class="cake-container">🕯️🕯️🕯️<br>🎂</div>', unsafe_allow_html=True)
        if st.button("💨 Blow Out the Candles"):
            st.session_state.candles_blown = True
            st.snow()
            st.rerun()
    else:
        st.markdown('<div class="cake-container">💨💨💨<br>🎂</div>', unsafe_allow_html=True)
        st.success("✨ Wish locked in! May every single prayer and dream come true this year.")
        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            if st.button("⬅️ Back"):
                prev_page()
                st.rerun()
        with col2:
            if st.button("Our Memories ➡️"):
                next_page()
                st.rerun()

# ==========================================
# PAGE 3: POLAROID MEMORY GALLERY
# ==========================================
elif st.session_state.page == 3:
    st.markdown("<h2>📸 Our Favorite Moments</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center;'>Every chaotic, wholesome, and unforgettable snapshot with you.</p>", unsafe_allow_html=True)

    # Photo config: (filename, clockwise_rotation_fix, caption)
    # Note: pic1, pic3, and pic5 were sideways in Doc1.docx and need -90 (90° clockwise) rotation
    photos = [
        ("photos/pic1.jpg", -90, "Birthday sash vibes & main character energy 👑"),
        ("photos/pic2.jpg", 0,   "Always got each other's back—literally 🤍"),
        ("photos/pic3.jpg", -90, "Campus days & endless study-break laughs 📚"),
        ("photos/pic4.jpg", 0,   "Partners in crime through every season ✨"),
        ("photos/pic5.jpg", -90, "Soft smiles & bestie aesthetic 🌸"),
    ]

    # Display in a 2-column Polaroid grid
    cols = st.columns(2)
    for idx, (path, rot, caption) in enumerate(photos):
        with cols[idx % 2]:
            img = load_oriented_image(path, rotate_degrees=rot)
            st.markdown('<div class="polaroid">', unsafe_allow_html=True)
            if img:
                st.image(img, use_container_width=True)
            else:
                st.warning(f"Save `{path}` from Doc1.docx to view")
            st.markdown(f'<div class="polaroid-caption">{caption}</div></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ Back"):
            prev_page()
            st.rerun()
    with col2:
        if st.button("Open Letters ➡️"):
            next_page()
            st.rerun()

# ==========================================
# PAGE 4: "OPEN WHEN..." INTERACTIVE CARDS
# ==========================================
elif st.session_state.page == 4:
    st.markdown("<h2>✉️ Open When...</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center;'>Tap each envelope whenever you need a reminder of how loved you are.</p>", unsafe_allow_html=True)

    with st.expander("🌧️ Open when you're having a stressful day"):
        st.write(
            "Take a deep breath. You have survived 100% of your toughest days, and you never have to "
            "carry anything alone. Call me, rant for an hour, and let's get chai or comfort food."
        )

    with st.expander("😂 Open when you need a laugh"):
        st.write(
            "Remember all the times we couldn't keep a straight face in class or during random campus walks? "
            "No one else matches my exact brand of humor the way you do."
        )

    with st.expander("🌟 Open when you doubt yourself"):
        st.write(
            "You are genuinely one of the sharpest, kindest, and most resilient people I know. "
            "I am always in the front row cheering for every milestone you hit."
        )

    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ Back"):
            prev_page()
            st.rerun()
    with col2:
        if st.button("Final Note ➡️"):
            next_page()
            st.rerun()

# ==========================================
# PAGE 5: BIRTHDAY FINALE
# ==========================================
elif st.session_state.page == 5:
    st.markdown("""
    <div class="card-box">
        <p style="letter-spacing: 2px; text-transform: uppercase; font-size: 12px;">Chapter Next</p>
        <h1>Happy Birthday, Bestie! 🥂</h1>
        <p style="font-size: 16px; line-height: 1.8; text-align: left; margin-top: 20px;">
            Thank you for being my constant safe space, my favorite person to debrief life with, 
            and the sister I got to choose. Here is to another year of late-night talks, spontaneous plans, 
            big wins, and growing together.
            <br><br>
            With all my love,<br>
            <b>Your Best Friend</b> ❤️
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        if st.button("🎉 Celebrate Again"):
            st.balloons()
    with col2:
        if st.button("🔄 Replay from Start"):
            st.session_state.page = 1
            st.session_state.candles_blown = False
            st.rerun()
