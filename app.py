import streamlit as st

# --- CONFIGURATION ---
PASSCODE = "1112"

BESTIE_REASONS = [
    {
        "badge": "Reason 01",
        "title": "Main-Character Energy ✨",
        "note": "You walk into any room and somehow make everything feel brighter. Your presence has its own magic, and you never even realize how much happiness you bring to the people around you.",
    },
    {
        "badge": "Reason 02",
        "title": "Always Having My Back 🤍",
        "note": "No matter what happens, knowing that I have someone like you makes everything feel a little easier. You make me feel supported, understood, and never alone.",
    },
    {
        "badge": "Reason 03",
        "title": "Effortless Hangouts 🌸",
        "note": "Even the most ordinary moments become unforgettable when I'm with you. We don't need fancy plans or special places because your company is enough to make any day special.",
    },
    {
        "badge": "Reason 04",
        "title": "Genuine Kindness 🌷",
        "note": "The way you care about others, notice little things, and make people feel valued says so much about your heart. Your kindness is something that makes you truly special.",
    },
    {
        "badge": "Reason 05",
        "title": "Your Beautiful Smile 🦋",
        "note": "Your smile has a way of making even the dullest moments feel better. I hope you always have countless reasons to smile because you deserve a happiness that never fades.",
    },
    {
        "badge": "Reason 06",
        "title": "My Personal Therapist 😂",
        "note": "I can tell you the most confusing stories, overthink the smallest things, and repeat the same problem a hundred times, and somehow you still listen to me. Honestly, you deserve an award for your patience.",
    },
    {
        "badge": "Reason 07",
        "title": "Unlimited Laughter 🤣",
        "note": "Some of our funniest moments probably wouldn't make sense to anyone else. Our random jokes, silly conversations, and uncontrollable laughter are memories I never want to forget.",
    },
    {
        "badge": "Reason 08",
        "title": "The Comfort of Being Myself 🫶",
        "note": "With you, I never have to pretend to be perfect or hide my weird side. I can be completely myself without worrying about being judged, and that comfort means more than words can explain.",
    },
    {
        "badge": "Reason 09",
        "title": "Your Strong Personality 👑",
        "note": "I admire the way you handle things, stand for yourself, and keep moving forward even when life gets difficult. You are stronger than you sometimes realize, and I hope you never forget that.",
    },
    {
        "badge": "Reason 10",
        "title": "Random Conversations 💌",
        "note": "From serious discussions to the most useless topics in the world, I love how we can talk about absolutely anything. Even a simple conversation with you can become the highlight of my day.",
    },
    {
        "badge": "Reason 11",
        "title": "Your Unpredictable Madness 🤪",
        "note": "You have a special talent for turning normal situations into complete chaos, and honestly, that's one of my favourite things about you. Life would be so boring without your crazy side.",
    },
    {
        "badge": "Reason 12",
        "title": "A Heart Full of Love ❤️",
        "note": "You have so much love to give, even through the smallest gestures. The way you make people feel important and cared for is beautiful, and I hope you receive the same love in return.",
    },
    {
        "badge": "Reason 13",
        "title": "My Secret Keeper 🔐",
        "note": "It's such a beautiful feeling to have someone I can share my thoughts, secrets, embarrassing stories, and random worries with. Thank you for being someone I can trust without hesitation.",
    },
    {
        "badge": "Reason 14",
        "title": "Your Little Habits 🌻",
        "note": "It's not always the big things that make someone special. Sometimes it's your expressions, your reactions, your way of talking, and those little habits that make you uniquely YOU.",
    },
    {
        "badge": "Reason 15",
        "title": "Making Ordinary Days Special 🌈",
        "note": "You don't need to do anything extraordinary to make me happy. Just having you around, sharing a laugh, or spending a little time together is enough to turn an ordinary day into a beautiful memory.",
    },
    {
        "badge": "Reason 16",
        "title": "Your Endless Support 🌺",
        "note": "You encourage me in ways you might not even notice. Whether I'm excited about something or doubting myself, your support reminds me that I can keep going and believe in myself.",
    },
    {
        "badge": "Reason 17",
        "title": "Beautiful Inside and Out 🪞",
        "note": "Your beauty isn't limited to your appearance. It's in your thoughts, your personality, your kindness, your laughter, and the way you make people feel. You are beautiful in so many different ways.",
    },
    {
        "badge": "Reason 18",
        "title": "Unforgettable Memories 📸",
        "note": "Every little moment we have shared has become a part of my favourite memories. I wish we could pause time sometimes, just to enjoy those moments a little longer and create a million more together.",
    },
    {
        "badge": "Reason 19",
        "title": "One of My Favourite Blessings 🧿",
        "note": "Having you in my life is something I genuinely appreciate. Among all the people we meet, finding someone with whom we can share such a beautiful bond is rare, and I'm grateful for it.",
    },
    {
        "badge": "Reason 20",
        "title": "Simply Because You're YOU ♾️",
        "note": "I could write a thousand reasons and still never explain completely why you mean so much to me. You don't have to be perfect, do anything special, or prove your worth. Just being you is already enough.",
    },
]

