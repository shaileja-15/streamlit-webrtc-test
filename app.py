import streamlit as st
from streamlit_webrtc import webrtc_streamer, WebRtcMode
import av

st.set_page_config(page_title="Live Video & Audio Test", layout="centered")

st.title("🎥🎤 Streamlit Live Video + Audio Test")
st.write("Allow camera & microphone when browser asks.")

class VideoProcessor:
    def recv(self, frame):
        img = frame.to_ndarray(format="bgr24")
        return av.VideoFrame.from_ndarray(img, format="bgr24")

webrtc_streamer(
    key="live-test",
    mode=WebRtcMode.SENDRECV,
    video_processor_factory=VideoProcessor,
    media_stream_constraints={
        "video": True,
        "audio": True
    },
    async_processing=True,
)
