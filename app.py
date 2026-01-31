import streamlit as st
from streamlit_webrtc import webrtc_streamer, WebRtcMode

st.set_page_config(page_title="Auto Camera & Mic", layout="centered")

st.title("🎥🎤 Auto Camera & Mic Test")
st.write("Camera and microphone connect automatically.")

webrtc_streamer(
    key="auto",
    mode=WebRtcMode.SENDRECV,

    # Force browser to pick default devices
    media_stream_constraints={
        "video": {
            "facingMode": "user"   # laptop front camera
        },
        "audio": True
    },

    # Hide device selector UI
    video_html_attrs={
        "autoPlay": True,
        "muted": True,
        "playsInline": True,
    },
)
