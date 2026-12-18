from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage

st.set_page_config(page_title="Mood AI Agent", page_icon="🎭", layout="centered")

# ---------------------------------------------------------------- config
MOODS = {
    "Happy": {
        "emoji": "😄",
        "tagline": "Sunshine in chat form",
        "accent": "#F59E0B",
        "accent2": "#FB7185",
    },
    "Sad": {
        "emoji": "😢",
        "tagline": "Gloomy, but still helpful",
        "accent": "#3B82F6",
        "accent2": "#6366F1",
    },
    "Angry": {
        "emoji": "😠",
        "tagline": "Short fuse, sharp replies",
        "accent": "#EF4444",
        "accent2": "#F97316",
    },
}


@st.cache_resource
def get_model():
    return ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")


model = get_model()

# ---------------------------------------------------------------- state
if "mood" not in st.session_state:
    st.session_state.mood = None
if "messages" not in st.session_state:
    st.session_state.messages = []
if "ended" not in st.session_state:
    st.session_state.ended = False


def select_mood(mood_name):
    st.session_state.mood = mood_name
    st.session_state.ended = False
    # Short term memory: the whole conversation is kept in session state
    st.session_state.messages = [
        SystemMessage(content=f"You're a very {mood_name} AI Agent but you respond very concisely")
    ]


def reset_chat():
    st.session_state.mood = None
    st.session_state.messages = []
    st.session_state.ended = False


# ---------------------------------------------------------------- styling
BASE_CSS = """
<style>
#MainMenu, footer {visibility: hidden;}
.block-container {max-width: 820px; padding-top: 2.2rem; padding-bottom: 6rem;}
.hero-title {
    font-size: 2.8rem; font-weight: 800; line-height: 1.15; margin: 0;
    background: linear-gradient(90deg, __A1__, __A2__);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
}
.hero-sub {opacity: .7; font-size: 1.05rem; margin: .4rem 0 1.6rem 0;}
.mood-pill {
    display: inline-block; padding: .25rem .85rem; border-radius: 999px;
    background: linear-gradient(90deg, __A1__, __A2__);
    color: #fff; font-weight: 600; font-size: .85rem; margin-left: .6rem;
    vertical-align: middle;
}
.welcome-card {
    text-align: center; padding: 2.4rem 1.5rem; margin: 1.2rem 0;
    border-radius: 20px; border: 1px dashed __A1__;
    background: linear-gradient(135deg, __A1__18, __A2__18);
}
.welcome-card .big {font-size: 3rem; margin-bottom: .3rem;}
.welcome-card .txt {opacity: .75;}
[data-testid="stChatMessage"] {
    border: 1px solid rgba(128,128,128,.22); border-radius: 18px;
    padding: .9rem 1.1rem; margin-bottom: .7rem;
    background: rgba(128,128,128,.06);
}
[data-testid="stChatInput"] {border-radius: 16px;}
[data-testid="stChatInput"]:focus-within {
    border-color: __A1__; box-shadow: 0 0 0 1px __A1__;
}
</style>
"""

PICKER_CSS = """
<style>
.st-key-mood_picker button {
    height: 150px; border-radius: 22px; font-size: 1.35rem; font-weight: 700;
    border: 2px solid rgba(128,128,128,.25); transition: all .18s ease;
    background: rgba(128,128,128,.06);
}
.st-key-mood_picker button:hover {transform: translateY(-4px);}
.st-key-mood_Happy button:hover {border-color: #F59E0B; box-shadow: 0 10px 28px #F59E0B44;}
.st-key-mood_Sad button:hover {border-color: #3B82F6; box-shadow: 0 10px 28px #3B82F644;}
.st-key-mood_Angry button:hover {border-color: #EF4444; box-shadow: 0 10px 28px #EF444444;}
.st-key-mood_picker [data-testid="stCaptionContainer"] {text-align: center;}
</style>
"""


def inject_css(a1, a2, extra=""):
    css = BASE_CSS.replace("__A1__", a1).replace("__A2__", a2)
    st.markdown(css + extra, unsafe_allow_html=True)


# ---------------------------------------------------------------- mood picker (in-chat)
if st.session_state.mood is None:
    inject_css("#8B5CF6", "#EC4899", PICKER_CSS)

    st.markdown('<p class="hero-title">🎭 Mood AI Agent</p>', unsafe_allow_html=True)
    st.markdown(
        '<p class="hero-sub">Pick how your agent feels today, then ask it anything.</p>',
        unsafe_allow_html=True,
    )

    with st.container(key="mood_picker"):
        cols = st.columns(3)
        for col, (name, cfg) in zip(cols, MOODS.items()):
            with col:
                st.button(
                    f"{cfg['emoji']}  {name}",
                    key=f"mood_{name}",
                    on_click=select_mood,
                    args=(name,),
                    use_container_width=True,
                )
                st.caption(cfg["tagline"])
    st.stop()

# ---------------------------------------------------------------- chat view
mood = st.session_state.mood
cfg = MOODS[mood]
inject_css(cfg["accent"], cfg["accent2"])

head_left, head_right = st.columns([4, 1], vertical_alignment="center")
with head_left:
    st.markdown(
        f'<p class="hero-title" style="font-size:2rem;">{cfg["emoji"]} Mood AI Agent'
        f'<span class="mood-pill">{mood}</span></p>',
        unsafe_allow_html=True,
    )
    st.caption("Ask me anything (type 'exit' or '0' to end the chat)")
with head_right:
    st.button("🔄 Change mood", on_click=reset_chat, use_container_width=True)

# Welcome state (only the system message exists)
if len(st.session_state.messages) == 1:
    st.markdown(
        f"""
        <div class="welcome-card">
            <div class="big">{cfg['emoji']}</div>
            <div style="font-size:1.25rem;font-weight:700;">Your {mood.lower()} agent is ready</div>
            <div class="txt">{cfg['tagline']}. Type a message below to start.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# Render previous conversation (the system message stays hidden)
for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user", avatar="🧑"):
            st.write(msg.content)
    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant", avatar=cfg["emoji"]):
            st.write(msg.content)

if st.session_state.ended:
    st.info("Chat ended. Click **Change mood** to start a new chat.")

prompt = st.chat_input(
    f"Message your {mood.lower()} agent...", disabled=st.session_state.ended
)

if prompt:
    st.session_state.messages.append(HumanMessage(content=prompt))
    with st.chat_message("user", avatar="🧑"):
        st.write(prompt)

    if prompt.lower() in ("exit", "0"):
        st.session_state.ended = True
        st.rerun()
    else:
        with st.chat_message("assistant", avatar=cfg["emoji"]):
            with st.spinner("Thinking..."):
                response = model.invoke(st.session_state.messages)
            st.write(response.text)
        st.session_state.messages.append(AIMessage(content=response.text))