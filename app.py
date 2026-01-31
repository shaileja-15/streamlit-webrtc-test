import streamlit as st
from streamlit_webrtc import webrtc_streamer, WebRtcMode

st.set_page_config(page_title="Live Video Test", layout="centered")

st.title("🎥 Live Camera Test")
st.write("Allow camera & microphone when browser asks.")

webrtc_streamer(
    key="camera",
    mode=WebRtcMode.SENDRECV,
    media_stream_constraints={
        "video": True,
        "audio": True
    },
)
