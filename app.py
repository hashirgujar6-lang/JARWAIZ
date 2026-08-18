import streamlit as st
import urllib.parse
import json
import re
from groq import Groq

# ==========================================
# GROQ API KEY CONFIGURATION
# ==========================================
GROQ_API_KEY = "Gsk_ClawgVZf9XAdMMo2PxIIWGdyb3FYsjmKD4A9SDlSsUWd0QB2cq1a"

client = Groq(api_key=GROQ_API_KEY) if GROQ_API_KEY != "YOUR_GROQ_KEY" else None

# App Configurations
OWNER_NAME = "Hashir"
CREATOR_NAME = "Hashir Shoaib"
OWNER_PASS = "0347471079 hashir"

st.set_page_config(page_title="JARVIS AI - Hybrid Groq System", page_icon="🤖", layout="wide")

# Custom UI Styling
st.markdown("""
    <style>
    .stApp { background-color: #0b0e14; color: #00f0ff; }
    .stTextInput input { background-color: #161b22; color: #00f0ff; border: 1px solid #00f0ff; }
    div[data-testid="stChatMessage"] { background-color: #161b22; border-radius: 10px; border: 1px solid #1f2937; }
    </style>
""", unsafe_allow_html=True)

st.title("🤖 JARVIS AI Assistant")
st.caption(f"Created by {CREATOR_NAME} | Groq Super-Fast Hybrid System")

# Sidebar - Security & Media Input
with st.sidebar:
    st.header("🔐 Master Security")
    pass_input = st.text_input("Enter Master Passcode", type="password")
    
    is_verified_owner = (pass_input == OWNER_PASS)
    if is_verified_owner:
        st.success(f"✓ Access Granted: Welcome Master {OWNER_NAME}!")
    elif pass_input:
        st.error("✗ Access Denied")
    else:
        st.warning("Guest Mode Active")

    st.markdown("---")
    st.header("📸 Gallery Input")
    uploaded_file = st.file_uploader("Upload Image", type=["jpg", "jpeg", "png"])
    if uploaded_file:
        st.image(uploaded_file, caption="Uploaded Input", use_column_width=True)

# Chat History
if "messages" not in st.session_state:
    st.session_state.messages = [{
        "role": "assistant", 
        "content": f"Greetings, Master {OWNER_NAME}. Groq Hybrid Brain & Media systems are fully operational."
    }]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# User Input Processing Logic
if user_input := st.chat_input("Command JARVIS..."):
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    prompt_lower = user_input.lower().strip()

    # ROUTE 1: FREE IMAGE GENERATION (Pollinations)
    if any(k in prompt_lower for k in ["image", "photo", "tasveer", "picture"]) and not any(k in prompt_lower for k in ["video", "song", "music"]):
        clean_prompt = re.sub(r'(banao|generate|make|me|a|an|photo|image|picture|tasveer|ki|ka)', '', user_input, flags=re.IGNORECASE).strip()
        encoded = urllib.parse.quote(clean_prompt if clean_prompt else user_input)
        img_url = f"https://pollinations.ai/p/{encoded}?width=1024&height=1024&seed=42"
        reply = f"Generating image, Boss...\n\n![Generated Image]({img_url})"
        
        st.session_state.messages.append({"role": "assistant", "content": reply})
        st.rerun()

    # ROUTE 2: FREE SHORT VIDEO GENERATION (Pollinations)
    elif any(k in prompt_lower for k in ["video", "clip", "animation"]):
        clean_prompt = re.sub(r'(banao|generate|make|me|a|an|video|clip|ki|ka)', '', user_input, flags=re.IGNORECASE).strip()
        encoded = urllib.parse.quote(clean_prompt if clean_prompt else user_input)
        vid_url = f"https://pollinations.ai/p/{encoded}?width=512&height=512&model=flux&video=true"
        reply = f"Rendering HD video, Master {OWNER_NAME}...\n\n<video width='100%' controls autoplay><source src='{vid_url}' type='video/mp4'></video>"
        
        st.session_state.messages.append({"role": "assistant", "content": reply})
        st.rerun()

    # ROUTE 3: FREE 30-SECOND MUSIC TRACKS (Pollinations)
    elif any(k in prompt_lower for k in ["song", "music", "gaana", "beat", "track"]):
        clean_prompt = re.sub(r'(banao|generate|make|me|a|an|song|music|gaana|beat|track|ki|ka)', '', user_input, flags=re.IGNORECASE).strip()
        encoded = urllib.parse.quote(f"{clean_prompt if clean_prompt else user_input} 30 seconds track")
        audio_url = f"https://pollinations.ai/p/{encoded}?model=audio"
        reply = f"Composing audio track for you, Master {OWNER_NAME}...\n\n<audio controls autoplay style='width: 100%;'><source src='{audio_url}' type='audio/mpeg'></audio>"
        
        st.session_state.messages.append({"role": "assistant", "content": reply})
        st.rerun()

    # ROUTE 4: SUPER-FAST SMART CHAT (Groq Brain)
    else:
        if client:
            try:
                chat_completion = client.chat.completions.create(
                    messages=[
                        {
                            "role": "system",
                            "content": f"You are JARVIS, an ultra-smart AI assistant created by {CREATOR_NAME}. Your Master and Owner is {OWNER_NAME}. Answer questions accurately, expertly, and politely."
                        },
                        {
                            "role": "user",
                            "content": user_input,
                        }
                    ],
                    model="llama-3.3-70b-versatile",
                )
                reply_text = chat_completion.choices[0].message.content
            except Exception as e:
                reply_text = f"Groq API Error: {str(e)}"
        else:
            reply_text = f"Master {OWNER_NAME}, Groq Client is not initialized."

        st.session_state.messages.append({"role": "assistant", "content": reply_text})
        st.rerun()
