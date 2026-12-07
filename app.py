import os
import streamlit as st
from PIL import Image

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Happy Birthday Bestie ✨",
    page_icon="🎂",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# --- HIGH-CONTRAST NAVY, CREAM & BEIGE DESIGN SYSTEM ---
st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;0,700;1,600&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

        /* Overall background: rich navy & warm cream depth so it stands out from afar */
        .stApp {
            background:
                radial-gradient(circle at 12% 15%, rgba(235, 214, 185, 0.55) 0%, transparent 42%),
                radial-gradient(circle at 88% 12%, rgba(27, 46, 82, 0.14) 0%, transparent 45%),
                linear-gradient(180deg, #FAF6F0 0%, #F3E9DA 55%, #EADBC6 100%);
            color: #10203B;
            font-family: 'Plus Jakarta Sans', sans-serif;
        }

        /* Constrain main reading width for a polished gift-book feel */
        .block-container {
            max-width: 920px;
            padding-top: 2rem;
            padding-bottom: 3.5rem;
        }

        h1, h2, h3, .serif-title {
            font-family: 'Cormorant Garamond', serif;
            color: #0F203D;
            letter-spacing: -0.01em;
        }

        /* Hide default Streamlit chrome */
        #MainMenu, footer, header {
            visibility: hidden;
        }

        /* Top hero banner visible from across the room */
        .hero-banner {
            background: linear-gradient(135deg, #0E1E3A 0%, #1B335E 65%, #274478 100%);
            color: #FAF6F0;
            border-radius: 26px;
            padding: 28px 32px;
            border: 2px solid #D8BE96;
            box-shadow: 0 18px 40px rgba(14, 30, 58, 0.24);
            margin-bottom: 22px;
            text-align: center;
        }
        .hero-banner h1 {
            color: #FAF6F0;
            font-size: clamp(2.1rem, 4.2vw, 3.2rem);
            margin: 6px 0 8px 0;
            line-height: 1.1;
        }
        .hero-pill {
            display: inline-block;
            background: rgba(239, 224, 202, 0.16);
            border: 1px solid rgba(239, 224, 202, 0.45);
            color: #F5E6CE;
            padding: 5px 14px;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 600;
            letter-spacing: 0.12em;
            text-transform: uppercase;
        }
        .hero-sub {
            color: #E5D7C1;
            font-size: 1rem;
            margin: 0 auto;
            max-width: 620px;
        }

        /* Cream & Beige Feature Cards */
        .luxury-card {
            background: linear-gradient(160deg, #FFFDF9 0%, #F5ECE0 100%);
            border: 2px solid #162B4E;
            border-radius: 24px;
            padding: 32px 28px;
            box-shadow: 0 14px 32px rgba(16, 32, 59, 0.12);
            margin: 14px 0 22px 0;
        }

        .navy-accent-box {
            background: #10203B;
            color: #FAF6F0;
            border-radius: 18px;
            padding: 20px 22px;
            border-left: 6px solid #D9B785;
            margin: 14px 0;
        }
        .navy-accent-box strong {
            color: #F2D8AE;
        }

        /* Polaroid Card Styling */
        .polaroid-card {
            background: #FFFDF9;
            padding: 12px 12px 22px 12px;
            border-radius: 10px;
            border: 1.5px solid #D6C3A5;
            box-shadow: 0 10px 24px rgba(16, 32, 59, 0.14);
            margin-bottom: 22px;
            transition: transform 0.25s ease, box-shadow 0.25s ease;
        }
        .polaroid-card:hover {
            transform: translateY(-4px);
            box-shadow: 0 16px 30px rgba(16, 32, 59, 0.22);
        }
        .polaroid-label {
            font-family: 'Cormorant Garamond', serif;
            font-size: 1.22rem;
            font-weight: 700;
            color: #0F203D;
            margin-top: 10px;
            text-align: center;
        }
        .polaroid-note {
            font-size: 0.9rem;
            color: #3D4F6E;
            text-align: center;
            margin-top: 3px;
        }

        /* Cake Display */
        .cake-stage {
            background: #0F203D;
            color: #FAF6F0;
            border-radius: 22px;
            padding: 28px 20px;
            text-align: center;
            border: 2px solid #D9B785;
            margin: 18px 0;
        }
        .cake-art {
            font-size: 4.2rem;
            line-height: 1.25;
            letter-spacing: 10px;
        }

        /* Buttons */
        div.stButton > button {
            background: linear-gradient(135deg, #0F203D 0%, #1D3766 100%);
            color: #FAF6F0;
            border: 1.5px solid #D9B785;
            border-radius: 999px;
            padding: 0.6rem 1.5rem;
            font-weight: 600;
            width: 100%;
            box-shadow: 0 6px 16px rgba(15, 32, 61, 0.18);
            transition: all 0.2s ease;
        }
        div.stButton > button:hover {
            background: linear-gradient(135deg, #1B3666 0%, #2B4E8C 100%);
            color: #FFFDF9;
            border-color: #F3D9B1;
            transform: translateY(-1px);
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- SESSION STATE ---
if "page" not in st.session_state:
    st.session_state.page = 1
if "candles_blown" not in st.session_state:
    st.session_state.candles_blown = False
if "wish_vibe" not in st.session_state:
    st.session_state.wish_vibe = "Endless Joy & Glow-Ups ✨"
if "custom_notes" not in st.session_state:
    st.session_state.custom_notes = [
        "Thank you for always listening when my brain is running at 100 mph.",
        "Every hangout with you turns a normal day into my favorite memory.",
    ]

TOTAL_PAGES = 5

def go_to(page_num: int):
    st.session_state.page = max(1, min(TOTAL_PAGES, page_num))

# --- LOCAL PHOTO DEFINITIONS (Exact Windows Paths) ---
LOCAL_PHOTOS = [
    {
        "path": r"C:\Users\DELL\Downloads\pic 1.jpeg",
        "rotate": -90,
        "title": "Birthday Sash & Star Energy",
        "caption": "Celebrating you in full main-character mode.",
    },
    {
        "path": r"C:\Users\DELL\Downloads\pic 2.jpeg",
        "rotate": 0,
        "title": "Always Got Your Back",
        "caption": "Through every rush, every laugh, and every plan.",
    },
    {
        "path": r"C:\Users\DELL\Downloads\pic 3.jpeg",
        "rotate": -90,
        "title": "Late-Day Smiles & Good Vibes",
        "caption": "Zero dull moments whenever we catch up.",
    },
    {
        "path": r"C:\Users\DELL\Downloads\pic 4.jpeg",
        "rotate": 0,
        "title": "Side by Side",
        "caption": "A friendship that feels effortless every single time.",
    },
    {
        "path": r"C:\Users\DELL\Downloads\pic 5.jpeg",
        "rotate": -90,
        "title": "Soft Rose & Bestie Moments",
        "caption": "Some of my favorite snapshots of us together.",
    },
]

@st.cache_data(show_spinner=False)
def load_local_photo(file_path: str, rotate_deg: int):
    """Loads a local image file and rotates it if needed."""
    if not os.path.exists(file_path):
        return None
    with Image.open(file_path) as img:
        img = img.convert("RGB")
        if rotate_deg != 0:
            img = img.rotate(rotate_deg, expand=True)
        return img

# --- TOP BANNER & STEP BAR ---
page_names = {
    1: "1. Envelope",
    2: "2. Cake & Wish",
    3: "3. Photo Gallery",
    4: "4. Open When & Notes",
    5: "5. Grand Finale",
}

st.markdown(
    """
    <div class="hero-banner">
        <span class="hero-pill">✨ MyHeartCraft-Style Birthday Edition ✨</span>
        <h1>Happy Birthday, Bestie!</h1>
        <p class="hero-sub">
            A multi-page birthday keepsake crafted in deep navy, warm cream, and soft beige—filled with our photos, wishes, and secret notes.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

nav_cols = st.columns(TOTAL_PAGES)
for idx in range(1, TOTAL_PAGES + 1):
    with nav_cols[idx - 1]:
        label = f"✦ {page_names[idx]}" if st.session_state.page == idx else page_names[idx]
        if st.button(label, key=f"top_nav_{idx}"):
            go_to(idx)
            st.rerun()

st.progress(st.session_state.page / TOTAL_PAGES)

# ==========================================
# PAGE 1: THE ENVELOPE & VIP WELCOME
# ==========================================
if st.session_state.page == 1:
    st.markdown(
        """
        <div class="luxury-card" style="text-align: center;">
            <p style="letter-spacing: 0.16em; text-transform: uppercase; font-size: 0.8rem; font-weight: 700; color: #5C492E;">
                Sealed With Best-Friend Love
            </p>
            <h2 style="font-size: 2.3rem; margin: 8px 0 12px 0;">💌 You Have an Unopened Birthday Card</h2>
            <p style="font-size: 1.05rem; max-width: 580px; margin: 0 auto 20px auto; line-height: 1.7;">
                Tap below to break the seal, launch birthday balloons, and step through five interactive pages made just for your special day.
            </p>
            <div style="font-size: 3.6rem; margin: 10px 0 18px 0;">🕯️ ✉️ ✨</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    c1, c2, c3 = st.columns([1, 2, 1])
    with c2:
        if st.button("Break Seal & Open Card 🎁"):
            st.balloons()
            go_to(2)
            st.rerun()

# ==========================================
# PAGE 2: INTERACTIVE CAKE & WISH PICKER
# ==========================================
elif st.session_state.page == 2:
    st.markdown(
        """
        <div class="luxury-card">
            <h2 style="text-align: center; font-size: 2.2rem; margin-bottom: 6px;">🎂 Make Your Birthday Wish</h2>
            <p style="text-align: center; color: #3D4F6E; margin-bottom: 18px;">
                Choose your birthday theme for this year, blow out the candles, and lock in your wish.
            </p>
        """,
        unsafe_allow_html=True,
    )

    st.session_state.wish_vibe = st.selectbox(
        "Pick your main wish theme for this chapter:",
        [
            "Endless Joy & Glow-Ups ✨",
            "Peace, Calm & Big Wins 🌿",
            "Dream Adventures & Fun Trips ✈️",
            "Success in Everything You Touch 🏆",
        ],
        index=[
            "Endless Joy & Glow-Ups ✨",
            "Peace, Calm & Big Wins 🌿",
            "Dream Adventures & Fun Trips ✈️",
            "Success in Everything You Touch 🏆",
        ].index(st.session_state.wish_vibe),
    )

    if not st.session_state.candles_blown:
        st.markdown(
            """
            <div class="cake-stage">
                <div style="font-size: 0.85rem; letter-spacing: 0.14em; text-transform: uppercase; color: #E8CFA5;">
                    Candles Lit • Make a Wish First
                </div>
                <div class="cake-art">🕯️🕯️🕯️<br>🎂</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        c1, c2, c3 = st.columns([1, 2, 1])
        with c2:
            if st.button("💨 Blow Out the Candles"):
                st.session_state.candles_blown = True
                st.snow()
                st.rerun()
    else:
        st.markdown(
            f"""
            <div class="cake-stage">
                <div style="font-size: 0.85rem; letter-spacing: 0.14em; text-transform: uppercase; color: #E8CFA5;">
                    Wish Sent Into the Universe
                </div>
                <div class="cake-art">💨💨💨<br>🎂</div>
                <p style="font-size: 1.15rem; margin-top: 12px; color: #FAF6F0;">
                    <strong>Selected Wish:</strong> {st.session_state.wish_vibe}
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.success("✨ Your birthday wish is officially locked in!")

    st.markdown("</div>", unsafe_allow_html=True)

    b1, b2 = st.columns(2)
    with b1:
        if st.button("⬅️ Back to Envelope"):
            go_to(1)
            st.rerun()
    with b2:
        if st.button("See Our Photo Gallery ➡️"):
            go_to(3)
            st.rerun()

# ==========================================
# PAGE 3: POLAROID GALLERY & PHOTO SPOTLIGHT
# ==========================================
elif st.session_state.page == 3:
    st.markdown(
        """
        <div class="luxury-card" style="padding-bottom: 18px;">
            <h2 style="text-align: center; font-size: 2.2rem; margin-bottom: 6px;">📸 Our Memory Wall</h2>
            <p style="text-align: center; color: #3D4F6E;">
                All five pictures loaded directly from your computer—browse the polaroid grid or spotlight any photo below.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Polaroid Grid (2 columns)
    grid_cols = st.columns(2)
    for idx, item in enumerate(LOCAL_PHOTOS):
        with grid_cols[idx % 2]:
            img = load_local_photo(item["path"], item["rotate"])
            st.markdown('<div class="polaroid-card">', unsafe_allow_html=True)
            if img is not None:
                st.image(img, use_container_width=True)
            else:
                st.error(f"Could not find image at:\n{item['path']}")
            st.markdown(
                f"""
                <div class="polaroid-label">{item['title']}</div>
                <div class="polaroid-note">{item['caption']}</div>
                """,
                unsafe_allow_html=True,
            )
            st.markdown("</div>", unsafe_allow_html=True)

    # Spotlight Feature for Closer Viewing
    st.markdown(
        """
        <div class="luxury-card">
            <h3 style="text-align: center; font-size: 1.75rem; margin-bottom: 10px;">🔎 Spotlight Frame</h3>
        """,
        unsafe_allow_html=True,
    )
    photo_titles = [f"Photo {i+1}: {p['title']}" for i, p in enumerate(LOCAL_PHOTOS)]
    selected_title = st.selectbox("Select a picture to inspect up close:", photo_titles)
    selected_idx = photo_titles.index(selected_title)
    chosen = LOCAL_PHOTOS[selected_idx]
    spotlight_img = load_local_photo(chosen["path"], chosen["rotate"])

    if spotlight_img is not None:
        sp1, sp2, sp3 = st.columns([1, 2, 1])
        with sp2:
            st.image(spotlight_img, caption=chosen["caption"], use_container_width=True)

    st.markdown("</div>", unsafe_allow_html=True)

    b1, b2 = st.columns(2)
    with b1:
        if st.button("⬅️ Back to Cake"):
            go_to(2)
            st.rerun()
    with b2:
        if st.button("Open Secret Letters ➡️"):
            go_to(4)
            st.rerun()

# ==========================================
# PAGE 4: "OPEN WHEN..." LETTERS & MEMORY NOTES
# ==========================================
elif st.session_state.page == 4:
    st.markdown(
        """
        <div class="luxury-card">
            <h2 style="text-align: center; font-size: 2.2rem; margin-bottom: 6px;">✉️ Open When... Envelopes</h2>
            <p style="text-align: center; color: #3D4F6E; margin-bottom: 18px;">
                Tap any envelope to read a note crafted for that exact moment.
            </p>
        """,
        unsafe_allow_html=True,
    )

    tab1, tab2, tab3 = st.tabs(["🌧️ Tough Days", "😂 Need a Laugh", "🌟 Big Milestones"])

    with tab1:
        st.markdown(
            """
            <div class="navy-accent-box">
                <strong>Open when days feel heavy:</strong><br><br>
                Pause, breathe, and remember you don't have to figure out every single thing today.
                Whenever things get overwhelming, I'm right here in your corner.
            </div>
            """,
            unsafe_allow_html=True,
        )

    with tab2:
        st.markdown(
            """
            <div class="navy-accent-box">
                <strong>Open when you need a smile:</strong><br><br>
                From random jokes to unplanned detours, half my best stories start with
                <em>"So me and my best friend were talking and..."</em>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with tab3:
        st.markdown(
            """
            <div class="navy-accent-box">
                <strong>Open when you hit a win:</strong><br><br>
                Celebrate loudly! Every step forward you take makes me proud—and this year is just getting started.
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<hr style='border-color: #D6C3A5; margin: 24px 0;'>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align: center; font-size: 1.7rem;'>📝 Add Extra Birthday Notes</h3>", unsafe_allow_html=True)

    for note in st.session_state.custom_notes:
        st.markdown(
            f"""
            <div style="background:#FAF6F0; border:1px solid #CBB492; border-radius:14px; padding:12px 16px; margin-bottom:10px;">
                💛 {note}
            </div>
            """,
            unsafe_allow_html=True,
        )

    new_note = st.text_input("Write another line or memory to pin to this page:")
    if st.button("Pin Note to Page"):
        if new_note.strip():
            st.session_state.custom_notes.append(new_note.strip())
            st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

    b1, b2 = st.columns(2)
    with b1:
        if st.button("⬅️ Back to Photos"):
            go_to(3)
            st.rerun()
    with b2:
        if st.button("Go to Grand Finale ➡️"):
            go_to(5)
            st.rerun()

# ==========================================
# PAGE 5: GRAND FINALE
# ==========================================
elif st.session_state.page == 5:
    st.markdown(
        f"""
        <div class="luxury-card" style="text-align: center;">
            <p style="letter-spacing: 0.16em; text-transform: uppercase; font-size: 0.8rem; font-weight: 700; color: #5C492E;">
                Happy Birthday Once More
            </p>
            <h2 style="font-size: 2.5rem; margin: 8px 0 14px 0;">🥂 Cheers to Your Best Year Yet!</h2>
            <p style="font-size: 1.05rem; line-height: 1.8; max-width: 640px; margin: 0 auto 22px auto; text-align: left;">
                Thank you for the friendship, the honesty, the laughter, and every memory we've built.
                May this year bring you <strong>{st.session_state.wish_vibe}</strong>, good health, peace of mind,
                and every blessing you've been wishing for.
                <br><br>
                Happy Birthday to my favorite person! 🎉❤️
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    b1, b2 = st.columns(2)
    with b1:
        if st.button("🎈 Launch Celebration Balloons"):
            st.balloons()
    with b2:
        if st.button("🔄 Start Over From Page 1"):
            st.session_state.page = 1
            st.session_state.candles_blown = False
            st.rerun()
