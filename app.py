import streamlit as st

# --- CONFIGURATION ---
PASSCODE = "1234"

BESTIE_REASONS = [
    {
        "badge": "Reason 01",
        "title": "Main-Character Energy ✨",
        "note": "You walk into any room and immediately make the atmosphere warmer and brighter.",
    },
    {
        "badge": "Reason 02",
        "title": "Always Having My Back 🤍",
        "note": "Whether it's a quick vent or a big decision, I know I can count on you.",
    },
    {
        "badge": "Reason 03",
        "title": "Effortless Hangouts 🌸",
        "note": "Even doing nothing turns into the best stories and hardest laughs.",
    },
    {
        "badge": "Reason 04",
        "title": "Genuine Kindness 🌷",
        "note": "The way you care for people around you is one of your best traits.",
    },
]

BIRTHDAY_COUPONS = [
    "🎧 Unlimited emergency listening & pep-talk pass",
    "👑 Official Birthday VIP right to skip any small favor",
    "🌟 One custom birthday surprise of your choice this year",
]

st.set_page_config(
    page_title="Happy Birthday Bestie 🎂",
    page_icon="💌",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# --- HIGH-CONTRAST NAVY, CREAM & BEIGE UI ---
st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;0,700;1,600&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

        .stApp {
            background:
                radial-gradient(circle at 15% 12%, rgba(232, 211, 180, 0.7) 0%, transparent 42%),
                radial-gradient(circle at 88% 18%, rgba(15, 32, 61, 0.16) 0%, transparent 45%),
                linear-gradient(180deg, #FAF6F0 0%, #F2E7D7 55%, #E7D6BE 100%);
            color: #0F203D;
            font-family: 'Plus Jakarta Sans', sans-serif;
        }

        .block-container {
            max-width: 780px;
            padding-top: 1.6rem;
            padding-bottom: 3rem;
        }

        h1, h2, h3 {
            font-family: 'Cormorant Garamond', serif;
            color: #0F203D;
        }

        #MainMenu, footer, header {
            visibility: hidden;
        }

        /* Bold Top Header Visible From Afar */
        .top-bar {
            background: linear-gradient(135deg, #0D1C36 0%, #1B345E 100%);
            color: #FAF6F0;
            border: 2px solid #D6B480;
            border-radius: 22px;
            padding: 16px 24px;
            text-align: center;
            box-shadow: 0 14px 30px rgba(13, 28, 54, 0.22);
            margin-bottom: 18px;
        }
        .top-bar-tag {
            font-size: 0.75rem;
            letter-spacing: 0.16em;
            text-transform: uppercase;
            color: #EED5AE;
            font-weight: 700;
        }
        .top-bar-title {
            font-family: 'Cormorant Garamond', serif;
            font-size: 2rem;
            font-weight: 700;
            color: #FAF6F0;
            margin: 2px 0 0 0;
        }

        /* Main Card Container */
        .phone-card {
            background: linear-gradient(165deg, #FFFDF9 0%, #F5ECE0 100%);
            border: 2px solid #132647;
            border-radius: 28px;
            padding: 28px 24px;
            box-shadow: 0 18px 40px rgba(15, 32, 61, 0.15);
            margin-bottom: 18px;
        }

        .pin-display {
            background: #FAF6F0;
            border: 2px solid #132647;
            border-radius: 16px;
            padding: 14px;
            text-align: center;
            font-size: 1.8rem;
            letter-spacing: 14px;
            font-weight: 700;
            color: #0F203D;
            margin: 14px auto 18px auto;
            max-width: 260px;
        }

        .reason-tile {
            background: #FAF6F0;
            border: 1.5px solid #D2BC9B;
            border-radius: 18px;
            padding: 14px 16px;
            box-shadow: 0 8px 18px rgba(15, 32, 61, 0.1);
            margin-bottom: 14px;
            min-height: 135px;
        }
        .reason-badge {
            display: inline-block;
            background: #0F203D;
            color: #F4E2C4;
            font-size: 0.7rem;
            font-weight: 700;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            padding: 3px 9px;
            border-radius: 999px;
            margin-bottom: 8px;
        }
        .reason-title {
            font-family: 'Cormorant Garamond', serif;
            font-size: 1.35rem;
            font-weight: 700;
            color: #0F203D;
            margin-bottom: 4px;
        }
        .reason-note {
            font-size: 0.92rem;
            color: #162B4E;
            line-height: 1.45;
        }

        .letter-box {
            background: #FAF6F0;
            border: 2px dashed #132647;
            border-radius: 20px;
            padding: 22px;
            color: #0F203D;
            line-height: 1.75;
            font-size: 1rem;
            margin: 14px 0;
        }

        .cake-box {
            background: #0F203D;
            color: #FAF6F0;
            border: 2px solid #D6B480;
            border-radius: 22px;
            padding: 24px 18px;
            text-align: center;
            margin: 14px 0;
        }

        .wish-item {
            background: #FAF6F0;
            border-left: 4px solid #0F203D;
            border-radius: 12px;
            padding: 10px 14px;
            margin-bottom: 10px;
            color: #0F203D;
            font-size: 0.95rem;
        }

        div.stButton > button {
            background: linear-gradient(135deg, #0F203D 0%, #1E3868 100%);
            color: #FAF6F0;
            border: 1.5px solid #D6B480;
            border-radius: 14px;
            padding: 0.55rem 1rem;
            font-weight: 600;
            width: 100%;
            box-shadow: 0 6px 14px rgba(15, 32, 61, 0.16);
        }
        div.stButton > button:hover {
            background: linear-gradient(135deg, #1A3361 0%, #2C4E8C 100%);
            color: #FFFFFF;
            border-color: #F2D8AE;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- SESSION STATE ---
defaults = {
    "step": "passcode",  # passcode -> invite -> greeting -> reasons -> envelope -> wish_jar -> cake -> hug -> finale
    "entered_pin": "",
    "wrong_pin": False,
    "declined_count": 0,
    "envelope_open": False,
    "candles_blown": False,
    "hug_accepted": False,
    "claimed_coupon": None,
    "saved_wishes": ["More peace, confidence, and big wins this year ✨"],
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = list(v) if isinstance(v, list) else v

STEPS_ORDER = ["passcode", "invite", "greeting", "reasons", "envelope", "wish_jar", "cake", "hug", "finale"]

def go(step_name: str):
    st.session_state.step = step_name

# --- TOP BANNER & PROGRESS ---
st.markdown(
    """
    <div class="top-bar">
        <div class="top-bar-tag">Birthday Surprise Web App</div>
        <div class="top-bar-title">Happy Birthday, Bestie ✨</div>
    </div>
    """,
    unsafe_allow_html=True,
)

current_idx = STEPS_ORDER.index(st.session_state.step) + 1
st.progress(current_idx / len(STEPS_ORDER))

# =========================================================
# 1. PASSCODE SCREEN
# =========================================================
if st.session_state.step == "passcode":
    st.markdown(
        f"""
        <div class="phone-card" style="text-align: center;">
            <div style="font-size: 3.2rem;">🔐🐻</div>
            <h2 style="font-size: 2.1rem; margin: 6px 0;">Enter the Passcode</h2>
            <p style="color: #3D4F6E; margin-bottom: 4px;">
                Hint: Type <b>{PASSCODE}</b> to unlock your birthday surprise
            </p>
        """,
        unsafe_allow_html=True,
    )

    masked = " ".join(["●" if i < len(st.session_state.entered_pin) else "○" for i in range(4)])
    st.markdown(f'<div class="pin-display">{masked}</div>', unsafe_allow_html=True)

    if st.session_state.wrong_pin:
        st.error("WRONG PASSCODE! Try again.")

    rows = [["1", "2", "3"], ["4", "5", "6"], ["7", "8", "9"]]
    for r_idx, row in enumerate(rows):
        cols = st.columns(3)
        for c_idx, digit in enumerate(row):
            with cols[c_idx]:
                if st.button(digit, key=f"pin_{r_idx}_{c_idx}"):
                    st.session_state.wrong_pin = False
                    if len(st.session_state.entered_pin) < 4:
                        st.session_state.entered_pin += digit
                        st.rerun()

    b_col1, b_col2, b_col3 = st.columns(3)
    with b_col1:
        if st.button("Clear", key="pin_clear"):
            st.session_state.entered_pin = ""
            st.session_state.wrong_pin = False
            st.rerun()
    with b_col2:
        if st.button("0", key="pin_0"):
            st.session_state.wrong_pin = False
            if len(st.session_state.entered_pin) < 4:
                st.session_state.entered_pin += "0"
                st.rerun()
    with b_col3:
        if st.button("UNLOCK", key="pin_unlock"):
            if st.session_state.entered_pin == PASSCODE:
                st.session_state.wrong_pin = False
                st.balloons()
                go("invite")
                st.rerun()
            else:
                st.session_state.wrong_pin = True
                st.session_state.entered_pin = ""
                st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

# =========================================================
# 2. "WANT TO SEE?" PROMPT (YES / NO)
# =========================================================
elif st.session_state.step == "invite":
    st.markdown(
        """
        <div class="phone-card" style="text-align: center;">
            <div style="font-size: 3.4rem;">🎁🧸</div>
            <h2 style="font-size: 2.1rem; margin: 10px 0;">I made something special for you,<br>do you want to see?</h2>
            <p style="color: #3D4F6E;">Tap YES to open your birthday pages.</p>
        """,
        unsafe_allow_html=True,
    )

    if st.session_state.declined_count > 0:
        st.info(f"Nice try! You tapped NO {st.session_state.declined_count}x—press YES to see your surprise.")

    c1, c2 = st.columns(2)
    with c1:
        if st.button("YES! ✨"):
            go("greeting")
            st.rerun()
    with c2:
        if st.button("NO"):
            st.session_state.declined_count += 1
            st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

# =========================================================
# 3. BIRTHDAY GREETING CARD
# =========================================================
elif st.session_state.step == "greeting":
    st.markdown(
        """
        <div class="phone-card" style="text-align: center;">
            <div style="font-size: 3.6rem;">🎂🎉</div>
            <h2 style="font-size: 2.3rem; margin: 8px 0;">Happy Birthday, Best Friend!</h2>
            <p style="font-size: 1.05rem; color: #263859; max-width: 520px; margin: 0 auto 20px auto;">
                Today is all about celebrating you, your kindness, and another great year ahead.
            </p>
        """,
        unsafe_allow_html=True,
    )
    if st.button("🌟 Bestie Highlights & Coupons"):
        go("reasons")
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# =========================================================
# 4. BESTIE HIGHLIGHTS & BIRTHDAY COUPONS
# =========================================================
elif st.session_state.step == "reasons":
    st.markdown(
        """
        <div class="phone-card">
            <h2 style="text-align: center; font-size: 2.1rem; margin-bottom: 4px;">Why You're Iconic 🤍</h2>
            <p style="text-align: center; color: #3D4F6E; margin-bottom: 18px;">
                A few reasons you're the best, plus a birthday perk to claim.
            </p>
        """,
        unsafe_allow_html=True,
    )

    grid = st.columns(2)
    for idx, item in enumerate(BESTIE_REASONS):
        with grid[idx % 2]:
            st.markdown(
                f"""
                <div class="reason-tile">
                    <span class="reason-badge">{item['badge']}</span>
                    <div class="reason-title">{item['title']}</div>
                    <div class="reason-note">{item['note']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<h3 style='text-align: center; margin-top: 12px;'>Claim One Birthday Coupon 🎟️</h3>", unsafe_allow_html=True)
    for idx, coupon in enumerate(BIRTHDAY_COUPONS):
        if st.button(coupon, key=f"coupon_{idx}"):
            st.session_state.claimed_coupon = coupon
            st.rerun()

    if st.session_state.claimed_coupon:
        st.success(f"Claimed: {st.session_state.claimed_coupon}")

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("💌 Read Birthday Letter"):
        go("envelope")
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# =========================================================
# 5. ENVELOPE TAP -> LETTER REVEAL
# =========================================================
elif st.session_state.step == "envelope":
    st.markdown(
        """
        <div class="phone-card" style="text-align: center;">
            <h2 style="font-size: 2.1rem;">A Letter From My Heart 💌</h2>
        """,
        unsafe_allow_html=True,
    )

    if not st.session_state.envelope_open:
        st.markdown(
            """
            <div style="font-size: 4.5rem; margin: 18px 0;">✉️🌸</div>
            <p style="color: #3D4F6E;">Tap the button below to open the envelope.</p>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Tap Envelope to Open"):
            st.session_state.envelope_open = True
            st.rerun()
    else:
        st.markdown(
            """
            <div class="letter-box" style="text-align: left;">
                <strong>Happy Birthday, Bestie! 🎂✨</strong><br><br>
                Today is your special day, and I just want to pray that every blessing, peace of mind,
                and happiness fills your life. May every dream you hold close come true, and may every
                step ahead be brighter than the last.<br><br>
                I'm so grateful for all the laughs, talks, and memories we've shared. Thank you for being
                such an amazing friend!
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("🫙 Open Birthday Wish Jar"):
            go("wish_jar")
            st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

# =========================================================
# 6. NEW PAGE: BIRTHDAY WISH JAR FOR HER
# =========================================================
elif st.session_state.step == "wish_jar":
    st.markdown(
        """
        <div class="phone-card">
            <div style="text-align: center; font-size: 3.3rem;">🫙✨</div>
            <h2 style="text-align: center; font-size: 2.1rem; margin: 6px 0;">Your Birthday Wish Jar</h2>
            <p style="text-align: center; color: #3D4F6E; margin-bottom: 16px;">
                Drop a goal, prayer, or dream you want for this year into your jar.
            </p>
        """,
        unsafe_allow_html=True,
    )

    new_wish = st.text_input("Write a wish for this year", placeholder="e.g., Acing my goals and traveling more...")
    if st.button("➕ Add Wish to Jar"):
        if new_wish.strip():
            st.session_state.saved_wishes.append(new_wish.strip())
            st.rerun()
        else:
            st.warning("Type a wish first before adding it to the jar.")

    st.markdown("<h3 style='margin-top: 16px;'>Wishes Inside Your Jar 🌟</h3>", unsafe_allow_html=True)
    for idx, wish in enumerate(st.session_state.saved_wishes, start=1):
        st.markdown(f'<div class="wish-item"><b>Wish {idx}:</b> {wish}</div>', unsafe_allow_html=True)

    if st.button("🎂 Something Special (Birthday Cake)"):
        go("cake")
        st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

# =========================================================
# 7. MAKE A BIRTHDAY WISH (Blow Candles)
# =========================================================
elif st.session_state.step == "cake":
    st.markdown(
        """
        <div class="phone-card">
            <h2 style="text-align: center; font-size: 2.1rem;">Make A Birthday Wish! 🎂</h2>
            <p style="text-align: center; color: #3D4F6E;">Close your eyes, make a wish, and blow out the candles.</p>
        """,
        unsafe_allow_html=True,
    )

    if not st.session_state.candles_blown:
        st.markdown(
            """
            <div class="cake-box">
                <div style="font-size: 3.8rem; letter-spacing: 8px;">🕯️🕯️🕯️<br>🎂</div>
                <div style="margin-top: 8px; color: #F2D8AE;">Candles are lit!</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("💨 Blow the Candles"):
            st.session_state.candles_blown = True
            st.snow()
            st.rerun()
    else:
        st.markdown(
            """
            <div class="cake-box">
                <div style="font-size: 3.8rem; letter-spacing: 8px;">💨💨💨<br>🎂</div>
                <div style="margin-top: 8px; color: #F2D8AE;">Wish made! ✨</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("🤗 Next Surprise"):
            go("hug")
            st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

# =========================================================
# 8. VIRTUAL HUG & PLAYFUL POP-UP
# =========================================================
elif st.session_state.step == "hug":
    st.markdown(
        """
        <div class="phone-card" style="text-align: center;">
            <div style="font-size: 3.4rem;">🤗🧸</div>
            <h2 style="font-size: 2.1rem; margin: 8px 0;">Virtual Hug For You!</h2>
            <p style="color: #3D4F6E; font-weight: 600;">Wishing you the happiest day ever!</p>
        """,
        unsafe_allow_html=True,
    )

    if not st.session_state.hug_accepted:
        st.markdown("<p style='font-size: 1.1rem; margin-top: 12px;'><b>Ready for the final birthday toast?</b></p>", unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1:
            if st.button("YES! 🎉"):
                st.session_state.hug_accepted = True
                st.balloons()
                st.rerun()
        with c2:
            if st.button("Playful NO"):
                st.toast("Haha, NO isn't allowed on your birthday! Tap YES 🎉")
    else:
        st.success("Yayyy! 🎉 Happy Birthday to my amazing best friend!")
        if st.button("🥂 Go to Finale"):
            go("finale")
            st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

# =========================================================
# 9. FINALE & REPLAY
# =========================================================
elif st.session_state.step == "finale":
    st.markdown(
        """
        <div class="phone-card" style="text-align: center;">
            <div style="font-size: 3.5rem;">🥂✨🎈</div>
            <h2 style="font-size: 2.3rem; margin: 8px 0;">Happy Birthday Once Again!</h2>
            <p style="color: #263859; max-width: 500px; margin: 0 auto 20px auto; line-height: 1.7;">
                Here is to another year of friendship, growth, laughter, and unforgettable memories.
            </p>
        """,
        unsafe_allow_html=True,
    )
    c1, c2 = st.columns(2)
    with c1:
        if st.button("🎈 Celebrate Again"):
            st.balloons()
    with c2:
        if st.button("🔄 Replay From Start"):
            for k, v in defaults.items():
                st.session_state[k] = list(v) if isinstance(v, list) else v
            st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)