st.set_page_config(
    page_title="Happy 20th Birthday my dear masha💕💕 with all these 20 reasons",
    page_icon="😍",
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

        .milestone-20 {
            background: linear-gradient(135deg, #0D1C36 0%, #1B345E 100%);
            border: 2px solid #D6B480;
            border-radius: 24px;
            padding: 24px 20px;
            color: #FAF6F0;
            margin: 14px 0 18px 0;
            box-shadow: 0 12px 26px rgba(13, 28, 54, 0.18);
        }
        .milestone-number {
            font-family: 'Cormorant Garamond', serif;
            font-size: 4.2rem;
            font-weight: 700;
            line-height: 1;
            color: #F2D8AE;
        }
        .milestone-pill {
            display: inline-block;
            background: rgba(242, 216, 174, 0.16);
            border: 1px solid #D6B480;
            color: #F4E2C4;
            font-size: 0.78rem;
            font-weight: 700;
            letter-spacing: 0.12em;
            text-transform: uppercase;
            padding: 5px 14px;
            border-radius: 999px;
            margin-bottom: 10px;
        }

        .reason-tile {
            background: #FAF6F0;
            border: 1.5px solid #D2BC9B;
            border-radius: 18px;
            padding: 14px 16px;
            box-shadow: 0 8px 18px rgba(15, 32, 61, 0.1);
            margin-bottom: 14px;
            min-height: 165px;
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
    "step": "passcode",  # passcode -> invite -> greeting -> twenty -> reasons -> envelope -> wish_jar -> cake -> hug -> finale
    "entered_pin": "",
    "wrong_pin": False,
    "declined_count": 0,
    "envelope_open": False,
    "candles_blown": False,
    "hug_accepted": False,
    "saved_wishes": ["More peace, confidence, and big wins this year ✨"],
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = list(v) if isinstance(v, list) else v

STEPS_ORDER = ["passcode", "invite", "greeting", "twenty", "reasons", "envelope", "wish_jar", "cake", "hug", "finale"]

def go(step_name: str):
    st.session_state.step = step_name

# --- TOP BANNER & PROGRESS ---
st.markdown(
    """
    <div class="top-bar">
        <div class="top-bar-tag">Happy happy birthday Ayesha</div>
        <div class="top-bar-title">Happy Birthday, Masha ✨</div>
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
    if st.button("👑 Celebrate Turning 20"):
        go("twenty")
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# =========================================================
# 4. HAPPY 20TH BIRTHDAY MILESTONE PAGE
# =========================================================
elif st.session_state.step == "twenty":
    st.markdown(
        """
        <div class="phone-card" style="text-align: center;">
            <div class="milestone-20">
                <div class="milestone-pill">Chapter 20 Unlocked ✨</div>
                <div class="milestone-number">20</div>
                <h2 style="color: #FAF6F0; font-size: 2.2rem; margin: 8px 0 6px 0;">
                    Happy 20th Birthday, Masha! 👑🎂
                </h2>
                <p style="color: #EED5AE; max-width: 500px; margin: 0 auto; line-height: 1.6;">
                    Twenty years of your smile, kindness, and unforgettable energy—and your best decade is just beginning.
                </p>
            </div>
            <p style="color: #263859; font-size: 1rem; margin-bottom: 18px;">
                To celebrate you turning <b>20</b>, here are <b>20 reasons</b> why you're iconic and the absolute best.
            </p>
        """,
        unsafe_allow_html=True,
    )
    if st.button("✨ See All 20 Reasons You're Iconic & Best"):
        go("reasons")
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# =========================================================
# 5. 20 REASONS YOU'RE ICONIC & BEST
# =========================================================
elif st.session_state.step == "reasons":
    st.markdown(
        """
        <div class="phone-card">
            <h2 style="text-align: center; font-size: 2.1rem; margin-bottom: 4px;">
                Happy 20th Birthday: 20 Reasons You're Iconic & Best 🤍
            </h2>
            <p style="text-align: center; color: #3D4F6E; margin-bottom: 18px;">
                Twenty reasons why you're genuinely one of a kind.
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

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("💌 Read Birthday Letter"):
        go("envelope")
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# =========================================================
# 6. ENVELOPE TAP -> LETTER REVEAL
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
                <h3>Happy Birthday to My Forever Best Friend! ❤️🎂</h3>

I honestly don't know where to start because there are so many things I want to say to you. Today is not just your birthday; it's a day to celebrate the existence of someone who makes life a little more beautiful just by being in it.<br><br>

You are not just my best friend; you are one of my favourite person to share random thoughts with, laugh over silly things, talk about absolutely nothing, and create memories that I'll cherish forever. Sometimes I wonder how one person can be so special without even trying. And that's exactly what you are!<br><br>

I hope you always find reasons to smile, even on your hardest days. I hope life gives you everything your heart secretly wishes for. May you achieve all your dreams, meet beautiful opportunities, and never lose the beautiful person you are.<br><br>

I want you to know that you never have to pretend to be someone else around me. Be crazy, be emotional, be annoying, be yourself. I'll always appreciate the real you.<br><br>

Thank you for being the person you are. Thank you for all the laughter, unforgettable moments, random conversations, and little things that might seem ordinary but mean so much to me.<br><br>

One thing I wish for us is that no matter how busy life gets, how much we grow, or how many new chapters we enter, we never become strangers. I want us to look back years from now and laugh at how crazy we were.<br><br>

And please remember, you deserve happiness that doesn't come with conditions, love that doesn't hurt, and success that makes you proud of yourself.<br><br>

<b>Happy Birthday once again, my favourite human!</b> Never stop shining, never stop dreaming, and never forget how precious you are.<br><br>

Lots of love, hugs, and endless birthday wishes! ❤️🫂<br><br>

<b>Forever your bestie! ♾️💕</b>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("🫙 Open Birthday Wish Jar"):
            go("wish_jar")
            st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

# =========================================================
# 7. BIRTHDAY WISH JAR FOR HER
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
# 8. MAKE A BIRTHDAY WISH (Blow Candles)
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
# 9. VIRTUAL HUG & PLAYFUL POP-UP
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
# 10. FINALE & REPLAY
# =========================================================
elif st.session_state.step == "finale":
    st.markdown(
        """
        <div class="phone-card" style="text-align: center;">
            <div style="font-size: 3.5rem;">🥂✨🎈</div>
            <h2 style="font-size: 2.3rem; margin: 8px 0;">Happy 20th Birthday Once Again!</h2>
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
