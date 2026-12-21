
import requests
import streamlit as st

# ==========================================
# CONFIGURATION
# ==========================================

MODEL = "qwen2.5:3b"
OLLAMA_URL = "http://localhost:11434/api/chat"

DEFAULT_SYSTEM_PROMPT = """
You are my personal AI assistant.
Be friendly, clear, practical and intelligent.
Explain concepts simply and provide examples when useful.
Be honest about uncertainty.
"""

st.set_page_config(
    page_title="AURA AI",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# LIGHT THEME CSS
# ==========================================

st.markdown("""
<style>

/* Main application */
.stApp {
    background-color: #F8F9FC;
    color: #20243A;
}

/* Main content */
.block-container {
    max-width: 1050px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

/* Global text */
.stApp p,
.stApp li,
.stApp label,
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp span {
    color: #20243A;
}

/* Headings */
h1, h2, h3, h4 {
    font-weight: 700 !important;
    letter-spacing: -0.5px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #E8EAF0;
}

section[data-testid="stSidebar"] * {
    color: #30364B !important;
}

/* Brand */
.brand {
    color: #7465DB !important;
    font-size: 27px;
    font-weight: 800;
    letter-spacing: -1px;
}

.eyebrow {
    color: #7869DD !important;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
}

.subtitle {
    color: #737B90 !important;
    font-size: 15px;
}

/* Chat messages */
div[data-testid="stChatMessage"] {
    background: #FFFFFF !important;
    border: 1px solid #E8EAF0 !important;
    border-radius: 16px;
    padding: 18px 20px;
    margin-bottom: 14px;
}

div[data-testid="stChatMessage"] * {
    color: #20243A !important;
}

/* Chat input */
div[data-testid="stChatInput"] {
    background: #FFFFFF !important;
    border: 1px solid #DDE1EB !important;
    border-radius: 15px !important;
}

div[data-testid="stChatInput"] textarea {
    color: #20243A !important;
    -webkit-text-fill-color: #20243A !important;
    background-color: #FFFFFF !important;
    caret-color: #7465DB !important;
}

div[data-testid="stChatInput"] textarea::placeholder {
    color: #9299A9 !important;
    -webkit-text-fill-color: #9299A9 !important;
}

/* Text area */
.stTextArea textarea {
    background-color: #F8F9FC !important;
    color: #20243A !important;
    -webkit-text-fill-color: #20243A !important;
    border: 1px solid #DDE1EB !important;
    border-radius: 10px !important;
    caret-color: #7465DB !important;
}

.stTextArea textarea::placeholder {
    color: #9299A9 !important;
}

/* Buttons */
.stButton button {
    background: #7465DB !important;
    color: #FFFFFF !important;
    border: 1px solid #7465DB !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
}

.stButton button p {
    color: #FFFFFF !important;
}

.stButton button:hover {
    background: #6253C9 !important;
    border-color: #6253C9 !important;
}

/* Captions */
[data-testid="stCaptionContainer"] * {
    color: #858DA0 !important;
}

/* Divider */
hr {
    border-color: #E8EAF0 !important;
}

/* Welcome cards */
.welcome-card {
    background: #FFFFFF;
    border: 1px solid #E8EAF0;
    border-radius: 15px;
    padding: 22px;
    min-height: 135px;
    margin-bottom: 14px;
}

.welcome-card h4 {
    color: #20243A !important;
}

.welcome-card p {
    color: #737B90 !important;
    font-size: 13px;
}

.card-icon {
    font-size: 25px;
    margin-bottom: 10px;
}

/* Status */
.status {
    background: #E8F7EF;
    color: #16834C !important;
    padding: 7px 13px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 600;
}

/* Code blocks */
.stCodeBlock {
    border-radius: 10px;
    border: 1px solid #E8EAF0;
}

/* Top header */
header[data-testid="stHeader"] {
    background: transparent;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SESSION STATE
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown(
        '<div class="brand">✦ Aven</div>',
        unsafe_allow_html=True
    )

    st.caption("YOUR PERSONAL LOCAL ASSISTANT")

    st.divider()

    st.markdown("### ⚙️ Configuration")

    st.markdown("**AI Model**")
    st.code(MODEL)

    st.markdown("**System Instructions**")

    system_prompt = st.text_area(
        "Customize your AI personality",
        value=DEFAULT_SYSTEM_PROMPT,
        height=220,
        label_visibility="collapsed"
    )

    st.caption("Customize how your assistant responds.")

    st.divider()

    st.markdown("### 💬 Conversation")

    message_count = len(st.session_state.messages) // 2

    st.caption(f"{message_count} messages exchanged")

    if st.button("＋ New conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.caption("Powered by Ollama · Running locally")


# ==========================================
# MAIN HEADER
# ==========================================

left, right = st.columns([4, 1])

with left:

    st.markdown(
        '<div class="eyebrow">YOUR PRIVATE AI WORKSPACE</div>',
        unsafe_allow_html=True
    )

    st.markdown("# Aven")

    st.markdown(
        '<p class="subtitle">'
        'A personal AI assistant powered by your local language model.'
        '</p>',
        unsafe_allow_html=True
    )

with right:

    st.markdown(
        '<div style="text-align:right;padding-top:25px;">'
        '<span class="status">● LOCAL MODEL</span>'
        '</div>',
        unsafe_allow_html=True
    )

st.divider()


# ==========================================
# WELCOME SCREEN
# ==========================================

if not st.session_state.messages:

    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:

        st.markdown(
            """
            <div class="welcome-card">
                <div class="card-icon">⌘</div>
                <h4>Learn something</h4>
                <p>Understand complex concepts in simple language.</p>
            </div>

            <div class="welcome-card">
                <div class="card-icon">✧</div>
                <h4>Explore ideas</h4>
                <p>Brainstorm and discover new possibilities.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:

        st.markdown(
            """
            <div class="welcome-card">
                <div class="card-icon">⌨</div>
                <h4>Write code</h4>
                <p>Debug programs and understand programming.</p>
            </div>

            <div class="welcome-card">
                <div class="card-icon">◈</div>
                <h4>Solve problems</h4>
                <p>Break problems into practical steps.</p>
            </div>
            """,
            unsafe_allow_html=True
        )


# ==========================================
# DISPLAY CHAT HISTORY
# ==========================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# ==========================================
# CHAT INPUT
# ==========================================

user_message = st.chat_input("Message AURA AI...")


# ==========================================
# OLLAMA RESPONSE
# ==========================================

if user_message:

    st.session_state.messages.append(
        {"role": "user", "content": user_message}
    )

    with st.chat_message("user"):
        st.markdown(user_message)

    with st.chat_message("assistant"):

        with st.spinner("AURA is thinking..."):

            try:

                conversation = [
                    {
                        "role": "system",
                        "content": system_prompt
                    }
                ] + st.session_state.messages

                response = requests.post(
                    OLLAMA_URL,
                    json={
                        "model": MODEL,
                        "messages": conversation,
                        "stream": False
                    },
                    timeout=180
                )

                response.raise_for_status()

                result = response.json()

                ai_reply = result["message"]["content"]

                if not isinstance(ai_reply, str):
                    raise ValueError("Unexpected Ollama response.")

                st.markdown(ai_reply)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": ai_reply
                    }
                )

            except requests.RequestException as error:

                st.error(f"Could not connect to Ollama: {error}")

                st.session_state.messages.pop()

            except (ValueError, KeyError, TypeError) as error:

                st.error(f"Unexpected Ollama response: {error}")

                st.session_state.messages.pop()
