import streamlit as st
from streamlit_webrtc import webrtc_streamer, WebRtcMode

st.set_page_config(page_title="Live Camera Test")

st.title("🎥 Live Camera Test")

webrtc_streamer(
    key="test",
    mode=WebRtcMode.SENDRECV,
    media_stream_constraints={
        "video": True,
        "audio": False
    },
)
